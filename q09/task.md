Work in **repair**. Read `cat ~/cka-questions.txt` in the terminal.

## Q9 · Web ingress

Create NetworkPolicy web-in for app=web. Permit ingress only from role=client Pods in this namespace on TCP 80. Use matchLabels. Leave egress untouched. Test good and bad clients.

Check with `verifyexam cka-mock q9`.

Use **Check** or `verifyexam cka-mock q9` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.
