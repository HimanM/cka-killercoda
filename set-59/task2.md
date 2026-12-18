## X19a · A resolver works only for some clients

A   An agent DaemonSet uses hostNetwork. Ordinary Pods resolve api.shop but this agent uses node DNS. Preserve host networking and enable cluster lookup.

Update the agent DaemonSet template. Its selector intentionally has no matching nodes.

Select **Check** after solving. For details run `verifyexam X19a`. Read the prompt again with `cat ~/X19a.txt`. Verify runtime behavior separately.
