## J8 · No kube-proxy DaemonSet

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The cluster has no kube-proxy Pods. Services work on w1. A client on w2 cannot reach a ClusterIP even though the target is healthy. Check whether Cilium intentionally handles forwarding.

**Question**

With Cilium proxy replacement, which DaemonSet should you inspect instead?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J8.answer`

Select **Check** after solving. For details run `verifyexam J8`. Read the prompt again with `cat ~/J8.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Cilium can run alongside kube-proxy or replace it. Installing a second forwarding implementation changes the problem. Test the same Service from the same node after the repair.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the component implementing virtual IPs. A replacement agent can be healthy without kube-proxy, but it needs a direct API endpoint during bootstrap. Check its effective mode and a real Service request.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Virtual IPs and Service Proxies](https://kubernetes.io/docs/reference/networking/virtual-ips/), then use Ctrl+F for `Proxy modes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J8.answer`

```plain
cilium
```{{copy}}

**Find the agent on the source node**

```bash
alias k=kubectl
k -n kube-system get pods -l k8s-app=cilium -o wide
k -n kube-system get cm cilium-config -o yaml | grep kube-proxy
k -n kube-system get pods --field-selector spec.nodeName=w2
```{{copy}}

Use the agent Pod on w2 in place of cilium-abcde. If none appears, check the DaemonSet and agent namespace first.

```bash
alias k=kubectl
k -n kube-system exec cilium-abcde -c cilium-agent -- cilium-dbg status
k -n kube-system exec cilium-abcde -c cilium-agent -- cilium-dbg service list
k -n shop get svc web -o wide
k -n shop get endpointslice -l kubernetes.io/service-name=web -o yaml
```{{copy}}

**Interpret the evidence**

Result · Next move  

Replacement is true · Compare the Service IP, published port and resolved backends in the agent with the live API. Repeat on w1.  

Only w2 has stale entries · Inspect its agent logs and direct API connectivity. Repair the observed configuration or reachability failure, then wait for resynchronization.  

Replacement is false · Check for another provider or a missing intended kube-proxy installation. Recover the declared design from the cluster configuration.  

Agent absent on w2 · Check desired versus ready counts, placement, init status and startup events on w2.  

Cilium can run alongside kube-proxy or replace it. Installing a second forwarding implementation changes the problem. Test the same Service from the same node after the repair.

**Identify the proxy mode if kube-proxy is installed**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: kubeproxy.config.k8s.io/v1alpha1
kind: KubeProxyConfiguration
mode: iptables
clusterCIDR: 10.244.0.0/16
```

</details>

Terminal help: `startexam help J8`
