## N14 · Read EndpointSlices and proxy behavior

Direct Pod requests work. Traffic through one NodePort fails only when sent to a node with no local backend. Determine whether this is expected and retain the client source address if required.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the externalTrafficPolicy value that excludes remote endpoints

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N14.answer`

Select **Check** after solving. For details run `verifyexam N14`. Read the prompt again with `cat ~/N14.txt`. Verify runtime behavior separately.
