## T24 · Sign off a recovery in dependency order

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The API now answers. A colleague asks whether the restore is complete. Collect evidence for the node, database contents, controllers, network and persistent application state. Do not declare success solely from a green health endpoint.

**Question**

Give the readiness endpoint and the DNS Service name to verify after recovery

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T24.answer`

Select **Check** after solving. For details run `verifyexam T24`. Read the prompt again with `cat ~/T24.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Keep preserved host files, the old data directory and rollback material until the tested recovery meets the objective. Record exactly which checks were unavailable and why.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Validate dependencies from storage through API readiness, controller activity and a fresh Pod. Each layer can appear healthy while the next one is still unable to serve requests.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `cluster failure modes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T24.answer`

```plain
/readyz kube-dns
```{{copy}}

**01   On the repaired control plane**

```bash
sudo systemctl is-active containerd kubelet
sudo crictl ps
sudo kubeadm certs check-expiration
curl -fsS http://127.0.0.1:10248/healthz
```{{copy}}

Use the actual runtime. A kubelet health listener can be disabled or moved. If enabled, it shows local liveness. Confirm etcd endpoint health and membership with T4 before interpreting API checks.

**02   With the intended administrative client**

```bash
alias k=kubectl
k get --raw='/readyz?verbose'
k get nodes -o wide
k get csr
k get deploy,sts,ds -A
k get pods -A -o wide
k get svc,endpointslices -A
k get pv
k get pvc -A
k get events -A --sort-by=.metadata.creationTimestamp
```{{copy}}

Compare actual and desired counts, node labels, taints, CNI agents, DNS and the chosen proxy implementation. A controller that cannot write may leave old Pods running. Read a unique marker from before the snapshot and confirm a permitted fresh write as in T22.

**03   From an existing, suitable client**

```bash
alias k=kubectl
k -n tools exec probe -- nslookup kubernetes.default
k -n tools exec probe -- wget -T 3 -O- http://web.shop/
k -n shop logs deploy/web --tail=5
```{{copy}}

Inspect a known file on a mounted volume or a read-only application record. Compare it with the separately protected volume backup. Confirm an intended user can perform the required operation and cannot exceed their role.

Keep preserved host files, the old data directory and rollback material until the tested recovery meets the objective. Record exactly which checks were unavailable and why.

</details>

Terminal help: `startexam help T24`
