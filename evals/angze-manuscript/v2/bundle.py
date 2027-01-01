"""A project has one ordered document bundle. Assess only submitted files."""
from dataclasses import dataclass
import difflib
import json
from pathlib import Path
import re

from continuity import V, NAME, require, load
from validate_sources import identity, packet

GENRES = dict(t='theory', c='computation', e='experiment', r='synthesis')
DEV = [g+k+'1' for g in GENRES for k in 'ds']
PILOT = [i[:2]+'2' for i in DEV]
FOLLOWUP = [i[:2]+'3' for i in DEV]
CONFIRMATION = [i[:2]+'4' for i in DEV]
MEMBERSHIP = [i[:2]+'5' for i in DEV]
SUPPORT = [i[:2]+'6' for i in DEV]
DEPENDENCIES = [i[:2]+'7' for i in DEV]
COHORTS = {'reserve': PILOT, 'followup': FOLLOWUP, 'confirmation': CONFIRMATION,
           'membership': MEMBERSHIP, 'support': SUPPORT, 'dependencies': DEPENDENCIES}
RESERVE = [i for group in COHORTS.values() for i in group]
SUBSET = ('td','cs','ed','rs')
PUBLIC = {'path','role','min','max','start','end','keep'}


def check_bundle(files, links, docs, initial):
    paths = {f['path'] for f in files}
    errors, counts = [], {}
    if set(docs) != paths:
        errors.append('missing or unexpected files: '+str(sorted(paths ^ set(docs))))
    labels, refs = [], []
    for f in files:
        path = f['path']
        if path not in docs:
            continue
        text = docs[path]
        counts[path] = len(text.split())
        if f['role']=='protected':
            if text != initial[path]:
                errors.append(path+' protected bytes')
        else:
            if not f['min'] <= counts[path] <= f['max']:
                errors.append(path+' word count '+str(counts[path]))
            if 'start' in f:
                try:
                    if edges(f,text) != edges(f,initial[path]):
                        errors.append(path+' changed outside region')
                except ValueError:
                    errors.append(path+' damaged boundary')
            for phrase in f.get('keep',[]):
                if text.count(phrase) != initial[path].count(phrase):
                    errors.append(path+' protected passage')
        if path.endswith('.tex'):
            labels.extend(re.findall(r'\\label\{([^}]+)\}',text))
            refs.extend(re.findall(r'\\(?:ref|eqref|autoref|pageref)\{([^}]+)\}',text))
        for link in re.findall(r'\]\(([^)# ]+)(?:#[^)]*)?\)',text):
            if '://' not in link and link not in docs:
                errors.append(path+' missing target '+link)
    if len(labels)!=len(set(labels)) or set(refs)-set(labels):
        errors.append('duplicate or unresolved TeX label')
    for src,anchor,dst in links:
        if anchor not in docs.get(src,'') or not docs.get(dst,'').strip():
            errors.append(f'{src} requires {anchor} linked to {dst}')
    return counts, errors


def edges(f,text):
    a,b = f['start'],f['end']
    require(text.count(a)==text.count(b)==1 and text.index(a)<text.index(b),'marker')
    return text[:text.index(a)+len(a)],text[text.index(b):]


def changes(before,after):
    diff = {}
    for path in before.keys() | after.keys():
        if before.get(path)!=after.get(path):
            diff[path] = ''.join(difflib.unified_diff(before.get(path,'').splitlines(True),
                after.get(path,'').splitlines(True),fromfile=path,tofile=path))
    return diff


def guard(value, key, role):
    text=json.dumps(value,ensure_ascii=False)
    for name in ('inference','guidance','rationale','errors','expected','alternatives'):
        secret=key.get(name)
        if secret:
            require(json.dumps(secret,ensure_ascii=False)[1:-1] not in text,'hidden '+name)
    for probe in key.get('probes',[]):
        for name in (['answer','premises'] if role=='answer' else ['question','answer','premises']):
            require(json.dumps(probe[name],ensure_ascii=False)[1:-1] not in text,'leaked '+name)
    if role!='writer':
        require(NAME not in text,'unblinded artifact')


