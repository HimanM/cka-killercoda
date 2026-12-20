## X10a · High availability under partial failure

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   Three control planes sit behind api.lab. Every third client request fails. Direct checks show cp2 failing readyz. Identify the failing dependency before taking another node down.

**Question**

Give the failing host and the verbose readiness path to query directly

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X10a.answer`

Select **Check** after solving. For details run `verifyexam X10a`. Read the prompt again with `cat ~/X10a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Load-balancer backend count and etcd voter count can differ. Check the actual topology, especially with external etcd.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the stable control-plane endpoint and the current voting members. Join one control plane at a time and confirm API readiness and member health before moving to the next.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm high availability**. Choose [Creating Highly Available Clusters with kubeadm](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/high-availability/), then use Ctrl+F for `control plane`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X10a.answer`

```plain
cp2 /readyz?verbose
```{{copy}}

**Answer A   Test endpoints individually**

```bash
alias k=kubectl
k --server=https://cp1.lab:6443 --request-timeout=4s get --raw='/readyz?verbose'
k --server=https://cp2.lab:6443 --request-timeout=4s get --raw='/readyz?verbose'
k --server=https://cp3.lab:6443 --request-timeout=4s get --raw='/readyz?verbose'
```{{copy}}

This assumes those names appear on the respective serving certificates and are routable from the admin host. Otherwise use the valid local endpoint on each host. If cp2 fails, withdraw it from rotation through the assigned load-balancer procedure. Keep the healthy pair available. Repair cp2 and recheck readiness before readmitting it.

**Distinguish the shared endpoint from a node address**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: kubeadm.k8s.io/v1beta4
kind: ClusterConfiguration
controlPlaneEndpoint: api.lab:6443
networking:
  serviceSubnet: 10.96.0.0/12
```

</details>

Terminal help: `startexam help X10a`
