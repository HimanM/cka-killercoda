## W13 · Repair an existing HPA without replacing it

The existing shop/web HPA shows unknown CPU. Its target is 60%. nginx requests no CPU. A sidecar already requests 50m. Assign nginx 200m and explain why the first reading of 175m per Pod can request a third replica.

Edit nginx only and keep observer unchanged.

Select **Check** after solving. For details run `verifyexam W13`. Read the prompt again with `cat ~/W13.txt`. Verify runtime behavior separately.
