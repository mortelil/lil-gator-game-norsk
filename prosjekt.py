from pathlib import Path
import argparse, hashlib, json, re, tempfile

ROOT = Path(__file__).resolve().parent
GAME = 'Lil Gator Game'
DATA = Path('Lil Gator Game_Data/StreamingAssets/aa/StandaloneWindows64')
DEFAULT = Path.home()/'.steam/steam/steamapps/common'/GAME
NAME = 'duplicateassetisolation_assets_all_*.bundle'
TOKENS = re.compile(r'<[^<>\n]+>|\{\{.*?\}\}|\{[^{}]*\}|\\[nrt]|\[\w+[^\]\n]*\]|%[sdif]|\$\w+')

def check(ok, msg):
    if not ok: raise SystemExit(msg)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(data)
    Path(f.name).replace(path)

def entries(obj, prefix=''):
    if isinstance(obj,dict):
        for k,v in obj.items():
            if k=='english':
                for i,s in enumerate(v):
                    if s.strip(): yield prefix+'/'+str(i),v,i,s
            else: yield from entries(v,prefix+'/'+k)
    elif isinstance(obj,list):
        for i,v in enumerate(obj): yield from entries(v,prefix+'/'+str(i))

def process(raw, changes=None):
    groups={}
    import UnityPy
    env=UnityPy.load(raw)
    expected={}
    for path,ptr in sorted(env.container.items(),key=lambda item:item[0]):
        if not path.endswith('.mltext') or path.endswith('/TestSheet.mltext'): continue
        obj=ptr.deref()
        tree=obj.read_typetree()
        group=path.removeprefix('Assets/').removesuffix('.mltext')
        rows=groups[group]={}
        for key,arr,i,s in entries(tree):
            rows[key]={'en':s,'nb':''}
            if changes: arr[i]=changes.get(group+':'+key,s)
        if changes and any(k.startswith(group+':') for k in changes):
            obj.save_typetree(tree)
            expected[path]=tree
    check(len(groups)==86,'Uventet antall tekstressurser')
    if changes:
        result=next(iter(env.files.values())).save(packer='original')
        test=UnityPy.load(result)
        check(set(test.container)==set(env.container),'Ressurslista er endret')
        for path,tree in expected.items():
            check(test.container[path].deref().read_typetree()==tree,'Feil ved gjenlesing '+path)
        return result
    return groups if changes is None else raw

def validate(groups,changes):
    src={g+':'+k:r['en'] for g,rows in groups.items() for k,r in rows.items()}
    for k,s in changes.items():
        check(k in src and isinstance(s,str) and s.strip() and '\0' not in s and s.count("\n")==src[k].count("\n") and TOKENS.findall(src[k])==TOKENS.findall(s),'Ugyldig tekst eller endrede markører '+k)

def unique(pairs):
    result = dict(pairs)
    check(len(result)==len(pairs),'Duplisert nøkkel i patch.json')
    return result

def read_patch():
    patch=json.loads((ROOT/'patch.json').read_text(encoding='utf8'), object_pairs_hook=unique)
    ids='\n'.join(sorted(patch['changes'])).encode()
    check(sha(ids)=='db19823a722d59a4b8d1c2c27d507352841cf354d4203c011d7a55c0189d0ea6','Manglende eller ukjent tekst-ID')
    return patch

def prepare(raw,changes):
    groups=process(raw)
    changes=changes.copy()
    for i in range(2):
        key=f'/mlStrings/{i}/0'
        full='Dialogue/Credits:'+key
        name=groups['Dialogue/Credits'][key]['en'].split('\n',1)[1]
        check(changes[full].endswith('\n{navn}'),'Mangler navn i rulletekst')
        changes[full]=changes[full].replace('{navn}',name)
    validate(groups,changes)
    return changes

def install(folder,meta,changes,undo=False):
    base=folder/DATA
    check(Path(meta['file']).name==meta['file'] and Path(meta['file']).match(NAME),'Ugyldig pakkenavn')
    src=base/meta['file']
    dest=src
    check(src.is_file() and not src.is_symlink(),'Finner ikke riktig spillpakke. Kontroller sti og spillversjon.')
    state=base/'.norsk-patch'
    backup=state/'original.bundle'
    check(not state.is_symlink(),'Ugyldig sikkerhetsmappe')
    if undo:
        check((state/'hash').is_file() and sha(dest.read_bytes())==(state/'hash').read_text(),'Ukjent eller endret installasjon')
        check(sha(backup.read_bytes())==meta['sha256'],'Feil sikkerhetskopi')
        write(dest,backup.read_bytes())
        backup.unlink()
        (state/'hash').unlink()
        state.rmdir()
        return
    check(changes,'Ingen oversettelser å installere')
    check(not state.exists(),'Avinstaller tidligere patch først. Eksisterende filer beholdes.')
    raw=src.read_bytes()
    check(sha(raw)==meta['sha256'],'Spillversjonen stemmer ikke')
    changes=prepare(raw,changes)
    result=process(raw,changes)
    state.mkdir()
    write(backup,raw)
    (state/'hash').write_text(sha(result))
    write(dest,result)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('action',choices=['installer','avinstaller'])
    ap.add_argument('--spill',type=Path,default=DEFAULT)
    args=ap.parse_args()
    act=args.action
    if act in ('installer','avinstaller'):
        patch=read_patch()
        install(args.spill,patch['meta'],patch['changes'],act=='avinstaller')
        print('Ferdig',act)
        return
if __name__=='__main__': main()
