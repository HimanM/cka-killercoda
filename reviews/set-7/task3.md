## A16 · Resume init from a known checkpoint

An interrupted kubeadm initialization left a healthy local etcd and static API Pod. Determine how far initialization reached. A second host has lost its CA keys and all etcd data. Explain why the two cases need different decisions.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Endpoint for API readiness, then the ConfigMap confirming cluster config upload

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A16.answer`

Select **Check** after solving. For details run `verifyexam A16`. Read the prompt again with `cat ~/A16.txt`. Verify runtime behavior separately.
