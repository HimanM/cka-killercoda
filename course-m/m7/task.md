## m7 · Timed case 07

Isolate ingress to shop Pods labeled app=api. Allow only role=client Pods in tools on TCP 8080. Leave egress and all other Pods unchanged. No earlier policy selects these servers.

Name the policy allow-client. Check tools/good, tools/wrong and shop/local against the server Pod on TCP 8080 before isolating it. The server provides /health. Full credit needs policy enforcement.

Select **Check** after solving. For details run `verifyexam m7`. Read the prompt again with `cat ~/m7.txt`. Verify runtime behavior separately.
