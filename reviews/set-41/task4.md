## T17 · Fix the client before touching the API

On a control-plane host, your assigned file lab.conf points to 127.0.0.1:18449 and fails. A trusted admin connection on this same host reaches 127.0.0.1:18443. Correct the stale endpoint only in lab.conf. Preserve its context, CA and user.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which kubectl global flag isolates the repair to the assigned client file?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T17.answer`

Select **Check** after solving. For details run `verifyexam T17`. Read the prompt again with `cat ~/T17.txt`. Verify runtime behavior separately.
