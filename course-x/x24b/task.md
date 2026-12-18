## X24b · Place replicas without violating admission

B   In dev a ReplicaSet reports a restricted Pod Security violation. The application runs as UID 1000 and needs no extra capabilities. What changes belong in the template?

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the seccomp profile, dropped capability set and allowPrivilegeEscalation value

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X24b.answer`

Select **Check** after solving. For details run `verifyexam X24b`. Read the prompt again with `cat ~/X24b.txt`. Verify runtime behavior separately.
