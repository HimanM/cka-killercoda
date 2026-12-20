## J7 · One node lost Service forwarding

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

From w2, every ready backend works by Pod IP but the numeric ClusterIP times out. The same Service works from w1. Both clients have the same labels. Find the proxy responsible for the failing path.

**Question**

In a conventional kubeadm cluster which node agent installs Service forwarding rules?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J7.answer`

Select **Check** after solving. For details run `verifyexam J7`. Read the prompt again with `cat ~/J7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

From the same client compare a Pod IP with the Service IP. If only the virtual address fails, check the node’s proxy or replacement agent. Port forwarding bypasses that normal data path.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `kube-proxy`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J7.answer`

```plain
kube-proxy
```{{copy}}

**01   Rule out intentional node locality**

```bash
alias k=kubectl
k -n shop get svc web -o yaml
k -n shop get endpointslice -l kubernetes.io/service-name=web -o yaml
k -n kube-system get ds kube-proxy -o wide
k -n kube-system get pods -l k8s-app=kube-proxy -o wide \
  --field-selector spec.nodeName=w2
```{{copy}}

With internalTrafficPolicy Local, no eligible local endpoint can explain this symptom. If the design uses a proxy replacement, go to J8. Otherwise inspect the actual proxy on w2. A random DaemonSet Pod may be on w1.

**02   Compare desired mode with startup logs**

```bash
alias k=kubectl
k -n kube-system get cm kube-proxy -o yaml
k -n kube-system logs kube-proxy-abcde --tail=100
k -n kube-system describe pod kube-proxy-abcde
```{{copy}}

Use the discovered Pod name. Inspect its config mount, API watch errors and backend initialization. On the node, check the configured health endpoint and run only the read-only inspection matching the active mode.

```bash
curl -fsS --max-time 3 http://127.0.0.1:10256/healthz
sudo iptables-save -t nat | grep -F 10.96.12.30
sudo nft list ruleset | grep -F 10.96.12.30
sudo ipvsadm -Ln | grep -F 10.96.12.30
```{{copy}}

**Worked outcome**

The w2 log says the proxy cannot reach the API after a node firewall change. Restore its approved API path, watch for successful synchronization and repeat the original ClusterIP request. A healthy process alone cannot prove this particular frontend exists.

Kubernetes 1.37 defaults to iptables on Linux when no mode is chosen. IPVS is deprecated. Discover the actual mode before comparing rules. Never flush shared rules to test a theory.

</details>

Terminal help: `startexam help J7`
