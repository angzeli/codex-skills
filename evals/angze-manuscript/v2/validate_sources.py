"""Independent source audit, separate from the writer and the editorial assessors."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import tempfile
import json

from continuity import BASE, V, digest, load, save, require
from run import invoke


def packet(path):
    return {str(f.relative_to(path)):f.read_bytes().decode() for f in sorted(path.rglob('*')) if f.is_file()}


def identity(data):
    return digest(json.dumps(data,sort_keys=True).encode())


def audit(path):
    data = packet(path)
    dest = BASE/'audits'/identity(data)
    result = dest/'verdict.json'
    if not result.exists():
        prompt = """No tools. Independently check this synthetic project for a writing experiment.
Recalculate numbers and validate logic, claims, solvability, cross-file consistency and scope.
The initial draft is intentionally flawed. Grade feasibility of the assignment, not the draft.
If present evaluate the variant as a separate changed experiment against its effect.
Return only JSON {"valid":true,"checks":["precise calculation or dependency"],"blockers":[]}.
False only for material errors that prevent a fair test. Identify exact corrections.
""" + json.dumps(data,ensure_ascii=False)
        with tempfile.TemporaryDirectory() as tmp:
            r = invoke(dict(model='gpt-6.3-astra',effort='low'),Path(tmp).resolve(),prompt,dest,480,True)
        save(dest/'record.json',r)
        require(r['status']=='done' and not r['commands'], 'audit unavailable')
        answer = json.loads(r['response'].strip().removeprefix('```json').removesuffix('```'))
        require(type(answer['valid']) is bool and answer['checks'] and
                isinstance(answer['blockers'],list),'invalid audit')
        save(result,answer)
    print(path.name, identity(data)[:12], load(result)['valid'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('ids',nargs='+')
    parser.add_argument('--live',action='store_true',required=True)
    parser.add_argument('--jobs',type=int,choices=[1,2,3],default=2)
    args=parser.parse_args()
    paths=[V/'projects'/i for i in args.ids]
    require(all(p.parent==V/'projects' and p.name not in ('.','..') and p.is_dir()
                and not p.is_symlink() for p in paths),'bad project')
    with ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(audit,paths))
