## J2 · A Pod has no IP address

After worker w2 was rebuilt, new Pods stay in ContainerCreating. Older Pods on w1 still serve requests. Events mention FailedCreatePodSandBox. Decide whether editing the Service can help.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which interface handles sandbox network setup, and which runtime handles it on a containerd worker?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J2.answer`

Select **Check** after solving. For details run `verifyexam J2`. Read the prompt again with `cat ~/J2.txt`. Verify runtime behavior separately.
