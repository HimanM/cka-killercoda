## B2 · Recover a removed Flannel agent

A maintenance action removed the node networking DaemonSet after a successful baseline. Existing traffic may still work. Recover the missing component from the supplied manifest without rebuilding the cluster.

Use only this nested cluster. In every terminal run `source ~/fault/env` and confirm `kubectl config current-context` returns `kind-exam` before working.

Select **Check** after solving. For details run `verifyexam B2`. Read the prompt again with `cat ~/B2.txt`. Verify runtime behavior separately.
