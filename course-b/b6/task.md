## B6 · Recover an absent scheduler

Existing Pods still serve requests. A new Pod has no assigned node and receives no scheduling decision. Restore the scheduler without assigning the Pod by hand.

Use only this nested cluster. In every terminal run `source ~/fault/env` and confirm `kubectl config current-context` returns `kind-exam` before working.

Select **Check** after solving. For details run `verifyexam B6`. Read the prompt again with `cat ~/B6.txt`. Verify runtime behavior separately.
