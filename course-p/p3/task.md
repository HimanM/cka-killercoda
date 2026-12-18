## P3 · Repair a failed Helm revision

An upgrade of scout in tools selected a nonexistent image tag. Restore the known good revision 3 and preserve the release. A similarly named release exists in dev.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the shortest Helm rollback command with release, revision and namespace flag in that order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P3.answer`

Select **Check** after solving. For details run `verifyexam P3`. Read the prompt again with `cat ~/P3.txt`. Verify runtime behavior separately.
