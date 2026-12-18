## J8 · No kube-proxy DaemonSet

The cluster has no kube-proxy Pods. Services work on w1. A client on w2 cannot reach a ClusterIP even though the target is healthy. Check whether Cilium intentionally handles forwarding.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

With Cilium proxy replacement, which DaemonSet should you inspect instead?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J8.answer`

Select **Check** after solving. For details run `verifyexam J8`. Read the prompt again with `cat ~/J8.txt`. Verify runtime behavior separately.
