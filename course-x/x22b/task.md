## X22b · Create an HPA or edit one in place

B   A different cluster already has an HPA called storefront targeting web. Keep its memory metric and behavior rules. Change the CPU utilization target to 55 and the upper bound to 10.

The existing autoscaler has a memory target of 70% and two stabilization windows. Preserve them.

Select **Check** after solving. For details run `verifyexam X22b`. Read the prompt again with `cat ~/X22b.txt`. Verify runtime behavior separately.
