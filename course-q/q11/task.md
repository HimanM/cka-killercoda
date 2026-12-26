**Namespace:** `pathlab`

In namespace `pathlab`, preserve Service `entry` and its `clusterIP`. Change its selector to `app=echo` only and inspect the EndpointSlice; the numeric backend port is updated in a separate task.

Keep both client Pods and NetworkPolicy `isolate` in namespace `pathlab`. DNS checks assume standard `kube-dns` labels and a policy-capable cluster.

Select **Check** when finished.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with `verifyexam cka-mock 3` and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Compare the labels with the selector

```bash
alias k=kubectl
k -n pathlab get pods --show-labels
k -n pathlab get svc entry -o yaml
k -n pathlab patch svc entry \
  --type=merge -p '{"spec":{"selector":{"app":"echo"}}}'
k -n pathlab get endpointslices -l kubernetes.io/service-name=entry -o yaml
```{{copy}}

The Service generator selected app=entry. The Deployment uses app=echo. After reconciliation the address can appear with port 8081. The HTTP process listens on 80.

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

Terminal help: startexam help q11
