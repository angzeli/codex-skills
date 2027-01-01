"""Offline controller tests. Synthetic sessions never enter the evidence tree."""
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from bundle import Project, DEV, PILOT, FOLLOWUP, CONFIRMATION, MEMBERSHIP, SUPPORT, DEPENDENCIES, RESERVE, changes, check_bundle, guard
from continuity import immutable, load, save, runtime, fingerprint, HISTORY, PANEL
from cases import fixtures, writer_prompt, initial
from assess import score
from judges import coordinates, endpoint, judge, order, validate, prefer
from study import cohort, verify_reserve, trace, write_round, evaluate, settings, workspace, register


def context(action='summary'):
    return SimpleNamespace(action=action,live=False,timeout=30,config=dict(seed=7319))


class BundleTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        self.project=Project.read('rs1')

    def test_packages(self):
        for i in DEV+RESERVE:
            p=Project.read(i)
            if i[1]=='s':
                self.assertFalse(p.check(p.initial)[1])
            elif i in DEV:
                self.assertTrue(Project.read(i,True).variant)
            for j in range(len(p.data['rounds'])):
                self.assertNotIn('split',p.request(j))
                self.assertNotIn('claims',p.request(j))
                self.assertNotIn('$angze-manuscript',p.writer(j,'A',p.initial))
                self.assertEqual(p.writer(j,'B',p.initial),p.writer(j,'C',p.initial))

    def test_incomplete_swapped_and_protected(self):
        p=self.project
        for key in p.initial:
            docs=p.initial.copy()
            docs.pop(key)
            self.assertTrue(p.check(docs)[1])
        docs=p.initial.copy()
        docs['caption.md'],docs['main.md']=docs['main.md'],docs['caption.md']
        self.assertTrue(p.check(docs)[1])
        for key in ['audit.csv','appendix.md']:
            docs=p.initial.copy()
            docs[key]=' '+docs[key]
            self.assertTrue(p.check(docs)[1])
        docs=p.initial.copy()
        docs['main.md']=docs['main.md'].replace('Imagine a dash','Picture a dash')
        self.assertTrue(p.check(docs)[1])

    def test_link_and_tex(self):
        docs=self.project.initial.copy()
        docs['main.md']=docs['main.md'].replace('Table 1','Table 7')
        self.assertTrue(any('requires' in s for s in self.project.check(docs)[1]))
        values={'x.tex':r'\ref{missing}'}
        self.assertTrue(check_bundle([dict(path='x.tex',role='protected')],[],values,values)[1])

    def test_allowlist(self):
        for key in ('inference','guidance','rationale','errors','alternatives'):
            with self.assertRaises(ValueError):
                guard(['SECRET'],{key:'SECRET'},'writer')
        p=self.project
        for item in ['answer','question','premises']:
            with self.assertRaises(ValueError):
                guard(p.key['probes'][0][item],p.key,'reader')
        p.data['hidden']='SECRET'
        p.key['inference']='SECRET'
        self.assertNotIn('SECRET',p.writer(0,'B',p.initial))
        self.assertLess(len(p.view(p.initial,'main')),len(p.view(p.initial,'full')))

    def test_reserved_explicit_ids_before_any_workspace(self):
        for i in ['ed2','ed3','ed4','ed5','ed6','ed7']:
            for action in ('write','run','prepare','import','summary','ingest','assess','export','plan'):
                args=SimpleNamespace(action=action,run='offline',ids=[i],set='development',freeze=None)
                with patch('study.settings',return_value={}),self.assertRaisesRegex(ValueError,'freeze'):
                    register(args)
        with self.assertRaises(ValueError):
            verify_reserve(['ed2'],'../not-a-lock',{})

    def test_distinct_reserve_locks(self):
        from validate_sources import identity
        from study import seal
        self.assertEqual(cohort(['cs2']),PILOT)
        self.assertEqual(cohort(['cs3']),FOLLOWUP)
        self.assertEqual(cohort(['cs4']),CONFIRMATION)
        self.assertEqual(cohort(['cs5']),MEMBERSHIP)
        self.assertEqual(cohort(['cs6']),SUPPORT)
        self.assertEqual(cohort(['cs7']),DEPENDENCIES)
        self.assertEqual(len(set(RESERVE)),48)
        with self.assertRaisesRegex(ValueError,'separate cohorts'):
            cohort(['rs4','cs5'])
        with self.assertRaisesRegex(ValueError,'separate cohorts'):
            cohort(['cs4','ts3'])
        with self.assertRaisesRegex(ValueError,'separate cohorts'):
            cohort(['cs3','cs2'])
        saved=dict(config={},projects=seal(PILOT))
        with patch('study.load',return_value=saved):
            verify_reserve(['cs2'],identity(saved),{})
            with self.assertRaisesRegex(ValueError,'reserved inputs changed'):
                verify_reserve(['cs3'],identity(saved),{})
            with self.assertRaisesRegex(ValueError,'reserved inputs changed'):
                verify_reserve(['cs4'],identity(saved),{})
            with self.assertRaisesRegex(ValueError,'reserved inputs changed'):
                verify_reserve(['cs5'],identity(saved),{})
            with self.assertRaisesRegex(ValueError,'reserved inputs changed'):
                verify_reserve(['cs6'],identity(saved),{})
            with self.assertRaisesRegex(ValueError,'reserved inputs changed'):
                verify_reserve(['cs7'],identity(saved),{})
        for name,ident in [('reserve','cs3'),('followup','cs2'),('followup','cs4'),
                           ('confirmation','cs3'),('confirmation','cs5'),('membership','cs4'),
                           ('support','cs5'),('membership','cs6'),
                           ('dependencies','cs6'),('support','cs7')]:
            args=SimpleNamespace(action='plan',ids=[ident],run='offline',set=name,freeze=None)
            with patch('study.settings',return_value={}),self.assertRaisesRegex(ValueError,'wrong cohort'):
                register(args)

    def test_manifest_and_input_identity(self):
        path=self.root/'manifest.json'
        immutable(path,{'seed':1})
        with self.assertRaises(ValueError):
            immutable(path,{'seed':2})
        with self.assertRaises(ValueError):
            Project.read('../td1')
        with self.assertRaises(ValueError):
            Project.read('ts1',True)

    def test_packet_preserves_bytes(self):
        from validate_sources import packet
        (self.root/'data').write_bytes(b'a\r\n')
        self.assertEqual(packet(self.root)['data'],'a\r\n')

    def test_manual_protection_and_isolation(self):
        p=self.project
        out=self.root/'manual'
        write_round(context('prepare'),out,p,0,'A',p.initial)
        path=Path(load(out/'manual-request.json')['workspace'])
        import shutil
        self.addCleanup(shutil.rmtree,path)
        with self.assertRaisesRegex(ValueError,'pending'):
            write_round(context('write'),out,p,0,'A',p.initial)
        (path/'audit.csv').write_bytes(b'altered')
        save(out/'manual.json',dict(conditions='simulation',response='done'))
        item=write_round(context('import'),out,p,0,'A',p.initial)
        self.assertFalse(item['exposure']['clean'])
        self.assertIn('audit.csv protected bytes',item['hard'])

    def test_recorded_judgement(self):
        path=self.root/'review'
        data=dict(questions=['why'])
        save(path/'manual.json',dict(answers=['first']))
        result=judge(context('ingest'),path,'answer',data)
        self.assertEqual(judge(context(),path,'answer',data),result)
        with self.assertRaises(ValueError):
            judge(context(),path,'answer',dict(questions=['changed']))

    def test_denominators(self):
        from metrics import outcomes
        data={'rows':{k:dict(primary=v) for k,v in enumerate(['C','B',None,'tie','neither'])}}
        self.assertEqual(outcomes(data),dict(planned=5,B=1,C=1,incomplete=1,tie=1,neither=1))

    def test_round_resume_and_rejected_drift(self):
        p=self.project
        changed=dict(p.initial)
        changed['main.md']+='\n'
        def local(config,path,prompt,out,timeout):
            out.mkdir(parents=True)
            (path/'main.md').write_text(changed['main.md'])
            (out/'events.jsonl').write_text('')
            return dict(status='done',response='Updated.')
        with patch('study.run.invoke',local):
            ctx=context('write')
            row=write_round(ctx,self.root/'1',p,0,'A',p.initial)
            self.assertEqual(row['files'],changed)
            write_round(ctx,self.root/'2',p,1,'A',row['files'])
            self.assertEqual(load(self.root/'2/input.json')['files'],changed)
            with self.assertRaises(ValueError):
                write_round(ctx,self.root/'2',p,1,'A',p.initial)
        self.assertIn('main.md',changes(p.initial,changed))

    def test_missing_not_failure(self):
        def denied(config,path,prompt,out,timeout):
            return dict(status='blocked',reason='offline')
        with patch('study.run.invoke',denied):
            out=self.root/'fail'
            self.assertIsNone(write_round(context('write'),out,self.project,0,'A',self.project.initial))
            self.assertFalse((out/'submitted.json').exists())
            self.assertEqual(len(list(out.glob('*/record.json'))),2)
        observed=evaluate(context(),self.root,self.project,'BC')
        self.assertIsNone(observed['primary'])
        self.assertEqual(observed['arms']['B']['rounds'],0)

    def test_citations(self):
        view=[dict(file='m',text='First.\nSeparate premise.'),dict(file='s',text='Line. Line.')]
        pair=[dict(file='m',quote='First.',occurrence=1),dict(file='s',quote='Line.',occurrence=2)]
        self.assertEqual(coordinates(view,pair)[1]['start'],6)
        self.assertIsNone(coordinates(view,[]))
        self.assertIsNone(coordinates(view,[dict(pair[0],quote='First. Separate')]))
        self.assertIsNone(coordinates(view,[dict(pair[0],file='s')]))
        self.assertIsNone(coordinates(view,[dict(pair[1],occurrence=3)]))
        self.assertIsNone(coordinates(view,[dict(pair[0],quote='a '*61)]))

    def test_primary_denominators(self):
        ok=dict(hard=[],repairs=1,clean=True)
        bad=dict(ok,hard=['wrong'])
        outcomes=[endpoint(x,y) for x,y in [(ok,bad),(bad,ok),(ok,ok),(bad,bad),
                  (ok,None),(dict(ok,clean=False),ok),(dict(ok,repairs=2),ok)]]
        self.assertEqual(outcomes,['B','C','tie','neither',None,None,'C'])
        self.assertEqual(len([x for x in outcomes if x]),5)

    def test_order_and_nulls(self):
        self.assertEqual(order(1,'x','BC')[::-1],order(1,'x','BC',True))
        self.assertIsNone(judge(context(),self.root,'answer',{}))
        with self.assertRaises(ValueError):
            validate('answer',dict(answers=[]),dict(questions=['why']))
        with self.assertRaises(ValueError):
            validate('preference',dict(choice='C',why='x',left='y',right='z'),{})

    def test_guide_return(self):
        def event(cmd,body,code=0):
            return json.dumps(dict(type='item.completed',item=dict(type='command_execution',
                              command=cmd,exit_code=code,aggregated_output=body)))
        entry=event('cat .agents/skills/angze-manuscript/SKILL.md',(runtime('C')/'SKILL.md').read_text())
        body=(runtime('C')/'references/argument-architecture.md').read_text()
        cmd=('/bin/zsh -lc "cd .agents/skills/angze-manuscript/references; '
             "sed -n '11,16p' argument-architecture.md; cd ../../../..; head input.csv\"")
        def check(command=cmd,output=body,code=0,arm='C'):
            return trace(entry+'\n'+event(command,output,code),arm)
        self.assertTrue(check()['clean'])
        for bad in [check(code=1),check(output=''),check(output='cd: failed\n'+body),check(arm='A')]:
            self.assertTrue(bad['uncertain'])
        for old,new in [('references','references/sub'),('manuscript','other'),('sed','cd ..; sed'),
                        ('../../../..','../../..'),('../../../..','../../../../..'),
                        ('head input.csv','cd ..'),('head input.csv',"cd '..'"),('input.csv','../input.csv'),
                        ('input.csv','/tmp/.agents/skills/a'),('input.csv','/tmp/results/output'),
                        ('argument-architecture','unknown')]:
            with self.subTest(new=new):
                self.assertTrue(check(cmd.replace(old,new))['uncertain'])

    def test_competitors(self):
        event=dict(type='item.completed',item=dict(type='command_execution',
                   command='cat foreign/SKILL.md',exit_code=0,aggregated_output='name: foreign'))
        result=trace(json.dumps(event),'A')
        self.assertFalse(result['clean'])
        self.assertEqual(result['other'],['foreign'])

    def test_legacy(self):
        cases,keys=fixtures()
        self.assertEqual(len(PANEL),37)
        self.assertEqual(len({cases[i]['family'] for i in PANEL}),33)
        self.assertEqual(len(cases),159)
        remaining={i for i,c in cases.items() if 'prompt' not in c}-set(PANEL)
        self.assertEqual(len(remaining),82)
        self.assertTrue(all(cases[i]['mode']=='text' for i in remaining))
        self.assertEqual(len([i for i in PANEL if cases[i]['mode']=='sequence']),6)
        for i in PANEL:
            self.assertTrue(writer_prompt(cases[i],'treatment').endswith(writer_prompt(cases[i],'baseline')))
        self.assertEqual(score([],None,None,False)['transfer'],'inapplicable')
        self.assertIsNone(score([],None,None,True)['level'])


if __name__=='__main__':
    unittest.main()
