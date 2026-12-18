## X7b · Prepare the right runtime socket

B   A new host also has containerd. kubeadm reports multiple CRI endpoints. The task explicitly requires containerd. Select it without uninstalling the other runtime.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the kubeadm endpoint selection flag and the absolute containerd socket URI

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X7b.answer`

Select **Check** after solving. For details run `verifyexam X7b`. Read the prompt again with `cat ~/X7b.txt`. Verify runtime behavior separately.
