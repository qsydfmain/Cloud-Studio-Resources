#!/usr/bin/env python3
"""Restore and test a proven Linux x86_64 Android build baseline from authorized local archives."""
import argparse, hashlib, os, pathlib, shutil, subprocess, sys, tempfile, zipfile, stat
P=pathlib.Path
def digest(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def verify(p,sha):
    if digest(p)!=sha: raise ValueError(f'SHA256 mismatch: {p.name}')
def run(args,**kw):
    subprocess.run([str(x) for x in args],check=True,**kw)
def unpack_gradle(archive,dest):
    with zipfile.ZipFile(archive) as z:
        for i in z.infolist():
            p=pathlib.PurePosixPath(i.filename)
            if p.is_absolute() or '..' in p.parts or '\\' in i.filename or not p.parts or p.parts[0]!='gradle-9.6.0' or stat.S_ISLNK(i.external_attr>>16):
                raise ValueError('Unsafe Gradle archive')
            out=dest.joinpath(*p.parts)
            if i.is_dir(): out.mkdir(parents=True,exist_ok=True); continue
            out.parent.mkdir(parents=True,exist_ok=True)
            with z.open(i) as s,out.open('wb') as d: shutil.copyfileobj(s,d)
            mode=(i.external_attr>>16)&0o777
            if mode:out.chmod(mode)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--sdk-backup',type=P,required=True)
    p.add_argument('--gradle-archive',type=P,required=True,help='Verified gradle-9.bin (or original Gradle 9.6.0 ZIP with matching hash)')
    p.add_argument('--cache',type=P,required=True)
    p.add_argument('--dest',type=P,required=True)
    p.add_argument('--smoke',action='store_true')
    a=p.parse_args()
    base=P(__file__).resolve().parent
    dest=a.dest.resolve()
    if dest.exists():raise ValueError('Choose a fresh destination')
    verify(a.sdk_backup,'08ee240a65513701cfa0cb01170022e8bc9baa9f2c7fa6d903ff5f39183b915a')
    verify(a.gradle_archive,'bbaeb2fef8710818cf0e261201dab964c572f92b942812df0c3620d62a529a01')
    verify(a.cache,'8b0faadf07e6a097f5335c1f1765e205caf073ff66ce620d9c4d4b9e63f4797a')
    dest.mkdir(parents=True)
    with tempfile.TemporaryDirectory(dir=dest) as t:
        temp=P(t)
        with zipfile.ZipFile(a.sdk_backup) as z:
            for name in ('platform-36_r02.zip','build-tools_r36_linux.zip'):
                with z.open(name) as s,(temp/name).open('wb') as d:shutil.copyfileobj(s,d)
        run([sys.executable,base/'install-sdk-only.py',temp,dest/'sdk'])
    unpack_gradle(a.gradle_archive,dest)
    gradle=dest/'gradle-9.6.0/bin/gradle';gradle.chmod(0o755)
    run([gradle,'--version'])
    run([sys.executable,base/'restore-gradle-cache.py',a.cache,'--sha256','8b0faadf07e6a097f5335c1f1765e205caf073ff66ce620d9c4d4b9e63f4797a','--dest',dest/'gradle-home'])
    sdk=dest/'sdk'; env=os.environ.copy()
    env.update(ANDROID_HOME=str(sdk),ANDROID_SDK_ROOT=str(sdk),GRADLE_USER_HOME=str(dest/'gradle-home'))
    print('ANDROID_HOME='+str(sdk));print('GRADLE_USER_HOME='+str(dest/'gradle-home'));print('Gradle='+str(gradle))
    if a.smoke:
        project=dest/'smoke-project'
        shutil.copytree(base.parent/'smoke-project-api36-agp94',project)
        (project/'local.properties').write_text('sdk.dir='+str(sdk)+'\n')
        log=dest/'build.log'
        with log.open('w') as f:
            run([gradle,'--offline','--no-daemon','--max-workers=2','--console=plain','clean',':phone:assembleDebug',':watch:assembleDebug'],cwd=project,env=env,stdout=f,stderr=subprocess.STDOUT)
        tools=sdk/'build-tools/36.0.0'
        for module in ('phone','watch'):
            apk=project/module/'build/outputs/apk/debug'/f'{module}-debug.apk'
            run([tools/'apksigner','verify','--verbose',apk])
            run([tools/'zipalign','-c','-P','16','4',apk])
            badging=subprocess.check_output([tools/'aapt2','dump','badging',apk],text=True)
            if f"package: name='com.cloudworkbench.smoke.{module}'" not in badging: raise ValueError('Wrong APK package')
        (dest/'SMOKE-PASS.txt').write_text('Offline clean Gradle build and APK verification passed for phone and watch.\n')
    print('Restoration complete; smoke status:', 'PASS' if a.smoke else 'NOT_RUN')
if __name__=='__main__':main()
