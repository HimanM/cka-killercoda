## P22 · A patch succeeds without matching anything

In kustomize/overlays/miss the production overlay should set a 256Mi memory limit on nginx. Its CPU request must stay at 200m. The build and server dry run both succeed. Find the missing limit without editing the base.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Name of the container to match, CPU request and final memory limit

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P22.answer`

Select **Check** after solving. For details run `verifyexam P22`. Read the prompt again with `cat ~/P22.txt`. Verify runtime behavior separately.
