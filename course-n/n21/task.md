## N21 · Cilium before the first Service works

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Build a new lab explicitly designed to replace kube-proxy. The API advertises 10.0.0.11:6443 and a verified Cilium chart is available. Preserve a different, healthy proxy-based cluster unchanged.

**Question**

Cilium Helm settings for the direct API host and port, key=value form, host first

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N21.answer`

Select **Check** after solving. For details run `verifyexam N21`. Read the prompt again with `cat ~/N21.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check a specific agent on each affected node. Test DNS and a Service from a new Pod. Going proxy-free on an existing cluster is a migration that requires its own rollback procedure.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the component implementing virtual IPs. A replacement agent can be healthy without kube-proxy, but it needs a direct API endpoint during bootstrap. Check its effective mode and a real Service request.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Virtual IPs and Service Proxies](https://kubernetes.io/docs/reference/networking/virtual-ips/), then use Ctrl+F for `Proxy modes`.

[helm install](https://helm.sh/docs/helm/helm_install/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N21.answer`

```plain
k8sServiceHost=10.0.0.11 k8sServicePort=6443
```{{copy}}

**01   Establish the bootstrap dependency**

```bash
sudo kubeadm init --skip-phases=addon/kube-proxy
```{{copy}}

Only use this initialization on a new designated host, adding the lab’s approved initialization options. Configure kubectl using the admin instructions. Verify every node can reach the actual API endpoint directly. A virtual IP may not work until the first Service rules exist.

**02   Start from the cluster-pool values in N13**

Chart download for separate practice only. On an exam host use the chart location supplied with the task. Read the installed chart values with helm show values.

```bash
helm repo add cilium https://helm.cilium.io/
helm repo update cilium
helm show values cilium/cilium --version 1.20.6 | less
vi cilium-values.yaml
```{{copy}}

Edit the N13 file. Replace its kubeProxyReplacement value once and add the endpoint fields. Keep the existing IPAM block and verified non-overlapping address pool.

**top-level changes to the existing values**

```yaml
kubeProxyReplacement: true
k8sServiceHost: "10.0.0.11"
k8sServicePort: 6443
```{{copy}}

```bash
helm template cilium cilium/cilium --version 1.20.6 \
  -n kube-system -f cilium-values.yaml > /tmp/cilium.yaml
grep -nE 'kube-proxy-replacement|10.0.0.11|cluster-pool' /tmp/cilium.yaml
helm install cilium cilium/cilium --version 1.20.6 \
  -n kube-system -f cilium-values.yaml
```{{copy}}

**03   Verify both allocation and forwarding**

```bash
alias k=kubectl
k -n kube-system rollout status ds/cilium
k get ciliumnodes
k -n kube-system exec ds/cilium -- cilium-dbg status --verbose
```{{copy}}

Check a specific agent on each affected node. Test DNS and a Service from a new Pod. Going proxy-free on an existing cluster is a migration that requires its own rollback procedure.

</details>

Terminal help: `startexam help N21`
