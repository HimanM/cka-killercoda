## W21 · Find the CPU added at admission

A 950m Pod cannot use an idle one-core worker. In another namespace a request for 600m is rejected before a Pod exists. Determine which component changed each resource calculation.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

The admitted Pod has overhead and the rejected one inherited a limit. Name the two configuration kinds in order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W21.answer`

Select **Check** after solving. For details run `verifyexam W21`. Read the prompt again with `cat ~/W21.txt`. Verify runtime behavior separately.
