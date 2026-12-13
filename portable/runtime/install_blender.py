"""Install verified official Blender archive, with no root or on-device installation."""
import argparse, hashlib, pathlib, shutil, subprocess, tarfile, tempfile, urllib.request, platform, re, sys
URL='https://download.blender.org/release/Blender4.5/'
NAME='blender-4.5.16-linux-x64.tar.xz'
CHECK='blender-4.5.16.sha256'
def fetch(url, path):
    with urllib.request.urlopen(url,timeout=30) as r, path.open('wb') as f: shutil.copyfileobj(r,f)
def get_hash(s):
    for line in s.splitlines():
        parts=line.split()
        if len(parts)==2 and parts[1].lstrip('*')==NAME and re.fullmatch('[a-fA-F0-9]{64}',parts[0]): return parts[0].lower()
    if re.fullmatch('[a-fA-F0-9]{64}',s.strip()): return s.strip().lower()
    raise ValueError('No matching official SHA256 entry')
def main():
    p=argparse.ArgumentParser();p.add_argument('archive',nargs='?');p.add_argument('sha256',nargs='?');p.add_argument('dest',nargs='?');p.add_argument('--download',action='store_true');p.add_argument('--destination',default='blender-runtime');a=p.parse_args()
    dest=pathlib.Path(a.dest or a.destination).resolve()
    if dest.exists(): raise ValueError('Destination already exists; refusing overwrite')
    if platform.system()!='Linux' or platform.machine() not in ('x86_64','AMD64'): raise ValueError('This package requires Linux x86_64')
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        t=pathlib.Path(tmp)
        if a.download:
            if a.archive or a.sha256: raise ValueError('Choose download or local archive')
            c=t/CHECK;fetch(URL+CHECK,c); expected=get_hash(c.read_text());archive=t/NAME;fetch(URL+NAME,archive)
        else:
            if not a.archive or not a.sha256: raise ValueError('Provide archive and official checksum or --download')
            archive=pathlib.Path(a.archive).resolve()
            expected=get_hash(a.sha256 if re.fullmatch('[a-fA-F0-9]{64}',a.sha256) else pathlib.Path(a.sha256).read_text())
        with archive.open('rb') as f: actual=hashlib.file_digest(f,'sha256').hexdigest()
        if actual!=expected: raise ValueError('SHA256 mismatch, nothing installed')
        unpack=t/'unpack';unpack.mkdir()
        with tarfile.open(archive,'r:xz') as z:z.extractall(unpack,filter='data')
        roots=list(unpack.iterdir())
        if len(roots)!=1 or not (roots[0]/'blender').is_file(): raise ValueError('Archive has no expected Blender binary')
        bin=roots[0]/'blender'
        subprocess.run([str(bin),'--version'],check=True,timeout=60)
        subprocess.run([str(bin),'-b','--factory-startup','--python-exit-code','1','--python-expr',"import bpy; assert bpy.data.objects; print('BLENDER_RUNTIME_OK')"],check=True,timeout=120)
        shutil.move(str(roots[0]),str(dest))
        print('Installed:',dest/'blender')
if __name__=='__main__':
    try:main()
    except Exception as e: print('BLOCKED:',e,file=sys.stderr);sys.exit(1)
