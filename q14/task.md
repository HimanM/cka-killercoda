Work in **pathlab**. Read `cat ~/cka-questions.txt` in the terminal.

## Q14 · Application egress

Create Egress-only policy probe-out for role=probe. Use one rule allowing app=echo in the same namespace on TCP 80. Keep isolate. DNS is a separate rule in q15.

Check with `verifyexam cka-mock q14`.

Use **Check** or `verifyexam cka-mock q14` to grade this attempt. Test actual behavior separately. A matching policy can pass even if the network does not enforce it.
