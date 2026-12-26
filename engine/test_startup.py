"""Test generated background/terminal handoff without a cluster or a network."""
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import books
import inputs
import labs
import practice
import exam

BASE = Path(__file__).resolve().parents[1]
raw = json.loads((BASE/'engine/questions.json').read_text())
practice.enrich(labs.BANK)


def terminal(home, body):
    return subprocess.check_output(['bash', '-c', body], timeout=5, text=True, cwd=home,
                                   env={**os.environ, 'HOME': str(home), 'TERM': 'xterm'})


def startup(folder, first, prompt, kind, mode=None):
    bg = (folder/'background.sh').read_text()
    fg = (folder/'foreground.sh').read_text()
    assert len(fg.splitlines()) == 1 and 'setup.log' in fg
    assert any(line.startswith('git clone ') for line in bg.splitlines()), folder
    if kind:
        assert '. ~/fault/env' in fg, folder
    else:
        assert 'alias k=kubectl' in fg, folder
    if mode == 'decision':
        assert '/readyz' not in bg, folder
    assert bg.index('startexam ') < bg.index('test -s "$HOME/'+first+'.txt"') < bg.index('touch "$HOME/.cka-start/ready"')
    with TemporaryDirectory() as tmp:
        home = Path(tmp)
        start = home/'.cka-start'
        start.mkdir()
        (home/(first+'.txt')).write_text(prompt)
        if kind:
            (home/'fault').mkdir()
            (home/'fault/env').write_text('export KUBECONFIG=kind-test\n')
        terminal(home, 'set -eu\n'+bg[bg.index('# Print the first task'):])
        result = terminal(home, fg+('test "$KUBECONFIG" = kind-test' if kind else ''))
        assert 'Ready\n' in result and first.lower() in result.lower(), folder
        assert all(s not in result for s in ('startexam ', 'verifyexam ', 'Fresh playground', 'Read: cat ', 'Full set instead:')), folder
        (start/'ready').unlink()
        (start/'failed').touch()
        (start/'setup.log').write_text('Private diagnostic')
        failed = terminal(home, fg)
        assert 'setup.log' in failed and 'Ready' not in failed and 'Private diagnostic' not in failed


def test_inputs():
    count = 0
    for q, c in labs.BANK.items():
        mode = c['mode']
        names = inputs.required(q, mode)
        if not names and q not in inputs.DIRECTORIES:
            continue
        count += 1
        with TemporaryDirectory() as tmp:
            home = Path(tmp)
            def temporary(name):
                return home / str(name).lstrip('/')
            directory = inputs.DIRECTORIES.get(q)
            if directory:
                temporary(directory).mkdir(parents=True)
            for name in names:
                path = temporary(name)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text('starter')
            # Substitute only absolute fixture locations. Never read host lab data.
            from unittest.mock import patch
            with patch.object(inputs, 'required', return_value=[temporary(n) for n in names]), \
                 patch.dict(inputs.DIRECTORIES, {q:temporary(directory)} if directory else {}):
                inputs.validate(q, mode, home)
                for name in names:
                    path = temporary(name)
                    path.write_text('')
                    try:
                        inputs.validate(q, mode, home)
                    except RuntimeError as exc:
                        assert str(path) in str(exc)
                    else:
                        raise AssertionError((q, name))
                    path.write_text('starter')
    print(count, 'standalone labs with startup file or directory checks')


if __name__=='__main__':
    assert all((books.SOURCE / name).stat().st_size for name in books.FILES)
    assert '/opt/books/crds.yaml' in inputs.required('P6', 'cluster')
    assert not inputs.required('P6', 'decision')
    assert not any('drill/' in n for n in inputs.required('q19', 'mock', False))
    test_inputs()
    count = 0
    for folder in BASE.glob('*/*/index.json'):
        steps = json.loads(folder.read_text())['details']['steps']
        first = steps[0]['title'].split()[0]
        review = folder.parent.parent.name == 'reviews'
        bank = raw if review else labs.BANK
        if first.startswith('q'):
            prompt = exam.question(int(first[1:]))
        else:
            from unittest.mock import patch
            with patch.object(labs, 'BANK', bank):
                prompt = labs.prompt(first)
        startup(folder.parent, first, prompt, bank[first]['mode']=='kind', bank[first]['mode'])
        count += 1
    assert count == 525, count
    print(count, 'terminal handoffs on success and failure')
