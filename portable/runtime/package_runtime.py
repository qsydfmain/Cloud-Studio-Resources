#!/usr/bin/env python3
"""Package only approved, official, hash-pinned downloads in small Actions artifacts."""
import hashlib, json, os, pathlib, shutil, subprocess, sys, zipfile
ROOT=pathlib.Path.cwd()
kind=sys.argv[1]
specs={
 "blender":("blender-4.5.16-linux-x64.tar.xz","https://download.blender.org/release/Blender4.5/blender-4.5.16-linux-x64.tar.xz","23432b064977908beb1ab4b7f32f024e7331105c875c187dce002aff84b10c11"),
 "gradle":("gradle-9.6.0-bin.zip","https://services.gradle.org/distributions/gradle-9.6.0-bin.zip","bbaeb2fef8710818cf0e261201dab964c572f92b942812df0c3620d62a529a01"),
 "sound05":("Cloud-Studio-Ressourcen-05-von-06.zip","https://github.com/qsydfmain/Cloud-Studio-Resources/releases/download/1.0/Cloud-Studio-Ressourcen-05-von-06.zip","3d52918c87766d360973eec89336a3e7b91865c0d461c789baf138582045a8b0")
}
def sha(p):
 with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def curl(url,path):
 subprocess.run(["curl","--fail","--location","--proto","=https","--proto-redir","=https","--retry","2","--connect-timeout","20","--max-time","900","-o",str(path),url],check=True)
name,url,expected=specs[kind]
work=ROOT/"runtime-work";work.mkdir()
p=work/name
source=""
if kind=="sound05":
 m=json.loads((ROOT/"manifest.json").read_text())
 entry=next(x for x in m["packages"] if x["name"]==name)
 assert entry["public_download_allowed"] is True and entry["sha256"]==expected and entry["url"]==url
if kind=="blender":
 source="https://download.blender.org/release/Blender4.5/blender-4.5.16.tar.xz"
 subprocess.run(["curl","--fail","--location","--head","--proto","=https","--proto-redir","=https","--max-time","60",source],check=True)
 curl("https://download.blender.org/release/Blender4.5/blender-4.5.16.sha256",work/"official.sha256")
 assert any(line.split()[-1].lstrip("*")==name and line.split()[0].lower()==expected for line in (work/"official.sha256").read_text().splitlines() if len(line.split())==2),"Official Blender hash mismatch"
if kind=="gradle":
 source="https://github.com/gradle/gradle/tree/v9.6.0"
 curl(url+".sha256",work/"official.sha256")
 assert (work/"official.sha256").read_text().strip().split()[0].lower()==expected,"Official Gradle hash mismatch"
curl(url,p)
assert sha(p)==expected,"Original archive hash mismatch"
if kind=="blender":
 subprocess.run([sys.executable,str(ROOT/"portable/runtime/install_blender.py"),str(p),str(work/"official.sha256"),str(work/"blender")],check=True)
elif kind=="gradle":
 subprocess.run(["unzip","-tq",str(p)],check=True)
 subprocess.run(["unzip","-q",str(p),"-d",str(work)],check=True)
 subprocess.run([str(work/"gradle-9.6.0/bin/gradle"),"--version"],check=True)
else:
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  for fname,h in entry["files"].items():
   assert fname in z.namelist()
   with z.open(fname) as f:assert hashlib.file_digest(f,"sha256").hexdigest()==h
out=ROOT/"runtime-bundle";out.mkdir()
parts=[]
def finish(d):
 files=sorted(x for x in d.iterdir() if x.is_file() and x.name!="SHA256SUMS.txt")
 (d/"SHA256SUMS.txt").write_text("".join(sha(x)+"  "+x.name+"\n" for x in files))
with p.open("rb") as f:
 i=0
 while data:=f.read(48*1024*1024):
  assert i<16,"More than 16 parts; adjust workflow"
  part=f"part-{i:02d}"
  d=out/part;d.mkdir()
  q=d/part;q.write_bytes(data)
  parts.append({"name":part,"artifact":f"wk-runtime-{kind}-{part}","size":len(data),"sha256":sha(q)})
  # Preserve source and licensing directions with each binary delivery.
  (d/"ORIGIN.txt").write_text(f"Original unmodified archive: {url}\nCorresponding source: {source or 'See original audio licenses and manifest.'}\nFull archive SHA-256: {expected}\n")
  finish(d)
  i+=1
d=out/"index";d.mkdir()
(d/"BUNDLE.json").write_text(json.dumps({"schema":1,"kind":kind,"filename":name,"size":p.stat().st_size,"sha256":expected,"upstream":url,"source":source,"run_id":os.environ.get("GITHUB_RUN_ID"),"parts":parts},indent=2)+"\n")
if (work/"official.sha256").is_file():shutil.copyfile(work/"official.sha256",d/"official.sha256")
finish(d)
print(kind,len(parts),"verified parts")
