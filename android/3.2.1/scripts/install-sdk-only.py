import hashlib, pathlib, sys, tempfile, shutil, zipfile, subprocess
p=pathlib.Path; archives=p(sys.argv[1]).resolve(); dest=p(sys.argv[2]).resolve(); assert not dest.exists(),'destination exists'
parts=[('platform-36_r02.zip','37607369a28c5b640b3a7998868d45898ebcb777565a0e85f9acf36f29631d2e','android-36','platforms/android-36'),('build-tools_r36_linux.zip','5d9ac77fb6ff43d9da518a337b4fcf8f9097113df531d99ccefe80ef7ce8250b','android-16','build-tools/36.0.0')]
for name,hash_,_,_ in parts:
 with (archives/name).open('rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==hash_,name+' bad hash'
dest.parent.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
 stage=p(temp)/'sdk';stage.mkdir()
 for name,_,root,target in parts:
  with zipfile.ZipFile(archives/name) as z:
   for i in z.infolist():
    n=p(i.filename);assert n.parts and n.parts[0]==root and not n.is_absolute() and '..' not in n.parts and ((i.external_attr>>16)&0o170000)!=0o120000
    out=stage/target/p(*n.parts[1:]);
    if i.is_dir():out.mkdir(parents=True,exist_ok=True);continue
    out.parent.mkdir(parents=True,exist_ok=True)
    with z.open(i) as s,out.open('wb') as d:shutil.copyfileobj(s,d)
    mode=(i.external_attr>>16)&0o777
    if mode:out.chmod(mode)
 for exe,arg in [('aapt2','version'),('d8','--version'),('apksigner','version')]:
  f=stage/'build-tools/36.0.0'/exe;f.chmod(f.stat().st_mode|0o111);subprocess.run([str(f),arg],check=True,timeout=60)
 assert (stage/'platforms/android-36/android.jar').is_file();stage.rename(dest)
print('SDK restored:',dest)
