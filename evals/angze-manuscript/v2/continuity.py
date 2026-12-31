"""Use the unchanged legacy writer, assessment and scoring paths for one runtime."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import re
import sys

V = Path(__file__).resolve().parent
sys.path.insert(0, str(V.parent))
import run
import assess
from cases import (HERE, RESULTS, NAME, SKILL, fingerprint, fixtures, load, save, require,
                   initial, writer_prompt, word_count)

BASE = RESULTS/'v2'
HISTORY = '06ef88a37deed4957a4e1e07f9d89f1d0b513600f5952531aa996ec5ed5361ff'
PANEL = 't1 t1-finite t2 t3 h1 h10 h35 h90 c1 c1-late c2 c2-order c3 h2 h71 h76 h86 e1 e1-missing e3 e4 h7 h20 h25 h29 h52 h57 h79 h94 h99 s1 s2 s3 s4 h9 h59 h77'.split()
DIAGNOSTIC = 'h52 h59 h57 s3 t2'.split()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def immutable(path, data):
    if path.exists():
        require(load(path) == data, 'changed input or result: '+path.name)
    else:
        save(path, data)


def pin(files):
    return {f.name: digest(f.read_bytes()) for f in files}


def runtime(arm):
    path = {'B':BASE/'base/skills'/NAME, 'C':SKILL, 'D':BASE/'ablation'/NAME}[arm]
    if arm == 'B':
        require(fingerprint(path) == HISTORY, 'wrong historical export')
    return path


def exclusive():
    for root in (Path.home()/'.agents', Path.home()/'.codex'):
        require(not (root/'skills'/NAME).exists(), 'ambiguous global installation')


def options():
    p = argparse.ArgumentParser()
    p.add_argument('track', choices=['route','panel','diagnostic','remainder'])
    p.add_argument('arm', choices='BCD')
    p.add_argument('run')
    p.add_argument('--case', nargs='+')
    p.add_argument('--live', action='store_true')
    p.add_argument('--jobs', type=int, choices=range(1,5), default=2)
    p.add_argument('--summary', action='store_true')
    return p.parse_args()


def main():
    args = options()
    require(re.fullmatch('[a-zA-Z0-9_-]+', args.run), 'invalid run')
    cs, keys = fixtures()
    route = args.track == 'route'
    ids = [i for i,c in cs.items() if 'prompt' in c] if route else PANEL
    files = [V/'design.md', Path(__file__), *HERE.glob('*.py'), *HERE.glob('*.json'),
             *RESULTS.glob('*.template.json'), HERE/'rubric.md', HERE/'protocol.md']
    if args.track == 'remainder':
        ids = [i for i,c in cs.items() if 'prompt' not in c and i not in PANEL]
    if args.track == 'diagnostic':
        files.append(V/'probes.json')
        probes = load(files[-1])
        for i,(case,key) in probes.items():
            require(i not in cs and case['id']==i, 'probe id')
            cs[i],keys[i] = case,key
        ids = DIAGNOSTIC + list(probes)
    if args.case:
        require(set(args.case) <= set(ids) and len(set(args.case)) == len(args.case),'wrong selection')
        ids = args.case
    config = dict(runtime=fingerprint(runtime(args.arm)),model='gpt-6.3-astra',effort='low',
                  seed=7319,show_descriptions=True,assessment='complete-span-v2',arm=args.arm,
                  controller=pin(files),plan=ids,track=args.track,tools='ephemeral workspace, read-only judges',
                  inputs={i:digest(initial(cs[i]) or b'') for i in ids})
    print(args.arm,args.track,config['runtime'],len(ids),flush=True)
    root = BASE/'continuity'/args.run/args.track/args.arm
    if not args.live and not args.summary:
        return
    if args.summary:
        require((root/'config.json').exists(), 'no such run')
    immutable(root/'config.json', config)
    run.SKILL = runtime(args.arm)
    args.action,args.timeout,args.blocked = 'judge',300,None
    arm = 'routing' if route else 'treatment'

    def one(i):
        out = root/'raw'/i/arm
        case,key = cs[i],keys[i]
        for j in range(len(case.get('rounds',[1]))):
            hidden = key.get('inference')
            require(not hidden or hidden not in writer_prompt(case,arm,j), 'inference leak')
        if args.live and not args.summary:
            if len(list(out.glob('*/attempts/*'))) < 2:
                run.write_case(args,root,config,case,key,arm)
            for role in (['instruction'] if route else ['reader','fidelity']):
                for tok,payload in assess.packets(root,case,key,7319,role):
                    if role=='fidelity' and key['transfer'] and not payload['reader']:
                        continue
                    if not (root/'assessors'/role/tok/'unavailable.json').exists():
                        assess.evaluate_packet(args,root,config,role,tok,payload)
        rows,status = assess.records_for(root,case,arm)
        if status!='done':
            return dict(status=status)
        labels,tokens = assess.labels_for(7319,i)
        tok = tokens['pair'] if route else tokens[next(k for k,v in labels.items() if v==arm)]
        grade = assess.judgement(root,'instruction' if route else 'fidelity',tok)
        result = dict(status=status, reads=[r['reads'] for r in rows],
                      guides=[r['guides'] for r in rows], full=[r['full_entry'] for r in rows],
                      selection=rows[0]['selection'],expected=key.get('select'),
                      clean=all(r['isolation']=='supported' and not set(r['reads'])-{NAME}
                                for r in rows),group=case.get('group',case.get('genre')))
        if route:
            result.update(followed=grade and grade['followed'],hard=rows[0]['failures'])
        else:
            reader=assess.judgement(root,'reader',tok)
            result.update(assess.score(rows,grade,reader,key['transfer'] is not None))
            result['words']=[word_count(case,r) for r in rows]
            for index,n in enumerate(result['words'],1):
                if n>case['budget']:
                    result['hard'].append(f"round {index} has {n} words over a limit of {case['budget']}")
                    result['level']=0
        return result

    if args.live and not args.summary:
        exclusive()
        if not (root/'discovery.json').exists():
            run.probe(root,config,300)
        require(load(root/'discovery.json')['matched'],'discovery mismatch')
    with ThreadPoolExecutor(args.jobs) as pool:
        rows = dict(zip(ids,pool.map(one,ids)))
    immutable(root/('summary-'+digest(json.dumps(rows).encode())[:16]+'.json'),rows)
    print('generated',sum(r['status']=='done' for r in rows.values()),'assessed',
          sum(r.get('followed' if route else 'level') is not None for r in rows.values()))


if __name__ == '__main__':
    main()
