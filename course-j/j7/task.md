## J7 · One node lost Service forwarding

From w2, every ready backend works by Pod IP but the numeric ClusterIP times out. The same Service works from w1. Both clients have the same labels. Find the proxy responsible for the failing path.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

In a conventional kubeadm cluster which node agent installs Service forwarding rules?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J7.answer`

Select **Check** after solving. For details run `verifyexam J7`. Read the prompt again with `cat ~/J7.txt`. Verify runtime behavior separately.
