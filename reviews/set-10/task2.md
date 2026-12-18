## D11 · Debug a Pod that cannot fit

A three-replica application has one Pending Pod. The scheduler reports one untolerated taint, one affinity mismatch and one node with insufficient memory. The cluster has 6Gi of unused memory overall.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Can the scheduler pool memory from different nodes? Give yes/no then the Pod resources field used for fit

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D11.answer`

Select **Check** after solving. For details run `verifyexam D11`. Read the prompt again with `cat ~/D11.txt`. Verify runtime behavior separately.
