## D7 · Soft anti-affinity and rollout stalls

A frontend has two replicas and a single eligible worker. Spread replicas when possible, but keep both running when the second worker is unavailable. Preserve the original image and Deployment selector.

Edit Deployment front. Replace its hard rule with a preferred one on app=front using hostname.

Select **Check** after solving. For details run `verifyexam D7`. Read the prompt again with `cat ~/D7.txt`. Verify runtime behavior separately.
