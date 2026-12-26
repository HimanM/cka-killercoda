Service `api` in namespace `shop` selects `app=apis` and targets port `8081`, while actual Pods use `app=api` and listen on port `8080`. Preserve port `80` and the `clusterIP`, and prove `/health` works from Pod `client` in namespace `shop`.

Use the existing Service `api` in namespace `shop` after recording its `clusterIP` and UID. Wait for Pods `api` and `client`.

Select **Check** when finished.

<details><summary>Tip</summary>

Record the Service clusterIP before patching. Match the selector against Pod labels and targetPort against the container listening port.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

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

**Compare the EndpointSlice backend port and readiness**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
ports:
  - port: 8080
    protocol: TCP
endpoints:
  - addresses: ["10.244.2.8"]
    conditions:
      ready: true
```

</details>

Terminal help: startexam help m9
