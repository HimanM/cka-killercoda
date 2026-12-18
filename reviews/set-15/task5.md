## J26 · Read a Corefile without replacing it

A change to upstream DNS broke only names outside the cluster. Preserve internal records and diagnose the forwarding path. This excerpt is an example, never a drop-in replacement for your cluster.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Corefile plugin for internal discovery followed by the upstream forwarding plugin

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J26.answer`

Select **Check** after solving. For details run `verifyexam J26`. Read the prompt again with `cat ~/J26.txt`. Verify runtime behavior separately.
