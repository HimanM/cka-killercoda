## N28 · Give the endpoint an individual name

Continue N27. A client needs shelf.peers.catalog.svc.cluster.local to resolve to a Pod IP. The application should also be available via books.catalog. Keep the same backend and leave both Services unchanged.

Create Pod shelf with named port web on 80. The two Services exist.

Select **Check** after solving. For details run `verifyexam N28`. Read the prompt again with `cat ~/N28.txt`. Verify runtime behavior separately.
