"""Valider mot lokal original og lag installasjonspakke."""
from prosjekt import ROOT, read_patch, process, prepare, sha, check
from pathlib import Path
import sys, zipfile

patch=read_patch()
raw=Path(sys.argv[1]).read_bytes()
check(sha(raw)==patch['meta']['sha256'],'Feil originalfil')
changes=prepare(raw,patch['changes'])
groups=process(raw)
for group,rows in groups.items():
    for key,row in rows.items():
        field=group+':'+key
        if field not in changes:
            continue
        en,nb=row['en'],changes[field]
        check(en!=nb and '�' not in nb,field)
        check(all(en.count(c)==nb.count(c) for c in '*^~$'),field)
        if len(nb)>max(20,1.55*len(en)):
            print('Kontroller bredde',field)
check(set('æøåÆØÅ')<=set(''.join(changes.values())),'Sjekk norske tegn')
process(raw,changes)
out=ROOT/'dist'
out.mkdir(exist_ok=True)
path=out/'lil-gator-game-norsk-v0.1.0.zip'
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
    for f in ['prosjekt.py','requirements.txt','patch.json','LESMEG.txt','README.md','LICENSE','LICENSES/MIT.txt','LICENSES/CC0-1.0.txt']:
        z.write(ROOT/f,f)
(out/'SHA256SUMS.txt').write_text(sha(path.read_bytes())+'  '+path.name+'\n',encoding='utf8')
print(len(changes), 'tekster kontrollert.',path.name)
