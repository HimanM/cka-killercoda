## D6 · Hard Pod anti-affinity

Create two replicas of a payments app in shop. Never place two payments Pods on the same host, even when that leaves a replica Pending. Assume one hostname label per physical worker.

Use Deployment payments and app=payments with hostname topology.

Select **Check** after solving. For details run `verifyexam D6`. Read the prompt again with `cat ~/D6.txt`. Verify runtime behavior separately.
