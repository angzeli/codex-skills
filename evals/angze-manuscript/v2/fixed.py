"""Repeat historical questions on unchanged synthetic reader packets."""
import argparse
import re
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
    selection = p.add_mutually_exclusive_group()
    for track in ('panel', 'remainder'):
        selection.add_argument('--'+track, nargs='+', metavar='ID',
                               help=f'Reread selected IDs from one continuity {track} arm directory.')
    opt = p.parse_args()
    opt.action, opt.blocked, opt.timeout = 'judge', None, 300
    out = RESULTS/'v2/fixed'
    keys = fixtures()[1]
    tasks = []
    sources = [('h90', 'final27'), ('h94', 'final27'), ('e3', 'quote27')]
    ids = opt.panel or opt.remainder
    if ids:
        track = 'panel' if opt.panel else 'remainder'
        cfg = load(opt.original/'config.json')
        name = opt.original.resolve().parent.parent.name
        require(re.fullmatch('[a-zA-Z0-9_-]+', name) and cfg['arm'] in ('B', 'C', 'D') and
                cfg['track'] == track and cfg['seed'] == 7319 and
                set(ids) <= set(cfg['plan']) & keys.keys() and
                len(set(ids)) == len(ids),
                f'invalid {track} selection')
        sources = [(ident, '.') for ident in ids]
        out = out/track/name/cfg['arm']
    for ident, name in sources:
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
