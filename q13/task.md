Work in **pathlab**. Read `cat ~/cka-questions.txt` in the terminal.

## Q13 · Echo ingress

Create echo-in, ingress only. Select app=echo, allow only role=probe from the same namespace on TCP port 80. Use matchLabels. Preserve isolate.

Check with `verifyexam cka-mock q13`.

Use **Check** or `verifyexam cka-mock q13` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.
