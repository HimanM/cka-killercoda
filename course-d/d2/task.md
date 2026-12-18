## D2 · Node selectors and node labels

Place a new Pod named scanner in shop on a node with disk=ssd and tier=compute. The task explicitly authorizes labelling w2. Do not pin the Pod to a node name.

Create scanner with both required labels in its selector. Treat w2 as a hypothetical worker. Leave host labels alone. Pending is acceptable.

Select **Check** after solving. For details run `verifyexam D2`. Read the prompt again with `cat ~/D2.txt`. Verify runtime behavior separately.
