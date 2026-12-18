## D3 · Required node affinity and OR logic

Run shop/encoder on a node that has disk SSD or NVMe and at least eight accelerator units, or on any node in pool=overflow. A key named lab.example/units contains the integer count as a string.

Create encoder using two required node affinity terms in shop. Pending is acceptable.

Select **Check** after solving. For details run `verifyexam D3`. Read the prompt again with `cat ~/D3.txt`. Verify runtime behavior separately.
