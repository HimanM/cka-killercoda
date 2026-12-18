## N21 · Cilium before the first Service works

Build a new lab explicitly designed to replace kube-proxy. The API advertises 10.0.0.11:6443 and a verified Cilium chart is available. Preserve a different, healthy proxy-based cluster unchanged.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Cilium Helm settings for the direct API host and port, key=value form, host first

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N21.answer`

Select **Check** after solving. For details run `verifyexam N21`. Read the prompt again with `cat ~/N21.txt`. Verify runtime behavior separately.
