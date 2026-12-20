## A28 · A worker failed halfway through joining

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A previously joined worker named node01 needs to return after a control-plane recovery. Decide whether to repair discovery, resume kubelet registration or reset just this disposable worker. The cluster also has a schedulable control plane.

**Question**

Which Node identity field distinguishes replacement objects with the same name? Use dot notation

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A28.answer`

Select **Check** after solving. For details run `verifyexam A28`. Read the prompt again with `cat ~/A28.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Reset leaves CNI configuration, many network rules and user kubeconfigs behind. After the join check Ready, taints and scheduling. Uncordon only a node you meant to return to service.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the advertised endpoint, bootstrap token lifetime and CA pin. An obsolete URL fails before authentication. Confirm discovery and kubelet registration separately before attempting another join.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm join**. Choose [kubeadm join](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-join/), then use Ctrl+F for `discovery`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A28.answer`

```plain
metadata.uid
```{{copy}}

**01   On the control plane, locate the last successful stage**

```bash
alias k=kubectl
k get nodes -o wide
k get csr
k -n kube-public get cm cluster-info
k -n kube-system get cm kubeadm-config kubelet-config
k get pods -A --field-selector spec.nodeName=node01
```{{copy}}

Evidence · Least disruptive next action  

Forbidden on cluster-info · Use A15. A worker reset cannot grant access to that ConfigMap.  

Obsolete endpoint or CA · Use A27. Compare the discovery document to the intended cluster.  

New CSR, missing Node · Check the subject, signer, usages and intended identity. Inspect kubelet logs. T15 covers client rotation.  

Node exists, CNI error · Inspect J2 before rejoining. Registration already succeeded.  

**02   Only for a confirmed stale worker that must be rebuilt**

Preserve local state and check disruption budgets. If the old Node exists, drain before touching the worker. Resolve blocked evictions or local data explicitly. Stop on failure.

```bash
alias k=kubectl
k drain node01 --ignore-daemonsets
```{{copy}}

On node01, verify the hostname and absence of control-plane duties. Review reset’s confirmation prompt. This operation removes local kubeadm state.

```bash
hostname
sudo kubeadm reset
```{{copy}}

Back on the control plane, remove the drained stale object only if required. Generate a fresh private join command and run it as root on node01. Skip deletion if there was no old Node.

```bash
alias k=kubectl
k delete node node01
sudo kubeadm token create --ttl 15m --print-join-command
k get nodes -w
```{{copy}}

Reset leaves CNI configuration, many network rules and user kubeconfigs behind. After the join check Ready, taints and scheduling. Uncordon only a node you meant to return to service.

**Compare the join endpoint with the advertised address**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
kind: JoinConfiguration
apiVersion: kubeadm.k8s.io/v1beta4
discovery:
  bootstrapToken:
    apiServerEndpoint: api.lab:6443
```

</details>

Terminal help: `startexam help A28`
