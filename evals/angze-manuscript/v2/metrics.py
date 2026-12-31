"""Describe one immutable summary, without recomputing model decisions."""
import argparse
from collections import Counter
from pathlib import Path

from continuity import load, require
from validate_sources import identity


def outcomes(report):
    raw=report['rows']
    counts=Counter()
    for row in raw.values():
        counts['planned']+=1
        result=row['primary'] or 'incomplete'
        counts[result]+=1
    return counts


def table(report):
    print('Primary B/C',dict(outcomes(report)))
    print('Project | arm | rounds | hard | level | repairs | component words | main / full / repeat | preference BC / reversed / AC')
    for i,r in report['rows'].items():
        prefs=[(r['preferences'].get(k) or {}).get('winner','—') for k in ('BC','BC-reverse','AC')]
        for a,x in r['arms'].items():
            reader=[]
            for k in ['main','full','full-repeat']:
                y=x.get('readers',{}).get(k)
                reader.append('—' if not y else '/'.join(map(str,[y['level'],int(y['correct']),int(y['supported'])])))
            length=x['counts'][-1] if x['counts'] else {}
            print(i,a,x['rounds'],len(x['hard']) if 'hard' in x else '—',x.get('level','—'),
                  x.get('repairs','—'),length,' '.join(reader),' '.join(prefs),sep=' | ')


def compare(b,c):
    require(set(b)==set(c),'selections differ')
    result=Counter(planned=len(b))
    for i,x in b.items():
        y=c[i]
        if not all(z['status']=='done' for z in (x,y)):
            result['not generated']+=1
        elif x.get('expected') is not None:
            for label,z in zip('BC',(x,y)):
                result[label+' '+z['group']+' '+z['selection']]+=1
                result[label+' followed '+str(z['followed'])]+=1
        elif not (x['clean'] and y['clean']):
            result['exposure excluded']+=1
        elif x['level'] is None or y['level'] is None:
            result['unassessed']+=1
        else:
            result['comparable']+=1
            result['C higher' if x['level']<y['level'] else 'B higher' if x['level']>y['level'] else 'equal']+=1
            if y['level']<x['level'] or (y['transfer']=='fail' and x['transfer']=='pass'):
                print(i,x['level'],y['level'],x['transfer'],y['transfer'],y['hard'] or y['next'])
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('summary',type=Path)
    parser.add_argument('--compare',type=Path)
    args=parser.parse_args()
    data=load(args.summary)
    if args.compare:
        other=load(args.compare)
        for path,items in [(args.summary,data),(args.compare,other)]:
            config=load(path.parent/'config.json')
            require(set(config['plan'])==set(items),'selection mismatch')
        print(dict(compare(data,other)))
    else:
        require(identity(load(args.summary.parent/'manifest.json'))==data['manifest'],'wrong manifest')
        require(identity(data)[:16] in args.summary.stem,'damaged summary')
        table(data)


if __name__=='__main__':
    main()
