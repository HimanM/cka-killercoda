**Namespace:** `repair`

Repair Service `front` in namespace `repair` in place. Keep its original `clusterIP` and type `ClusterIP`, select only `app=web`, and forward TCP port `80` to numeric `targetPort` `80`. Test with a client Pod.

Keep the original Deployment `web` and client Pods in namespace `repair`. Verify the intended behavior in addition to the object.

Select **Check** when finished.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with `verifyexam cka-mock 2` and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Preserve ClusterIP

```bash
kubectl -n repair get svc front -o wide
kubectl -n repair patch svc front --type=json -p='[
  {"op":"replace","path":"/spec/selector/app","value":"web"},
  {"op":"replace","path":"/spec/ports/0/targetPort","value":80}
]'
kubectl -n repair get endpointslice -l kubernetes.io/service-name=front
```{{copy}}

The launcher supplies both clients. Wait for readiness and test both client Pods before applying the network policy.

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

Terminal help: startexam help q6
