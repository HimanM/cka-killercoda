## S6 · One claim for each stable replica

Create a two-replica StatefulSet named ledger in data. Give each replica a dedicated 2Gi volume in class fast and a stable network identity. Use nginx as a disposable stand-in.

Use ledger for both StatefulSet and headless Service. Claim template files must request RWO. No real provisioning required.

Select **Check** after solving. For details run `verifyexam S6`. Read the prompt again with `cat ~/S6.txt`. Verify runtime behavior separately.
