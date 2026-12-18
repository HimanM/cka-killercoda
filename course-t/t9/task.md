## T9 · Separate scheduler and controller faults

A Deployment requests three replicas. In case A no ReplicaSet exists. In case B three Pods exist but none has a node. Locate the failed stage and select a repair.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Component to inspect for absent ReplicaSets, then for unassigned Pods with no scheduler events

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T9.answer`

Select **Check** after solving. For details run `verifyexam T9`. Read the prompt again with `cat ~/T9.txt`. Verify runtime behavior separately.