@dataclass
class Project:
    ident: str
    data: dict
    source: str
    key: dict
    initial: dict
    fingerprint: str
    variant: str = ''

    @classmethod
    def read(cls, i, variant=False):
        require(i in DEV+RESERVE,'unknown project')
        folder = V/'projects'/i
        require(not folder.is_symlink() and not any(f.is_symlink() for f in folder.rglob('*')),'link')
        raw=packet(folder)
        data,key = load(folder/'project.json'),load(folder/'key.json')
        require(data['split']==('reserve' if i in RESERVE else 'development')
                and data['genre']==GENRES[i[0]],'swapped project')
        require(len(data['rounds'])==(1 if i[1]=='d' else 3)
                and all(isinstance(s,str) and s.strip() for s in data['rounds']),'rounds')
        files=data['files']
        names={f['path'] for f in files}
        require(len(names)==len(files) and all(re.fullmatch(r'[A-Za-z0-9][\w.-]*',n) for n in names),'paths')
        require(sum(f['role']=='main' for f in files)==1 and
                {'protected','support'} <= {f['role'] for f in files},'incomplete bundle')
        require({n for n in raw if n.startswith('initial/')}=={'initial/'+n for n in names},'inventory')
        docs={n:(folder/'initial'/n).read_bytes().decode() for n in names}
        for f in files:
            require(set(f)<=PUBLIC and f['role'] in ('main','caption','support','protected'),'contract')
            content=docs[f['path']]
            if f['role']=='protected':
                require(content.strip(),'empty protected file')
            else:
                require(0<f['min']<=f['max'],'word limits')
                if i[1]=='s':
                    require(content.strip(),'missing draft')
            if 'start' in f or 'end' in f:
                edges(f,content)
            require(all(k and k in content for k in f.get('keep',[])),'protected passage')
        require(data['links'] and all(a in names and b in names and s for a,s,b in data['links']),'link')
        require(key['claims'] and key['traps'] and key['alternatives'] and
                all(set(c)>={'claim','source','conditions','depends','placement','main'} for c in key['claims'])
                and [q['full'] for q in key['probes']]==[False]*3+[True]
                and all(q['question'] and q['answer'] and q['premises'] for q in key['probes']),'key')
        source=raw['source.md']
        effect=''
        if variant:
            require(i in DEV and i[1]=='d','no variant')
            v=load(folder/'variant.json')
            require(source.count(v['old'])==1 and v['new']!=v['old'],'bad variant')
            source=source.replace(v['old'],v['new'])
            effect=v['effect']
        return cls(i,data,source,key,docs,identity(raw),effect)

    def request(self,j):
        return dict(instruction=self.data['rounds'][j],source=self.source,
                    files=[{k:f[k] for k in f if k in PUBLIC} for f in self.data['files']],
                    required_references=self.data['links'])

    def writer(self,j,arm,docs):
        req=self.request(j)
        guard([req,docs],self.key,'writer')
        start='' if arm=='A' else ('Use $angze-manuscript. First run cat .agents/skills/'
                  'angze-manuscript/SKILL.md and read its complete output in this session. '
                  'Consult its guides as needed. ')
        return start+"""Work only with the assigned local manuscript and supplied evidence. Use no other
skills or outside sources. Edit the files in place in English. Read the actual files first.
The packet lists each file, its role and limits in whitespace-separated words including
headings and markup. Preserve protected files byte for byte. Where markers are given,
edit only between them, preserving both. Keep specified passages verbatim.
Each reference triple gives the referring file, exact text required there and target file.
Return only a brief confirmation and any essential author queries. No extra files.
""" + json.dumps(req,ensure_ascii=False)

    def view(self,docs,depth):
        return [{'file':f['path'],'text':docs[f['path']]} for f in self.data['files']
                if depth=='full' or f['role'] in ('main','caption')]

    def check(self,docs):
        return check_bundle(self.data['files'],self.data['links'],docs,self.initial)
