## W9 · Protect availability during a drain

Three healthy shop/web replicas share label app=web. Ensure at least two remain available during voluntary eviction. A maintenance drain then blocks. Diagnose why before forcing anything.

Create PDB web. Inspect the budget without draining this shared worker.

Select **Check** after solving. For details run `verifyexam W9`. Read the prompt again with `cat ~/W9.txt`. Verify runtime behavior separately.
