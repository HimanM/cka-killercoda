## A13 · Back up the host and its trust chain

A single kubeadm lab has a current etcd snapshot. Its host disk is failing. Preserve the local files needed to use the snapshot on a replacement host. The node uses containerd and stacked etcd.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Default kubeadm directory containing local signing keys and certificates

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A13.answer`

Select **Check** after solving. For details run `verifyexam A13`. Read the prompt again with `cat ~/A13.txt`. Verify runtime behavior separately.
