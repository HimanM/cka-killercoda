## J29 · DNS works on one node only

Two tools Pods with the same labels select the same policies. Only probe-b on w2 cannot resolve web.shop. The application IP works from both. CoreDNS has Ready replicas. Find the first different hop.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

The file listing resolvers in a Pod and the conventional DNS Service in kube-system

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J29.answer`

Select **Check** after solving. For details run `verifyexam J29`. Read the prompt again with `cat ~/J29.txt`. Verify runtime behavior separately.
