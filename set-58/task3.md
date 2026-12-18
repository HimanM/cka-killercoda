## J13 · Prove whether policy is enforced

In a disposable lab, distinguish broken HTTP from missing ingress enforcement. Use two ordinary Pods as clients. Keep DNS and the Service proxy out of the test.

Server and both clients are ready to inspect. Add only-good for app=server allowing only role=good in this namespace over TCP 80.

Select **Check** after solving. For details run `verifyexam J13`. Read the prompt again with `cat ~/J13.txt`. Verify runtime behavior separately.
