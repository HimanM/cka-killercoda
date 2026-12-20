## A11 · Reconstruct a reviewed kubeadm file

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Prepare a two-document configuration for cp1 with local etcd, an API address of 10.0.0.11 and stable endpoint api.lab:6443. Validate it without initializing a new cluster.

**Question**

Two kubeadm configuration kinds in file order, node first

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A11.answer`

Select **Check** after solving. For details run `verifyexam A11`. Read the prompt again with `cat ~/A11.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use kubeadm for this file. kubectl apply cannot create InitConfiguration. Match the installed etcd tools and real image versions, which may differ from these defaults.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the recorded kubeadm settings with the live manifests. Preserve service CIDR, endpoint, certificates and version. A generated default is only a starting point when original settings are missing.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm config**. Choose [kubeadm Configuration (v1beta4)](https://kubernetes.io/docs/reference/config-api/kubeadm-config.v1beta4/), then use Ctrl+F for `ClusterConfiguration`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A11.answer`

```plain
InitConfiguration ClusterConfiguration
```{{copy}}

**kubeadm.yaml**

```yaml
apiVersion: kubeadm.k8s.io/v1beta4
kind: InitConfiguration
localAPIEndpoint:
  advertiseAddress: 10.0.0.11
  bindPort: 6443
nodeRegistration:
  name: cp1
  criSocket: unix:///run/containerd/containerd.sock
---
apiVersion: kubeadm.k8s.io/v1beta4
kind: ClusterConfiguration
kubernetesVersion: v1.37.0
controlPlaneEndpoint: api.lab:6443
networking:
  podSubnet: 10.244.0.0/16
  serviceSubnet: 10.96.0.0/12
  dnsDomain: cluster.local
apiServer:
  certSANs:
    - api.lab
    - 10.0.0.11
etcd:
  local:
    dataDir: /var/lib/etcd
```{{copy}}

**Validate and compare the resulting image versions**

```bash
test -s "kubeadm.yaml" && kubeadm config validate --config "kubeadm.yaml"
kubeadm config images list --config "kubeadm.yaml"
kubeadm init phase control-plane apiserver --config "kubeadm.yaml" --dry-run
```{{copy}}

The v1.37.0 test binary accepted this file and selected registry.k8s.io/etcd:3.7.0-0. Its dry-run manifest used the local 2379 client endpoint. The T7 loopback restore also recovered blue at revision 1000000002 with etcd 3.7.0.

Use kubeadm for this file. kubectl apply cannot create InitConfiguration. Match the installed etcd tools and real image versions, which may differ from these defaults.

</details>

Terminal help: `startexam help A11`
