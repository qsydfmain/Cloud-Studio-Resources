#!/usr/bin/env python3
"""Restore a trusted CI dependency-cache ZIP (modules-2 only) into a fresh Gradle home."""
import argparse,hashlib,pathlib,shutil,tarfile,tempfile,zipfile
P=pathlib.Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('archive',type=P);p.add_argument('--sha256',required=True);p.add_argument('--dest',type=P,required=True);a=p.parse_args()
with a.archive.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
if actual.lower()!=a.sha256.lower():raise SystemExit('SHA-256 mismatch; cache rejected')
if a.dest.exists():raise SystemExit('Destination exists; use a fresh Gradle home')
a.dest.parent.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(dir=a.dest.parent,prefix='.gradle-cache-') as tmp:
 tmp=P(tmp);stage=tmp/'stage';cache=stage/'caches';cache.mkdir(parents=True)
 with zipfile.ZipFile(a.archive) as z:
  entries=[i for i in z.infolist() if not i.is_dir() and i.filename.endswith('.tar.gz')]
  if len(entries)!=1:raise SystemExit('Expected exactly one cache TAR.GZ in the ZIP')
  with z.open(entries[0]) as src,(tmp/'cache.tar.gz').open('wb') as dst:shutil.copyfileobj(src,dst)
 with tarfile.open(tmp/'cache.tar.gz') as t:
  for m in t.getmembers():
   path=P(m.name)
   if path.is_absolute() or '..' in path.parts or not path.parts or path.parts[0]!='modules-2' or not (m.isfile() or m.isdir()):raise SystemExit('Unsafe or unexpected cache member')
  t.extractall(cache,filter='data')
 if not (cache/'modules-2/files-2.1').is_dir():raise SystemExit('Missing dependency files')
 stage.rename(a.dest)
print(f'Cache restored to {a.dest}. Use only matching Gradle version/repositories; missing artifacts still fail offline.')
