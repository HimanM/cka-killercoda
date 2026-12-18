## q11 · Service traffic

Preserve the Service entry and its IP. Change its selector to app=echo only. Inspect the EndpointSlice. The numeric backend port is a separate task.

Keep both clients and isolate. The DNS exercise assumes the standard kube-dns labels and a policy-capable cluster.

Select **Check** after solving. For details run `verifyexam q11`. Read the prompt again with `cat ~/q11.txt`. Verify runtime behavior separately.
