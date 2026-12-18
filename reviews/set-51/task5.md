## m1 · Timed case 01

The API is unavailable. Its last container log names a refused localhost port. The etcd manifest lists the client on 2379. Correct only the cause and leave evidence that the API is ready.

Evidence exercise only. Write your plan on this playground. Do not run host or storage changes here.
Offline evidence or prepared cp1. Never introduce a fault on a working cluster. The API Pod stopped with a connection refusal on 127.0.0.1:2399. Its manifest contains --etcd-servers=https://127.0.0.1:2399. The local member listens on https://127.0.0.1:2379 and a TLS-authenticated endpoint health check succeeds. Write the minimal edit, backup location and readiness check.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the complete corrected datastore flag and the readiness endpoint

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/m1.answer`

Select **Check** after solving. For details run `verifyexam m1`. Read the prompt again with `cat ~/m1.txt`. Verify runtime behavior separately.
