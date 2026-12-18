## N23 · Give an external database a Service name

Expose an existing database through a stable cluster name. No Pod in the cluster owns it. For this example 192.0.2.40 represents a reachable external address. Replace it with the assigned server.

Create selectorless legacy-db on port 5432 with port name db and EndpointSlice legacy-db-1. Keep the sample address.

Select **Check** after solving. For details run `verifyexam N23`. Read the prompt again with `cat ~/N23.txt`. Verify runtime behavior separately.
