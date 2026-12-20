"""Prepare offline payload and translation ZIP; optionally build native GUI."""
from pathlib import Path
import argparse,base64,hashlib,json,shutil,zipfile
from fetch_inputs import fetch
ROOT=Path(__file__).resolve().parent
VERSION='0.3.2'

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
    rows={k:base64.b64decode(v,validate=True).decode('utf-8') for k,v in (line.split('\t') for line in (plugin/'nb.tsv').read_text(encoding='utf-8').splitlines())}
    patch=json.loads((ROOT.parent/'patch.json').read_text(encoding='utf-8'))
    assert len(rows)==len(patch['changes'])==5427
    for key,value in patch['changes'].items():
        group,field=key.split(':');assert rows[Path(group).name+':'+field]==('Norsk bokmål' if key=='Dialogue/Settings:/mlStrings/24/0' else value)
    name,bundle_hash,dll_hash=(plugin/'build.txt').read_text(encoding='utf-8').splitlines()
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
        for p in sorted(plugin.iterdir()):z.writestr(zipfile.ZipInfo(p.relative_to(payload).as_posix()),p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
        z.writestr(zipfile.ZipInfo('LES-MEG.md'),(ROOT.parent/'sprakvalg/LES-MEG.md').read_bytes(),compress_type=zipfile.ZIP_DEFLATED);z.writestr(zipfile.ZipInfo('LICENSE'),(ROOT.parent/'LICENSE').read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    print('Kontrollert 5427 tekster. Offline-pakke og oversettelses-ZIP klare.')
    return bundle,out

def build():
    from shared.build_gui import build as build_shared
    build_shared(ROOT, VERSION, 'lil-gator-game-norsk', 'LilGatorGame-Norsk', prepare, ('LICENSE', 'README.md', 'patch.json', 'sprakvalg/LES-MEG.md'))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--build',action='store_true');args=parser.parse_args()
    build() if args.build else prepare()
