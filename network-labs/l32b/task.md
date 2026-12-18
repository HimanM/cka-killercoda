## L32b · Name resolution and proxy bootstrap

Network 20   /   A new kube-proxy-free cluster has no Service forwarding. Cilium tries the Kubernetes Service IP during startup.

Adapted lab. Offline bootstrap case. Inspect ~/bootstrap.txt. Correct ~/values.yaml for direct API access without reintroducing kube-proxy. Use unquoted keys. Do not replace the outer CNI.

Select **Check** after solving. For details run `verifyexam L32b`. Read the prompt again with `cat ~/L32b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the advertised endpoint before Service forwarding is available.

</details>

<details><summary>Solution and commands</summary>

```bash
cat ~/bootstrap.txt
vi ~/values.yaml
```{{copy}}

Keep kubeProxyReplacement true and set k8sServiceHost to 192.0.2.11 and k8sServicePort to 6443.

</details>

Terminal help: `startexam help L32b`
