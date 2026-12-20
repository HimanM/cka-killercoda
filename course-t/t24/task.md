## T24 · Sign off a recovery in dependency order

Native two-node lab. In cka-proof, confirm the original state and test the Service from probe. Save the state value followed by the HTTP body on separate lines in ~/proof.txt. This checks live API and application evidence.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T24`. Read the prompt again with `cat ~/T24.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Test the original client path after checking both nodes.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Validate dependencies from storage through API readiness, controller activity and a fresh Pod. Each layer can appear healthy while the next one is still unable to serve requests.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `cluster failure modes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl get nodes
kubectl get --raw=/readyz
kubectl -n cka-proof get deploy,svc,endpointslice
kubectl -n cka-proof get cm original -o jsonpath='{.data.state}{"\n"}' > ~/proof.txt
kubectl -n cka-proof exec probe -- wget -T 3 -qO- http://web/ >> ~/proof.txt
cat ~/proof.txt
```{{copy}}

Expect before and ready. This sample checks an API object and HTTP. Persistent volume contents need their own application-level check.

**Match the API client endpoint and etcd trust files**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
command:
  - kube-apiserver
  - --etcd-servers=https://127.0.0.1:2379
  - --etcd-cafile=/etc/kubernetes/pki/etcd/ca.crt
  - --etcd-certfile=/etc/kubernetes/pki/apiserver-etcd-client.crt
  - --etcd-keyfile=/etc/kubernetes/pki/apiserver-etcd-client.key
```

</details>

Terminal help: `startexam help T24`
