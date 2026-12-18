## W7 · Recover a shared-log sidecar

Create a Pod in shop with a writer and a reader. On each writer start append one tick to /var/log/app.log. Have reader stream the shared file. Preserve data across container restarts within the Pod.

Name the Pod logger. Mount one emptyDir at /var/log for writer and /logs for reader.

Select **Check** after solving. For details run `verifyexam W7`. Read the prompt again with `cat ~/W7.txt`. Verify runtime behavior separately.
