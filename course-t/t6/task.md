## T6 · Switch storage and prove recovery

Continue T5. The static Pod mounts host /var/lib/etcd at /var/lib/etcd inside the container. Start from the restored database, then verify a ConfigMap that existed at snapshot time.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which volume field points to the restored directory on the host? Use dot notation starting with hostPath

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T6.answer`

Select **Check** after solving. For details run `verifyexam T6`. Read the prompt again with `cat ~/T6.txt`. Verify runtime behavior separately.
