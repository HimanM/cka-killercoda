## N10 · Migrate HTTPS without losing the host

Move the Ingress from N7 to the shop Gateway in N8. Keep the path and certificate. Redirect HTTP clients to HTTPS. Preserve the original Ingress until both requests pass.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

TLS termination mode and Gateway API redirect filter

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N10.answer`

Select **Check** after solving. For details run `verifyexam N10`. Read the prompt again with `cat ~/N10.txt`. Verify runtime behavior separately.
