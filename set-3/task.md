Work in **pathlab**. Read `cat ~/cka-questions.txt` in the terminal.

## Q11 · Service selector

Preserve the Service entry and its IP. Change its selector to app=echo only. Inspect the EndpointSlice. The numeric backend port is a separate task.

Check with `verifyexam cka-mock q11`.

## Q12 · Target port

Keep entry on TCP 80 and set its numeric targetPort to 80. Verify the endpoint port and inspect backend readiness.

Check with `verifyexam cka-mock q12`.

## Q13 · Echo ingress

Create echo-in, ingress only. Select app=echo, allow only role=probe from the same namespace on TCP port 80. Use matchLabels. Preserve isolate.

Check with `verifyexam cka-mock q13`.

## Q14 · Application egress

Create Egress-only policy probe-out for role=probe. Use one rule allowing app=echo in the same namespace on TCP 80. Keep isolate. DNS is a separate rule in q15.

Check with `verifyexam cka-mock q14`.

## Q15 · DNS egress

In probe-out allow role=probe to reach only Pods labeled k8s-app=kube-dns in kube-system on UDP and TCP 53. Use matchLabels and one combined peer. Keep the app=echo TCP 80 rule. Verify probe and outsider.

Check with `verifyexam cka-mock q15`.

Use **Check** or `verifyexam cka-mock 3` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.
