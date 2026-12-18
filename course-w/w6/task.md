## W6 · Combine placement and admission rules

Run a Pod only on nodes labelled disk=ssd and tolerate dedicated=batch:NoSchedule. The namespace requires explicit CPU and memory requests and limits.

Create batch using required affinity for disk=ssd, worker requests 100m and 64Mi, limits 500m and 256Mi. Pending is acceptable.

Select **Check** after solving. For details run `verifyexam W6`. Read the prompt again with `cat ~/W6.txt`. Verify runtime behavior separately.
