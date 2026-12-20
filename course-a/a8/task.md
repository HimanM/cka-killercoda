## A8 · Upgrade without skipping a minor

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Upgrade the first control plane from 1.36 to the lab’s 1.37 patch on Debian. Keep packages pinned. Explain how the next worker differs.

**Question**

Give the kubeadm upgrade subcommands for first control plane and worker, in order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A8.answer`

Select **Check** after solving. For details run `verifyexam A8`. Read the prompt again with `cat ~/A8.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If eviction is blocked, inspect the PodDisruptionBudget and available replicas. Do not force deletion or discard emptyDir data without understanding what would be lost.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the installed versions and the offered upgrade path first. Complete the control plane before the workers, respecting minor version ordering. Verify Ready and schedulability after each maintenance window.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **upgrading kubeadm clusters**. Choose [Upgrading kubeadm clusters](https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/), then use Ctrl+F for `upgrade plan`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A8.answer`

```plain
apply node
```{{copy}}

**Choose the actual package and Kubernetes versions**

Back up state. Read the release notes and confirm CNI support. Configure the signed pkgs.k8s.io repository for the target minor using the lab instructions. On the first control plane, run as root with the correct admin kubeconfig.

```bash
export KUBECONFIG=/etc/kubernetes/admin.conf
apt-get update
apt-cache madison kubeadm
apt-cache madison kubelet
apt-cache madison kubectl
```{{copy}}

Substitute the exact available package version for 1.37.0-1.1 and its matching upstream version for v1.37.0. Confirm each command succeeds before continuing.

```bash
apt-mark unhold kubeadm
apt-get install -y kubeadm=1.37.0-1.1
apt-mark hold kubeadm
kubeadm version
kubeadm upgrade plan
kubeadm upgrade apply v1.37.0
kubectl drain cp1 --ignore-daemonsets
```{{copy}}

**Upgrade the local kubelet after drain**

```bash
apt-mark unhold kubelet kubectl
apt-get install -y kubelet=1.37.0-1.1 kubectl=1.37.0-1.1
apt-mark hold kubelet kubectl
systemctl daemon-reload
systemctl restart kubelet
kubectl wait node/cp1 --for=condition=Ready --timeout=180s
kubectl uncordon cp1
kubectl get nodes -o wide
```{{copy}}

On subsequent control planes and workers, upgrade kubeadm and run kubeadm upgrade node in place of plan/apply. Drain and uncordon the correct node from an admin shell. Upgrade the CNI as its provider directs.

If eviction is blocked, inspect the PodDisruptionBudget and available replicas. Do not force deletion or discard emptyDir data without understanding what would be lost.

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

Terminal help: `startexam help A8`
