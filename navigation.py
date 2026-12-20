"""Shared teaching notes for standalone, numbered and terminal answers."""
import json
from pathlib import Path

NOTES = json.loads((Path(__file__).parent / 'answers/navigation.json').read_text())

def guidance(q):
    n = NOTES[q]
    extra = ''
    if n['title']=='Gateway API':
        extra=' For exact route fields, use the Gateway API reference and kubectl explain on the installed version.'
    elif 'Helm' in n['why'] or 'helm ' in n['why']:
        extra=' The Kubernetes page covers the objects. Use helm help and the chart values for Helm syntax.'
    elif q.startswith('T') and 'etcd' in n['title']:
        extra=' Confirm version-specific flags with etcdctl or etcdutl help on the lab host.'
    return ('**How to read the evidence**\n\n'+n['why']+
            '\n\n**Find it from kubernetes.io**\n\nOpen kubernetes.io and use **Search this site**. Enter **'+n['query']+
            '**. Choose ['+n['title']+']('+n['url']+'), then use Ctrl+F for \u0060'+n['find']+'\u0060.'+extra+
            '\n\n**Worked solution**\n\n')
