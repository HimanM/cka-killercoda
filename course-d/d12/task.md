## D12 · LimitRange, quota and failed admission

A namespace must default new containers to a 100m CPU request and 256Mi memory limit. Cap total CPU requests at two cores and total Pods at 12. Explain why a Deployment can be created while its Pods are rejected.

Create container-defaults and team-cap in dev.

Select **Check** after solving. For details run `verifyexam D12`. Read the prompt again with `cat ~/D12.txt`. Verify runtime behavior separately.
