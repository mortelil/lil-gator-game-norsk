from pathlib import Path
import os,sys,hashlib,subprocess,base64,zipfile
root=Path(__file__).resolve().parent
os.chdir(root)
sys.path.insert(0,str(root.parent))
import prosjekt
game=root/'game'
assert game.resolve()==game and (game/"BepInEx").resolve()==game/"BepInEx", "Bruk en egen, lokal kopi"
managed=game/'Lil Gator Game_Data/Managed'
core=root/'bepin/BepInEx/core'
sdk=root/'sdk'
out=root/'out/BepInEx/plugins/LilGatorNorsk'
out.mkdir(exist_ok=True,parents=True)
patch=prosjekt.read_patch()
meta=patch['meta']
bundle=game/prosjekt.DATA/meta['file']
raw=bundle.read_bytes()
assert prosjekt.sha(raw)==meta['sha256']
dllhash=prosjekt.sha((managed/'Assembly-CSharp.dll').read_bytes())
assert dllhash=='51e55dcfe6edde2846ce6900818721c1d2b63ff58a74abdb4806899ee15a20cb'
def compile_plugin(src,target,refs=[]):
    dlls=[managed/(x+'.dll') for x in ['mscorlib','netstandard','System','System.Core','Assembly-CSharp','UnityEngine','UnityEngine.CoreModule','UnityEngine.UI','UnityEngine.TextRenderingModule','UnityEngine.UIModule','UnityEngine.AssetBundleModule','Unity.TextMeshPro']]
    dlls+=[core/'BepInEx.dll',core/'0Harmony.dll']+refs
    subprocess.run([sdk/'dotnet',next(sdk.glob('sdk/8.*/Roslyn/bincore/csc.dll')),'-nologo','-nostdlib','-target:library','-deterministic','-optimize+','-out:'+str(target),*['-r:'+str(f) for f in dlls],src],check=True)
if __name__=='__main__':
    compile_plugin('Norsk.cs',out/'LilGatorNorsk.dll')
    os.chdir(out)
    groups=prosjekt.process(raw)
    assert len({Path(x).name for x in groups})==len(groups)
    changes=patch['changes']
    expanded=prosjekt.prepare(raw,changes)
    os.chdir(root)
    lines=[]
    for group,entries in groups.items():
        for key,row in entries.items():
            full=group+':'+key
            original=row['en']
            if full not in changes:continue
            nb=changes[full]
            if full=='Dialogue/Settings:/mlStrings/24/0':nb='Norsk bokmål'
            assert all(original.count(c)==expanded[full].count(c) for c in '*^~$')
            lines.append(Path(group).name+':'+key+'\t'+base64.b64encode(nb.encode()).decode())
    assert len(lines)==len(changes)==5427
    if '--prototype' in sys.argv:lines=[l for l in lines if l.startswith('Settings:/mlStrings/24/0\t')]
    (out/'nb.tsv').write_text('\n'.join(lines)+'\n')
    (out/'build.txt').write_text('\n'.join([meta['file'],meta['sha256'],dllhash])+'\n')
    print(len(lines),'felt')
    if '--prototype' in sys.argv:sys.exit()
    with zipfile.ZipFile('lil-gator-game-norsk-v0.2.0.zip','w',zipfile.ZIP_DEFLATED) as z:
        for name in ['LilGatorNorsk.dll','nb.tsv','build.txt']:
            z.write(out/name,(out/name).relative_to(root/'out'))
        for name in ['LICENSE','LICENSES/MIT.txt','LICENSES/CC0-1.0.txt']:z.write(prosjekt.ROOT/name,name)
        z.write('LES-MEG.md')
