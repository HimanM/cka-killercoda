Work in **pathlab**. Read `cat ~/cka-questions.txt` in the terminal.

## Q15 · DNS egress

In probe-out allow role=probe to reach only Pods labeled k8s-app=kube-dns in kube-system on UDP and TCP 53. Use matchLabels and one combined peer. Keep the app=echo TCP 80 rule. Verify probe and outsider.

Check with `verifyexam cka-mock q15`.

Use **Check** or `verifyexam cka-mock q15` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.
