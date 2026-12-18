## N6 · Allow DNS and one egress path

Isolate role=client Pods in tools for egress. Allow direct CoreDNS access and connections to app=api Pods in shop on TCP 8080. Assume a standard CoreDNS label and no other egress allows.

Create client-egress. The server and clients are supplied.

Select **Check** after solving. For details run `verifyexam N6`. Read the prompt again with `cat ~/N6.txt`. Verify runtime behavior separately.
