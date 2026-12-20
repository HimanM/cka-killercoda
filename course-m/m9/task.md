## m9 · Timed case 09

The shop/api Service selects app=apis and targets 8081. Actual Pods use app=api and listen on 8080. Preserve port 80 and the ClusterIP. Prove /health works from shop/client.

Use the existing api Service. Wait for api and client. Record the Service IP and UID. The backend has /health and the client includes wget.

Select **Check** after solving. For details run `verifyexam m9`. Read the prompt again with `cat ~/m9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

See M14 for the prerequisites. Cases 12 and 14 use evidence in the playground. Use the manual key to score each case.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

**Worked solution**

**09   Correct a selector and target port**

Record the original IP. Confirm a single port before using index zero.

```bash
kubectl -n shop get svc api -o yaml
kubectl -n shop patch svc api --type=json -p='[
  {"op":"replace","path":"/spec/selector/app","value":"api"},
  {"op":"replace","path":"/spec/ports/0/targetPort","value":8080}
]'
kubectl -n shop get endpointslice -l kubernetes.io/service-name=api
k -n shop get svc api -o wide
k -n shop exec client -- wget -T 3 -O- http://api/health
```{{copy}}

</details>

Terminal help: `startexam help m9`
