## J28 · A small response works, a large one stalls

A Flannel VXLAN cluster has a 1500-byte IPv4 underlay. A remote HTTP health check succeeds. A large response from the same server hangs. The same transfer works locally. Test the path before blaming DNS or changing the application.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Assuming 50 bytes VXLAN overhead, give the inner MTU then IPv4 ICMP payload size for a full-size probe

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J28.answer`

Select **Check** after solving. For details run `verifyexam J28`. Read the prompt again with `cat ~/J28.txt`. Verify runtime behavior separately.
