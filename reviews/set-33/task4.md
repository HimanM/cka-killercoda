## N13 · Render a CNI before installing it

A new kubeadm cluster keeps kube-proxy. Render Cilium chart 1.20.6 using cluster-pool IPAM with IPv4 pool 10.244.0.0/16 and per-node /24 blocks. Confirm the effective values before installing.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the kubeProxyReplacement value and the per-node numeric IPv4 prefix length

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N13.answer`

Select **Check** after solving. For details run `verifyexam N13`. Read the prompt again with `cat ~/N13.txt`. Verify runtime behavior separately.
