**Written checkpoint.** No cluster resources are provisioned.

The first control-plane node has completed the planned minor upgrade, while the second is still on the previous minor version. Choose the correct upgrade command on the second control-plane node and verify it.

### Question

Give the three-word kubeadm command to run on the second control plane

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X9a.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Snapshot verification answers whether a file is consistent. Only a recovered state check answers whether it contains the object you need.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the installed versions and the offered upgrade path first. Complete the control plane before the workers, respecting minor version ordering. Verify Ready and schedulability after each maintenance window.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **upgrading kubeadm clusters**. Choose [Upgrading kubeadm clusters](https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/), then use Ctrl+F for `upgrade plan`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X9a.answer`

```plain
kubeadm upgrade node
```{{copy}}

**Upgrade the additional node**

```bash
kubectl get nodes
sudo kubeadm version -o short
sudo kubeadm upgrade node --help
```{{copy}}

After installing the target kubeadm package on the additional host and confirming quorum and version compatibility, use the node workflow.

```bash
sudo kubeadm upgrade node
kubectl get --raw='/readyz?verbose'
kubectl -n kube-system get pods -o wide
```{{copy}}

Then drain the node, upgrade `kubelet`, reload systemd, restart `kubelet`, verify `Ready`, and uncordon it. Complete one control plane at a time.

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

Terminal help: startexam help X9a
