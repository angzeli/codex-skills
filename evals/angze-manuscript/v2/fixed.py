"""Repeat historical questions on unchanged synthetic reader packets."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cases import RESULTS, fixtures, load, save, require, fingerprint, HERE
from assess import evaluate_packet, labels_for
from run import invoke


def main():
    p = argparse.ArgumentParser()
    p.add_argument('original', type=Path)
    p.add_argument('--live', action='store_true')
    opt = p.parse_args()
    opt.action, opt.blocked, opt.timeout = 'judge', None, 300
    out = RESULTS/'v2/fixed'
    keys = fixtures()[1]
    tasks = []
    for ident, name in [('h90', 'final27'), ('h94', 'final27'), ('e3', 'quote27')]:
        labels, tokens = labels_for(7319, ident)
        token = tokens[next(k for k,v in labels.items() if v == 'treatment')]
        source = opt.original/name
        packet = load(source/'packets/reader'/(token+'.json'))
        grade = load(source/'packets/fidelity'/(token+'.json'))
        conf = load(source/'config.json')
        require(packet == dict(manuscript=grade['outputs'][-1],
                               question=keys[ident]['transfer']['question']), 'changed source')
        print(ident, conf['runtime'])
        if not opt.live:
            continue
        for trial in ('first','second','audit'):
            tasks.append((out/ident/trial, conf, token, packet, grade))

    def work(task):
        root, conf, token, packet, grade = task
        if root.name == 'audit':
            if (root/'audit.json').exists():
                return
            with tempfile.TemporaryDirectory() as tmp:
                result = invoke(conf, Path(tmp).resolve(),
                                'No tools. Independently identify the exact premises needed to answer '
                                'the question and locate each in the manuscript. Which are missing? '
                                + str(packet), root, 300, True)
            save(root/'audit.json',result)
            return
        evaluate_packet(opt, root, conf, 'reader', token, packet)
        reply = root/'judgements/reader'/(token+'.json')
        if reply.exists():
            evaluate_packet(opt, root, conf, 'fidelity', token, dict(grade,reader=load(reply)))
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(work, tasks))


if __name__ == '__main__':
    main()
