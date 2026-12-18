## W16 · Calculate two different replica budgets

A request says “reserve 10% of what remains after other workloads.” The node already runs replicas of the Deployment being resized. Decide which requests to subtract and how much the application container can receive.

Use 3900m and 7600Mi allocatable. Existing requests of 2400m and 4000Mi already include 900m and 1200Mi of this app.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

3900m and 7600Mi total. Other apps request 1500m and 2800Mi. Three replicas each need a 20m and 40Mi sidecar. Give main-container budgets with units

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W16.answer`

Select **Check** after solving. For details run `verifyexam W16`. Read the prompt again with `cat ~/W16.txt`. Verify runtime behavior separately.
