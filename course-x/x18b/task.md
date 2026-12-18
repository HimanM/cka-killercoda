## X18b · Fix an Ingress class and a path

B   Requests for /api succeed. Requests for /api/orders hit the default backend because the path uses Exact. Match child segments but leave /apix outside the rule.

Repair Ingress store in place for store.lab/api.

Select **Check** after solving. For details run `verifyexam X18b`. Read the prompt again with `cat ~/X18b.txt`. Verify runtime behavior separately.
