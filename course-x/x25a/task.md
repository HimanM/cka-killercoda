## X25a · Delayed provisioning and an empty class

A   A claim named scratch in dev uses a StorageClass with WaitForFirstConsumer. It remains Pending with no Pods using it. Create a consumer without bypassing the scheduler.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which exact Pod spec field bypasses scheduling and must be avoided?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X25a.answer`

Select **Check** after solving. For details run `verifyexam X25a`. Read the prompt again with `cat ~/X25a.txt`. Verify runtime behavior separately.
