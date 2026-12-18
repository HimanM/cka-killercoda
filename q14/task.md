## q14 · Service traffic

Create Egress-only policy probe-out for role=probe. Use one rule allowing app=echo in the same namespace on TCP 80. Keep isolate. DNS is a separate rule in q15.

Keep both clients and isolate. The DNS exercise assumes the standard kube-dns labels and a policy-capable cluster.

Select **Check** after solving. For details run `verifyexam q14`. Read the prompt again with `cat ~/q14.txt`. Verify runtime behavior separately.
