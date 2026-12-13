#!/usr/bin/env python3
"""Read-only inspection of a signed APK and optional upgrade compatibility gate."""
import argparse, hashlib, json, pathlib, re, subprocess, zipfile
P=pathlib.Path

def run(*args):
 return subprocess.run([str(x) for x in args],check=True,capture_output=True,text=True,timeout=120).stdout

def inspect(apk,tools):
 if not apk.is_file(): raise ValueError(f'APK missing: {apk}')
 sig=run(tools/'apksigner','verify','--verbose','--print-certs',apk)
 run(tools/'zipalign','-c','-P','16','4',apk)
 bad=run(tools/'aapt2','dump','badging',apk)
 pkg=re.search(r"^package: name='([^']+)' versionCode='([0-9]+)' versionName='([^']*)'",bad,re.M)
 if not pkg: raise ValueError('Package metadata missing')
 certs=re.findall(r'^Signer #\d+ certificate SHA-256 digest: ([0-9a-fA-F]+)',sig,re.M)
 if not certs: raise ValueError('No verified signing certificate')
 def val(key):
  m=re.search(r'^'+re.escape(key)+r":'([^']+)'",bad,re.M);return m.group(1) if m else None
 with apk.open('rb') as f: digest=hashlib.file_digest(f,'sha256').hexdigest()
 with zipfile.ZipFile(apk) as z:
  if z.testzip() is not None: raise ValueError('Bad ZIP CRC')
  names=z.namelist();abis=sorted({n.split('/')[1] for n in names if re.fullmatch(r'lib/[^/]+/[^/]+\.so',n)})
  if len(names)!=len(set(names)): raise ValueError('Duplicate ZIP entries')
  dex=[n for n in names if re.fullmatch(r'classes\d*\.dex',n)]
 return {'package':pkg[1],'version_code':int(pkg[2]),'version_name':pkg[3], 'min_sdk':val('minSdkVersion') or val('sdkVersion'),'target_sdk':val('targetSdkVersion'),'cert_sha256':sorted(c.lower() for c in certs),'sha256':digest,'bytes':apk.stat().st_size,'watch_required':bool(re.search(r"^\s*uses-feature: name='android.hardware.type.watch'",bad,re.M)), 'permissions':re.findall(r"^\s*uses-permission: name='([^']+)'",bad,re.M),'abis':abis,'dex_files':dex,'signature_verified':True,'zip_alignment_verified':True,'device_runtime':'NOT_RUN'}

def upgrade(old,new):
 errors=[]
 if old['package']!=new['package']:errors.append('application ID changed')
 if old['cert_sha256']!=new['cert_sha256']:errors.append('signing certificate changed (rotation lineage not checked)')
 if new['version_code']<=old['version_code']:errors.append('versionCode did not increase')
 return errors

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('apk',type=P);p.add_argument('--tools',type=P,required=True);p.add_argument('--previous',type=P);p.add_argument('--expect',choices=['phone','watch']);p.add_argument('--report',type=P);a=p.parse_args()
 try:
  r=inspect(a.apk,a.tools);errors=[]
  if a.expect and r['watch_required']!=(a.expect=='watch'):errors.append('watch hardware feature does not match target')
  if a.previous:errors+=upgrade(inspect(a.previous,a.tools),r)
  r['errors']=errors;r['status']='FAIL' if errors else 'PASS'
 except (ValueError,OSError,zipfile.BadZipFile,subprocess.SubprocessError) as e:r={'status':'FAIL','error':str(e)}
 data=json.dumps(r,indent=2)+'\n';print(data,end='')
 if a.report:a.report.write_text(data)
 return int(r['status']!='PASS')
if __name__=='__main__':raise SystemExit(main())
