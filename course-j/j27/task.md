## J27 · Find the active Service implementation

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

All ready backends respond directly but one node misses the Service. Identify the active forwarding mechanism before reading a packet table. Use the affected node for the local checks.

**Question**

Which kube-system DaemonSet should be checked first in standard kubeadm, then which common eBPF replacement?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J27.answer`

Select **Check** after solving. For details run `verifyexam J27`. Read the prompt again with `cat ~/J27.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Reading rules is diagnostic. Flushing rules or forcing a different proxy mode can break unrelated connectivity and erase the evidence.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

From the same client compare a Pod IP with the Service IP. If only the virtual address fails, check the node’s proxy or replacement agent. Port forwarding bypasses that normal data path.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `kube-proxy`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J27.answer`

```plain
kube-proxy cilium
```{{copy}}

**01   Read desired configuration and running state**

```bash
alias k=kubectl
k -n kube-system get ds kube-proxy -o wide
k -n kube-system get cm kube-proxy -o yaml
k -n kube-system get pod -l k8s-app=kube-proxy -o wide
k -n kube-system logs kube-proxy-abcde --tail=60
```{{copy}}

Substitute the actual Pod name. Compare the startup log to the configured mode. A missing DaemonSet can be expected when another implementation provides Service translation. Verify that owner before restoring any component.

Mode · Where to look  

iptables · Read the NAT rules with iptables-save -t nat. Search for the virtual IP and follow the corresponding Service and endpoint chains.  

nftables · Read nft list ruleset. Native kube-proxy nftables became stable in v1.33 and requires a compatible Linux kernel, at least 5.13. Check the active backend and host firewall.  

IPVS · Inspect the virtual server and real servers with ipvsadm -Ln where installed. Also inspect supporting iptables rules. This mode has been deprecated since v1.35.  

eBPF replacement · Use the implementation’s status and Service maps on the affected agent. J8 shows the Cilium commands. Do not infer missing connectivity from absent iptables chains.  

**02   Compare the same backend inventory**

```bash
alias k=kubectl
k -n shop get svc web -o wide
k -n shop get endpointslices -l kubernetes.io/service-name=web -o yaml
sudo iptables-save -t nat | grep -F 10.96.12.30
```{{copy}}

Use the last command only for an iptables path with that actual IP. If the agent cannot watch the API, repair its connectivity or identity, confirm synchronization and repeat the same client request.

Reading rules is diagnostic. Flushing rules or forcing a different proxy mode can break unrelated connectivity and erase the evidence.

**Identify the proxy mode if kube-proxy is installed**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: kubeproxy.config.k8s.io/v1alpha1
kind: KubeProxyConfiguration
mode: iptables
clusterCIDR: 10.244.0.0/16
```

</details>

Terminal help: `startexam help J27`
