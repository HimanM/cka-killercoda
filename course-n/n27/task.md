## N27 · Build a DNS lab with two Service types

In a fresh catalog namespace, give one backend two names. Use books for a stable virtual IP and peers for direct endpoint discovery. Both should select app=books. Create the Services first so you can compare DNS before and after the Pod starts.

Expose both Services with named port http 80 targeting web. The server comes in N28.

Select **Check** after solving. For details run `verifyexam N27`. Read the prompt again with `cat ~/N27.txt`. Verify runtime behavior separately.
