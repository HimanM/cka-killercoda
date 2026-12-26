Service `web` in namespace `drill` exposes NodePort `30080` with `externalTrafficPolicy` set to `Local`, causing external NodePort requests on `exam-control-plane` to fail when the backend runs on `exam-worker`. Update Service `web` so NodePort `30080` serves through either node while keeping a backend on `exam-worker`.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Test the `exam-control-plane` NodePort URL in `~/node-address` from the host.

Select **Check** when finished.

<details><summary>Tip</summary>

Compare externalTrafficPolicy with the locations of the endpoints.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the local endpoints on each addressed node with externalTrafficPolicy. Local can drop requests on a node without a backend. Verify the intended source-address behavior before changing policy.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Virtual IPs and Service Proxies](https://kubernetes.io/docs/reference/networking/virtual-ips/), then use Ctrl+F for `Traffic policies`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl -n drill edit svc web
cat ~/node-address
```{{copy}}

Set externalTrafficPolicy to Cluster. Preserve port 30080.

**Identify the proxy mode if kube-proxy is installed**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: kubeproxy.config.k8s.io/v1alpha1
kind: KubeProxyConfiguration
mode: iptables
clusterCIDR: 10.244.0.0/16
```

</details>

Terminal help: startexam help L28b
