## J7 · One node lost Service forwarding

From w2, every ready backend works by Pod IP but the numeric ClusterIP times out. The same Service works from w1. Both clients have the same labels. Find the proxy responsible for the failing path.

Restore kube-proxy placement. Prove drill/probe can reach the new Service site on port 80. Leave the application intact. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam J7`. Read the prompt again with `cat ~/J7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the DaemonSet scheduling constraints on the affected node.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

From the same client compare a Pod IP with the Service IP. If only the virtual address fails, check the node’s proxy or replacement agent. Port forwarding bypasses that normal data path.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `kube-proxy`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl -n kube-system edit ds kube-proxy
kubectl -n kube-system rollout status ds/kube-proxy
kubectl -n drill exec probe -- wget -O- http://site/
```{{copy}}

Remove the injected drill.invalid/pool or kubernetes.io/hostname constraint. Keep the operating system selector.

**Identify the proxy mode if kube-proxy is installed**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: kubeproxy.config.k8s.io/v1alpha1
kind: KubeProxyConfiguration
mode: iptables
clusterCIDR: 10.244.0.0/16
```

</details>

Terminal help: `startexam help J7`
