"""Opt-in local study. No skill installation or network access in dry runs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from continuity import BASE, V, HERE, SKILL, NAME, runtime, exclusive, immutable, fingerprint, pin
from bundle import DEV, PILOT, COHORTS, RESERVE, SUBSET, Project, changes, load, require
from cases import save
from judges import judge, prefer, endpoint, reading
from validate_sources import identity
import run

STUDY=BASE/'papers'
PROTOCOL='bundle-2.0'


def seal(paths):
    return {i:identity_from_folder(i) for i in paths}


def identity_from_folder(i):
    from validate_sources import packet
    return identity(packet(V/'projects'/i))


def settings():
    return dict(model='gpt-6.3-astra',effort='low',seed=7319,assessment=PROTOCOL,
                tools='workspace-write for authors, read-only assessors, no web/memory/subagents',
                context='default model context, no clipping',show_descriptions=True,
                runtimes={'A':None,'B':fingerprint(runtime('B')),'C':fingerprint(SKILL)},
                controller=pin([*(V/f for f in ('study.py','bundle.py','judges.py','continuity.py','validate_sources.py')),V/'protocol.md',V/'design.md',V/'followup.md',V/'confirmation.md',
                                V/'membership.md',V/'support.md',V/'dependencies.md',V/'controls.json',
                                HERE/'cases.py',HERE/'run.py',HERE/'assess.py']))


def cohort(ids):
    selected=set(ids)
    for group in COHORTS.values():
        if selected & set(group):
            require(selected<=set(group),'separate cohorts')
            return group
    raise ValueError('no reserved project')


def verify_reserve(ids,lock,config):
    if set(ids)&set(RESERVE):
        require(lock and re.fullmatch('[a-f0-9]{64}',lock),'reserve requires --freeze')
        saved=load(BASE/'freezes'/(lock+'.json'))
        require(saved['config']==config and identity(saved)==lock,'freeze mismatch')
        require(saved['projects']==seal(cohort(ids)),'reserved inputs changed')


def register(args):
    config=settings()
    if args.action=='freeze':
        require(args.confirm_freeze,'explicit --confirm-freeze required')
        require(not args.ids and args.set!='controls' and not args.variant,'freeze a whole cohort')
        selection=COHORTS.get(args.set,PILOT)
        data=dict(config=config,projects=seal(selection))
        token=identity(data)
        immutable(BASE/'freezes'/(token+'.json'),data)
        print(token)
        return
    require(re.fullmatch('[a-zA-Z0-9_-]+',args.run),'run name')
    group=COHORTS.get(args.set,DEV)
    ids=args.ids or group
    if args.set in COHORTS:
        require(set(ids)<=set(group),'wrong cohort')
    if args.set=='controls':
        require(not args.ids and not args.variant,'controls only')
        ids=[]
    require(set(ids)<=set(DEV+RESERVE) and len(set(ids))==len(ids),'selection')
    verify_reserve(ids,args.freeze,config)
    require(not args.variant or all(i in DEV and i[1]=='d' for i in ids),'variant')
    require(not (set(ids)&set(DEV) and set(ids)&set(RESERVE)),'separate splits')
    plan={i:('ABC' if i[:2] in SUBSET and not args.variant else 'BC') for i in ids}
    root=STUDY/args.run
    args.config=config
    manifest=dict(config=config,freeze=args.freeze,plan=plan,variant=args.variant,
                  projects=seal(ids),timeout=args.timeout,controls=not ids)
    if args.action=='plan':
        print(json.dumps(manifest,indent=2))
        return
    if args.action in ('summary','ingest','import'):
        require((root/'manifest.json').is_file(),'existing run required')
    require(not args.live or args.action in ('write','assess','run','probe'),'unexpected live flag')
    require(args.live or args.action not in ('write','assess','run','probe'),'use --live')
    immutable(root/'manifest.json',manifest)
    if ids and args.live:
        exclusive()
        probe(args,root)
        if args.action=='probe':
            return
    if not ids:
        rows={}
        for idx,case in enumerate(load(V/'controls.json')):
            choice=prefer(args,root/str(idx),str(idx),'LR',case['task'],
                          {'L':case['left'],'R':case['right']})
            rows[str(idx)]=dict(expect=case['expect'],choice=choice)
    else:
        def process(i):
            project=Project.read(i,args.variant)
            require(project.fingerprint==manifest['projects'][i],'project changed')
            if i in DEV and args.live:
                verdict=load(BASE/'audits'/project.fingerprint/'verdict.json')
                require(verdict['valid'] and not verdict['blockers'],'unresolved audit')
            return evaluate(args,root,project,plan[i])
        with ThreadPoolExecutor(args.jobs) as pool:
            rows=dict(zip(ids,pool.map(process,ids)))
    if args.action in ('run','summary','assess','ingest'):
        result=dict(rows=rows,manifest=identity(manifest))
        path=root/('summary-'+identity(result)[:16]+'.json')
        immutable(path,result)
        print(path.name,[(i,r.get('primary')) for i,r in rows.items()],flush=True)


def workspace(path,arm,files):
    require(not path.resolve().is_relative_to(HERE.parents[1]) and not list(path.iterdir()),'unsafe workspace')
    subprocess.run(['git','init','-q','--template='],cwd=path,check=True)
    for name,body in files.items():
        (path/name).write_bytes(body.encode())
    if arm!='A':
        package=path/'.agents/skills'/NAME
        shutil.copytree(runtime(arm),package)
        require(fingerprint(package)==fingerprint(runtime(arm)),'copy mismatch')


def probe(ctx,root):
    catalogues={}
    for arm in 'ABC':
        out=root/'discovery'/arm
        f=out/'record.json'
        if not f.exists():
            for n in (1,2):
                attempt=out/str(n)
                if attempt.exists():
                    continue
                with tempfile.TemporaryDirectory() as d:
                    path=Path(d).resolve()
                    workspace(path,arm,{})
                    value=run.invoke(ctx.config,path,'No tools. List only available skills beginning with angze-, one per line.',attempt,ctx.timeout)
                immutable(attempt/'record.json',value)
                if value['status']=='done' and not value['commands']:
                    immutable(f,value)
                    break
            else:
                raise ValueError('probe unavailable')
        catalogues[arm]=sorted(set(re.findall(r'angze-[a-z-]+',load(f)['response'])))
    require(catalogues['A'] and NAME not in catalogues['A'] and
            sorted(catalogues['A']+[NAME])==catalogues['B']==catalogues['C'],'unmatched discovery')
    immutable(root/'catalogues.json',catalogues)


# Accept a literal round trip only after observing the assigned guide text.
_ADDRESS = r'(?:[0-9]+|/## [A-Za-z ]+/)'
_RANGE = rf'{_ADDRESS}(?:,{_ADDRESS})?p'
_READ = rf"(?:cat|(?:head|tail) -[0-9]+|sed -n '{_RANGE}(?:;{_RANGE})*') [a-z-]+\.md; "
_RETURN = re.compile(rf'(?:/bin/zsh -lc ")?cd \.agents/skills/{NAME}/references; '
                     rf'(?P<reads>(?:{_READ})+)cd \.\./\.\./\.\./\.\.(?=; |"?$)')


def navigation(cmd,body,guides):
    match=_RETURN.match(cmd)
    if not match or re.search(r'(?im)^(?:.*cd:|.*no such file|.*permission denied)',body):
        return cmd
    observed=set(body.splitlines())
    for filename in re.findall(r'([a-z-]+\.md); ',match['reads']):
        if not any(len(line)>35 and line in observed for line in guides.get(filename,())):
            return cmd
    # Inspect the entire remainder, including additional parent traversals.
    return cmd[match.end():]


def trace(events,arm):
    reads=run.evidence(events)
    entry=(runtime(arm)/'SKILL.md').read_text().strip() if arm!='A' else ''
    lines={g.name:g.read_text().splitlines() for g in (runtime(arm)/'references').glob('*.md')} if entry else {}
    outputs=[]
    commands=[]
    for line in events.splitlines():
        event=json.loads(line)
        item=event.get('item',{})
        if event.get('type')!='item.completed' or item.get('type')!='command_execution':
            continue
        cmd=item.get('command','')
        if item.get('exit_code')==0:
            body=item.get('aggregated_output','')
            outputs.append((cmd,body))
            cmd=navigation(cmd,body,lines)
        commands.append(cmd)
    full=bool(entry) and any(NAME in cmd and entry in body for cmd,body in outputs)
    partial=bool(entry) and any(NAME in cmd and any(line in body for line in entry.splitlines()
                               if len(line)>35) for cmd,body in outputs)
    guides={name for name,content in lines.items()
            if any(Path(name).stem in cmd and any(len(s)>=12 and s in body for s in content)
                   for cmd,body in outputs)}
    foreign=sorted(set(reads['reads'])-{NAME})
    uncertain=any(re.search(r"""(/evals/|/results/|\.\./|(?<![\w.])\.\.(?=[\s;&|"']|$)|/\.codex/skills/|/\.agents/skills/)""",c)
                  or str(HERE.parents[1]) in c or (arm=='A' and NAME in c) for c in commands)
    return dict(full=full,partial=partial and not full,other=foreign,guides=sorted(guides),
                clean=not foreign and not uncertain and (arm=='A' or full),uncertain=uncertain)


def capture(path,project,before):
    after=run.inventory(path)
    names=set(project.initial)
    failures=['outside contract: '+k for k in sorted(before.keys()|after.keys())
              if k not in names and after.get(k)!=before.get(k)]
    docs={}
    for name in names:
        if after.get(name) is None:
            failures.append('absent or nonregular '+name)
            continue
        try:
            docs[name]=after[name].decode()
        except UnicodeError:
            failures.append('invalid UTF-8 '+name)
    counts,errors=project.check(docs)
    return docs,counts,failures+errors


def write_round(ctx,out,project,j,arm,docs):
    prompt=project.writer(j,arm,docs)
    row=out/'submitted.json'
    signature=identity([arm,j,prompt,docs])
    if row.exists():
        saved=load(row)
        require(saved['input']==signature and saved['digest']==identity(saved['record']),'changed submission')
        return saved['record']
    if ctx.action not in ('run','write','prepare','import'):
        return None
    immutable(out/'input.json',dict(input=signature,files=docs,prompt=prompt))
    request=out/'manual-request.json'
    if ctx.action in ('run','write'):
        require(not request.exists(),'manual workspace pending')
    if ctx.action=='prepare':
        if not request.exists():
            path=Path(tempfile.mkdtemp(prefix='paper-')).resolve()
            workspace(path,arm,docs)
            immutable(request,dict(workspace=str(path),prompt=prompt,initial=signature))
        print(request,flush=True)
        return None
    with tempfile.TemporaryDirectory() as d:
        path=Path(d).resolve()/'first'
        path.mkdir()
        workspace(path,arm,docs)
        before=run.inventory(path)
        if ctx.action=='import':
            if not (out/'manual.json').exists():
                return None
            req=load(request)
            path=Path(req['workspace']).resolve()
            require(path.parent==Path(tempfile.gettempdir()).resolve() and path.name.startswith('paper-')
                    and req['prompt']==prompt and req['initial']==signature,'manual workspace mismatch')
            response=load(out/'manual.json')
            require(response['conditions'].strip() and response['response'].strip(),'manual record')
            exposure=dict(clean=False,manual=True,conditions=response['conditions'])
            before={k:v for k,v in before.items() if not k.startswith('.git/')}
            before.update({k:v for k,v in run.inventory(path).items() if k.startswith('.git/')})
        else:
            for n in (1,2):
                attempt=out/str(n)
                if attempt.exists():
                    continue
                if n==2:
                    retry=Path(d)/'retry'
                    retry.mkdir()
                    path=retry
                    workspace(path,arm,docs)
                    before=run.inventory(path)
                response=run.invoke(ctx.config,path,prompt,attempt,ctx.timeout)
                save(attempt/'record.json',response)
                if response['status']=='done':
                    break
            else:
                return None
            exposure=trace((attempt/'events.jsonl').read_text(),arm)
        submitted,counts,errors=capture(path,project,before)
        record=dict(files=submitted,counts=counts,hard=errors,exposure=exposure,
                    diff=changes(docs,submitted),reply=response['response'])
        immutable(row,dict(input=signature,record=record,digest=identity(record)))
        print(project.ident,arm,j+1,counts,errors,exposure['clean'],flush=True)
        return record


def evaluate(ctx,root,p,arms):
    parent=root/'runs'/p.ident
    drafts={}
    results={}
    for arm in arms:
        docs=p.initial
        records=[]
        for j in range(len(p.data['rounds'])):
            r=write_round(ctx,parent/arm/str(j+1),p,j,arm,docs)
            if not r:
                break
            records.append(r)
            docs=r['files']
            if set(docs)!=set(p.initial):
                break
        results[arm]=dict(rounds=len(records),counts=[r['counts'] for r in records],
                          artifact=[r['hard'] for r in records],clean=False)
        if len(records)!=len(p.data['rounds']) or set(docs)!=set(p.initial):
            continue
        drafts[arm]=records
    if ctx.action in ('prepare','import','write'):
        return results
    task=dict(original=p.initial,requests=p.data['rounds'],contract=p.request(0))
    pairs={}
    for pair in ('BC','AC'):
        if not set(pair)<=drafts.keys():
            continue
        outputs={a:p.view(drafts[a][-1]['files'],'full') for a in pair}
        flips=[False,True] if pair=='BC' and p.ident in RESERVE and p.ident[:2] in SUBSET else [False]
        for flip in flips:
            name=pair+('-reverse' if flip else '')
            pairs[name]=prefer(ctx,parent/'pairs'/name,p.ident,pair,task,outputs,flip)
    for arm,records in drafts.items():
        path=parent/arm
        review=judge(ctx,path/'review','review',dict(task=task,claims=p.key,amendment=p.variant,
                submissions=[dict(manuscript=p.view(r['files'],'full'),issues=r['hard']) for r in records]))
        if not review:
            continue
        failures=[e for r in records for e in r['hard']]+[e for r in review['rounds'] for e in r['hard']]
        level=0 if failures else review['level']
        readers={}
        depths=['full'] if p.ident in DEV else ['main','full']
        if p.ident in RESERVE and p.ident[:2] in SUBSET:
            depths.append('full-repeat')
        for depth in depths if not p.variant else []:
            readers[depth]=reading(ctx,path/depth,p,records[-1]['files'],depth.split('-')[0],level)
        manual=any(load(x)['kind']!='independent-model' for x in path.rglob('accepted.json'))
        clean=not manual and all(r['exposure']['clean'] for r in records)
        if p.ident in RESERVE:
            clean=clean and all(readers.values())
        results[arm].update(clean=clean,hard=failures,level=level,review=review,readers=readers,
                    repairs=len(review['required']),whole5=all((readers.get(d) or {}).get('level')==5
                                                            for d in ('main','full')) if p.ident in RESERVE else None)
    return dict(arms=results,primary=endpoint(results.get('B'),results.get('C')),preferences=pairs)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices='plan probe prepare import write run assess export ingest summary freeze'.split())
    parser.add_argument('--run',default='pilot')
    parser.add_argument('--ids',nargs='+')
    parser.add_argument('--set',choices=['development',*COHORTS,'controls'],default='development')
    parser.add_argument('--variant',action='store_true')
    parser.add_argument('--freeze')
    parser.add_argument('--confirm-freeze',action='store_true')
    parser.add_argument('--jobs',type=int,choices=range(1,5),default=2)
    parser.add_argument('--timeout',type=int,default=900)
    parser.add_argument('--live',action='store_true')
    args=parser.parse_args()
    require(args.timeout>0,'timeout')
    register(args)


if __name__=='__main__':
    main()
