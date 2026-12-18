## B1 · Install the first Pod network

The new exam cluster has no primary CNI. Restore ordinary Pod networking using the supplied Flannel manifest. Leave the outer host network unchanged. Verify a new Pod IP and a working DNS lookup.

Use only this nested cluster. In every terminal run `source ~/fault/env` and confirm `kubectl config current-context` returns `kind-exam` before working.

Select **Check** after solving. For details run `verifyexam B1`. Read the prompt again with `cat ~/B1.txt`. Verify runtime behavior separately.
