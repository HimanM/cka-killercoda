"""Shared teaching notes for standalone, numbered and terminal answers."""
import json
from pathlib import Path

NOTES = json.loads((Path(__file__).parent / 'answers/navigation.json').read_text())


def guidance(q):
    n = NOTES[q]
    extra = ''
    if n['title'] == 'Gateway API':
        extra = ' Check the installed version with kubectl explain.'
    elif 'Helm' in n['why'] or 'helm ' in n['why']:
        extra = ' Confirm the Helm version and inspect the supplied chart values.'
    elif q.startswith('T') and 'etcd' in n['title']:
        extra = ' Check version-specific flags with etcdctl or etcdutl help on the host.'
    if n.get('references'):
        extra += '\n\n' + ' · '.join('[{}]({})'.format(r['title'], r['url']) for r in n['references'])
    return ('**How to read the evidence**\n\n' + n['why'] +
            '\n\n**Find it from kubernetes.io**\n\nOpen [Kubernetes documentation](https://kubernetes.io/docs/) '
            'and search for **' + n['query'] + '**. Choose [' + n['title'] + '](' +
            n['url'] + '), then use Ctrl+F for `' + n['find'] + '`.' + extra +
            '\n\nUse the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.'
            '\n\n**Worked solution**\n\n')


EXAMPLES = {
    q: entry
    for entry in json.loads((Path(__file__).parent / 'answers/examples.json').read_text())
    for q in entry['ids']
}


def inspection(q):
    """Optional read-only field example shared by hosted questions and terminal help."""
    example = EXAMPLES.get(q)
    if not example:
        return ''
    return ('\n\n**' + example['title'] + '**\n\n'
            'Illustrative excerpt only. Read these fields in your own output. Do not apply this example.\n\n'
            '```yaml\n' + example['yaml'] + '\n```')
