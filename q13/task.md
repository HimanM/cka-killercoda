## q13 · Service traffic

Create echo-in, ingress only. Select app=echo, allow only role=probe from the same namespace on TCP port 80. Use matchLabels. Preserve isolate.

Keep both clients and isolate. The DNS exercise assumes the standard kube-dns labels and a policy-capable cluster.

Select **Check** after solving. For details run `verifyexam q13`. Read the prompt again with `cat ~/q13.txt`. Verify runtime behavior separately.
