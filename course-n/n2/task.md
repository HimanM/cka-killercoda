## N2 · Fix a Service with no traffic

In shop, Pods carry app=api and listen on 8080. Service api selects app=apis and maps 80 to 8000. Preserve its ClusterIP and repair both faults.

Keep api and its IP. The server exposes /health. Test from client.

Select **Check** after solving. For details run `verifyexam N2`. Read the prompt again with `cat ~/N2.txt`. Verify runtime behavior separately.
