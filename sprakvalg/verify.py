from build import *
with zipfile.ZipFile('lil-gator-game-norsk-v0.2.0.zip') as z:
    assert z.testzip() is None
    assert len(z.namelist())==7
    for f in ('build.txt','nb.tsv','LilGatorNorsk.dll'):
        assert z.read('BepInEx/plugins/LilGatorNorsk/'+f)==(out/f).read_bytes()==(game/'BepInEx/plugins/LilGatorNorsk'/f).read_bytes()
    assert [n for n in z.namelist() if n.endswith('.dll')]==['BepInEx/plugins/LilGatorNorsk/LilGatorNorsk.dll']
rows={k:base64.b64decode(v).decode() for k,v in (line.split('\t') for line in (out/'nb.tsv').read_text().splitlines())}
assert len(rows)==len(patch['changes'])==5427
for key,value in patch['changes'].items():
    group,field=key.split(':')
    assert rows[Path(group).name+':'+field]==('Norsk bokmål' if key=='Dialogue/Settings:/mlStrings/24/0' else value)
print('ZIP, original, DLL og alle norske felt OK')
for name in ['proto','full','restart','off']:
    report=(root/(name+'.log')).read_text()
    assert report.endswith('PASS\n'),name
    print(name,'OK')
