## D5 · Pod affinity for a nearby dependency

A cache Pod in shop has role=cache. A new client must run on the same physical host as a matching cache. Do not hard-code the host. There may be several cache Pods.

The cache is prepared. Name the client near-cache.

Select **Check** after solving. For details run `verifyexam D5`. Read the prompt again with `cat ~/D5.txt`. Verify runtime behavior separately.
