## G7 · Authorize a shared Gateway narrowly

A Route in apps needs to use the http listener on cka-gw/edge and the Service cka-gw/web. Only namespaces with gateway-access=allowed may attach. Confirm the served ReferenceGrant version before using this example.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Name the listener field enabling cross-namespace routes and the kind authorizing backend access

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/G7.answer`

Select **Check** after solving. For details run `verifyexam G7`. Read the prompt again with `cat ~/G7.txt`. Verify runtime behavior separately.
