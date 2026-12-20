## q11 · Service traffic

Preserve the Service entry and its IP. Change its selector to app=echo only. Inspect the EndpointSlice. The numeric backend port is a separate task.

Keep both clients and isolate. The DNS exercise assumes the standard kube-dns labels and a policy-capable cluster.

Select **Check** after solving. For details run `verifyexam q11`. Read the prompt again with `cat ~/q11.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 3. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

**Worked solution**

01   Compare the labels with the selector

```bash
alias k=kubectl
k -n pathlab get pods --show-labels
k -n pathlab get svc entry -o yaml
k -n pathlab patch svc entry \
  --type=merge -p '{"spec":{"selector":{"app":"echo"}}}'
k -n pathlab get endpointslices -l kubernetes.io/service-name=entry -o yaml
```{{copy}}

The Service generator selected app=entry. The Deployment uses app=echo. After reconciliation the address can appear with port 8081. The HTTP process listens on 80.

</details>

Terminal help: `startexam help q11`
