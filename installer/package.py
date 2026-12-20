"""Prepare offline payload and translation ZIP; optionally build native GUI."""
from pathlib import Path
import argparse,base64,hashlib,json,shutil,subprocess,sys,zipfile,importlib.metadata
from fetch_inputs import fetch
ROOT=Path(__file__).resolve().parent
VERSION='0.3.0'
def sha(data):return hashlib.sha256(data).hexdigest()
def prepare():
    entries=fetch();bundle=ROOT/'bundle'
    if bundle.exists():shutil.rmtree(bundle)
    payload=bundle/'payload';payload.mkdir(parents=True)
    manifest={'schema':1,'id':'lil-gator-game','title':'Lil Gator Game','version':VERSION,'build':'22215268','steam_id':'1586800','steam_folder':'Lil Gator Game','executable':'Lil Gator Game.exe','language_help':'Start spillet via Steam og velg Norsk bokmål i språkmenyen (ett hakk til venstre fra engelsk).','conflicts':['version.dll','dinput8.dll','dxgi.dll','BepInEx/patchers/LilGatorNorsk.dll'],'files':{}}
    for archive,kind in [('bepinex.zip','loader'),('translation.zip','translation')]:
        with zipfile.ZipFile(ROOT/'inputs'/archive) as z:
            assert z.testzip() is None
            for name in z.namelist():
                if kind=='translation' and not name.startswith('BepInEx/plugins/LilGatorNorsk/'):continue
                if kind=='loader' and not (name.startswith('BepInEx/core/') or name in ('.doorstop_version','doorstop_config.ini','winhttp.dll')):continue
                assert '..' not in Path(name).parts and not Path(name).is_absolute()
                data=z.read(name);target=payload/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
                manifest['files'][name]={'sha256':sha(data),'kind':kind}
    plugin=payload/'BepInEx/plugins/LilGatorNorsk'
    rows={k:base64.b64decode(v,validate=True).decode('utf-8') for k,v in (line.split('\t') for line in (plugin/'nb.tsv').read_text().splitlines())}
    patch=json.loads((ROOT.parent/'patch.json').read_text())
    assert len(rows)==len(patch['changes'])==5427
    for key,value in patch['changes'].items():
        group,field=key.split(':');assert rows[Path(group).name+':'+field]==('Norsk bokmål' if key=='Dialogue/Settings:/mlStrings/24/0' else value)
    name,bundle_hash,dll_hash=(plugin/'build.txt').read_text().splitlines()
    manifest['game_checks']={'Lil Gator Game_Data/Managed/Assembly-CSharp.dll':dll_hash,'Lil Gator Game_Data/StreamingAssets/aa/StandaloneWindows64/'+name:bundle_hash}
    (bundle/'game.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    for folder in ('licenses','sources'):(bundle/folder).mkdir()
    for item in entries:
        if item['name'].endswith('.txt'):shutil.copyfile(ROOT/'inputs'/item['name'],bundle/'licenses'/item['name'])
        if item['name'].endswith('-source.zip'):shutil.copyfile(ROOT/'inputs'/item['name'],bundle/'sources'/item['name'])
    shutil.copyfile(ROOT.parent/'LICENSE',bundle/'licenses/Translation.txt')
    (bundle/'THIRD-PARTY-NOTICES.txt').write_text('BepInEx 5.4.23.6 og biblioteker: se licenses/. UnityDoorstop 4.6.0: LGPL-2.1, komplett oppstrøms kildearkiv i sources/.\nDisse komponentene beholder sine egne lisenser og er ikke underlagt oversettelsens distribusjonsvilkår.\n\n'+json.dumps(entries,indent=2)+'\n',encoding='utf-8')
    out=ROOT.parent/'dist';out.mkdir(exist_ok=True)
    with zipfile.ZipFile(out/f'lil-gator-game-norsk-v{VERSION}-kun-oversettelsen.zip','w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(plugin.iterdir()):z.write(p,p.relative_to(payload))
        z.write(ROOT.parent/'sprakvalg/LES-MEG.md','LES-MEG.md');z.write(ROOT.parent/'LICENSE','LICENSE')
    print('Kontrollert 5427 tekster. Offline-pakke og oversettelses-ZIP klare.')
    return bundle,out

def build():
    bundle,out=prepare()
    subprocess.run([sys.executable,'-m','PyInstaller','--noconfirm','--clean','--windowed','--onedir','--name','Spill-pa-norsk','--add-data',str(bundle)+':bundle','--distpath',str(ROOT/'native'),'--workpath',str(ROOT/'build'),'--specpath',str(ROOT),str(ROOT/'app.py')],check=True)
    app=ROOT/'native/Spill-pa-norsk'
    # Distribution/source material outside the executable for easy access and replacement.
    shutil.copytree(bundle/'licenses',app/'licenses',dirs_exist_ok=True)
    shutil.copytree(bundle/'sources',app/'sources',dirs_exist_ok=True)
    shutil.copyfile(bundle/'THIRD-PARTY-NOTICES.txt',app/'THIRD-PARTY-NOTICES.txt')
    shutil.copyfile(ROOT/'BRUK.md',app/'LES-MEG.md')
    # Include Python/Qt/runtime notices supplied by their wheels.
    for package in ('PySide6','PySide6_Essentials','shiboken6','psutil','pyinstaller'):
        dist=importlib.metadata.distribution(package)
        for f in dist.files or []:
            if any('license' in part.lower() or 'copying' in part.lower() for part in f.parts) and dist.locate_file(f).is_file():
                target=app/'licenses'/package/str(f).replace('../','')
                target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(dist.locate_file(f),target)
    import sysconfig
    license=Path(sysconfig.get_path('stdlib'))/'LICENSE.txt'
    if license.exists():shutil.copyfile(license,app/'licenses/Python.txt')
    platform='windows-x64' if sys.platform=='win32' else 'linux-x64'
    ext='zip' if sys.platform=='win32' else 'gztar'
    shutil.make_archive(str(out/f'lil-gator-game-norsk-v{VERSION}-{platform}'),ext,root_dir=app.parent,base_dir=app.name)
    files=sorted(p for p in out.iterdir() if p.suffix in ('.zip','.gz'))
    (out/'SHA256SUMS.txt').write_text(''.join(f'{sha(p.read_bytes())}  {p.name}\n' for p in files),encoding='utf-8')
    print('Ferdig:',platform)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--build',action='store_true');args=parser.parse_args()
    build() if args.build else prepare()
