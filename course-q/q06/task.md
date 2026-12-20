## q6 · Application repair

Repair Service front in place. Keep its original cluster IP and type. Select only app=web and forward TCP 80 to numeric target 80. Test with a client.

Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.

Select **Check** after solving. For details run `verifyexam q6`. Read the prompt again with `cat ~/q6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 2. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Answer B1   Preserve ClusterIP

```bash
kubectl -n repair get svc front -o wide
kubectl -n repair patch svc front --type=json -p='[
  {"op":"replace","path":"/spec/selector/app","value":"web"},
  {"op":"replace","path":"/spec/ports/0/targetPort","value":80}
]'
kubectl -n repair get endpointslice -l kubernetes.io/service-name=front
```{{copy}}

The launcher supplies both clients. Wait for readiness and test both clients with K8 before applying the policy.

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

Terminal help: `startexam help q6`
