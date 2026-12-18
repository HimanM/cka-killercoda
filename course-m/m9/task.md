## m9 · Timed case 09

The shop/api Service selects app=apis and targets 8081. Actual Pods use app=api and listen on 8080. Preserve port 80 and the ClusterIP. Prove /health works from shop/client.

Use the existing api Service. Wait for api and client. Record the Service IP and UID. The backend has /health and the client includes wget.

Select **Check** after solving. For details run `verifyexam m9`. Read the prompt again with `cat ~/m9.txt`. Verify runtime behavior separately.
