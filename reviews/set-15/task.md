## J11 · CoreDNS is stuck in a forwarding loop

After changing the resolver on w2, its CoreDNS instance enters CrashLoopBackOff. Previous logs contain plugin/loop. Other workloads still show the kube-dns Service as their nameserver.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

CoreDNS plugin detecting recursive forwarding and stanza that selects the upstream

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J11.answer`

Select **Check** after solving. For details run `verifyexam J11`. Read the prompt again with `cat ~/J11.txt`. Verify runtime behavior separately.
