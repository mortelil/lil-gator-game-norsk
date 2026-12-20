from build import *
import shutil
plugins=game/'BepInEx/plugins'
assert plugins.resolve()==plugins, "Bruk en egen, lokal kopi"
plugins.mkdir(exist_ok=True,parents=True)
compile_plugin('Test.cs',plugins/'Smoke.dll')
for phase in sys.argv[1:]:
    assert phase in ('proto','full','restart','off')
    dest=plugins/'LilGatorNorsk'
    if phase=='off':
        dest.rename(root/'disabled')
    else:shutil.copytree(out,dest,dirs_exist_ok=True)
    (game/'phase.txt').write_text(phase)
    result=game/'result.txt'
    result.write_text('')
    try:
        run=subprocess.run(['bash','run.sh'])
        report=result.read_text()
        (root/(phase+'.log')).write_text(report)
        print(report,flush=True)
        assert 'PASS' in report and run.returncode==0,run.returncode
        assert prosjekt.sha(bundle.read_bytes())==meta['sha256']
    finally:
        if phase=='off':(root/'disabled').rename(dest)
if sys.argv[1:]:
    (plugins/'Smoke.dll').replace(root/'Smoke.dll')
    (game/'phase.txt').replace(root/'lastphase.txt')
