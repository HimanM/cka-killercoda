## X24a · Place replicas without violating admission

A   Place shop/search on disk=ssd nodes only. Prefer different hosts for its replicas. Keep all replicas schedulable when only one SSD node remains.

Use nodeSelector and preferred hostname anti-affinity for app=search. Real SSD labels are optional.

Select **Check** after solving. For details run `verifyexam X24a`. Read the prompt again with `cat ~/X24a.txt`. Verify runtime behavior separately.
