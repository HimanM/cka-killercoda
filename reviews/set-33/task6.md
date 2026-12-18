## N15 · Send canary traffic by header and weight

For store.lab, route requests carrying X-Track equal to preview to canary. Send all other requests to stable and canary in a 9 to 1 ratio. Both Services expose port 80 in shop.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give stable and canary weights for non-preview requests, reduced to the smallest integers

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N15.answer`

Select **Check** after solving. For details run `verifyexam N15`. Read the prompt again with `cat ~/N15.txt`. Verify runtime behavior separately.
