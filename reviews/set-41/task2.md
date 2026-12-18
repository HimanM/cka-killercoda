## T15 · A broken kubelet client rotation

Worker w2 has a valid clock, reachable API and correct CA. Its kubelet client certificate has expired and the link to the current PEM is stale. Restore this existing identity using the trusted kubeadm control plane.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Current kubelet client symlink basename and the resource abbreviation for pending certificate requests

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T15.answer`

Select **Check** after solving. For details run `verifyexam T15`. Read the prompt again with `cat ~/T15.txt`. Verify runtime behavior separately.
