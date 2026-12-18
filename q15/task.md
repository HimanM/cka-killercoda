## q15 · Service traffic

In probe-out allow role=probe to reach only Pods labeled k8s-app=kube-dns in kube-system on UDP and TCP 53. Use matchLabels and one combined peer. Keep the app=echo TCP 80 rule. Verify probe and outsider.

Keep both clients and isolate. The DNS exercise assumes the standard kube-dns labels and a policy-capable cluster.

Select **Check** after solving. For details run `verifyexam q15`. Read the prompt again with `cat ~/q15.txt`. Verify runtime behavior separately.
