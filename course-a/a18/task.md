## A18 · Recover a usable kubeadm configuration

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The only file labeled backup is a ConfigMap export. Reconstruct a reviewed input without replacing a working control plane. Use root on the correct node and a new protected directory.

**Question**

Key inside data to extract, followed by the node-specific kubeadm kind to add

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A18.answer`

Select **Check** after solving. For details run `verifyexam A18`. Read the prompt again with `cat ~/A18.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The notation CFG in some instructions represents a path you supply. Here it is /root/reconstruct/recovery.yaml. Defaults describe the installed tool’s template. Validation cannot detect the wrong historical subnet or CA.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the recorded kubeadm settings with the live manifests. Preserve service CIDR, endpoint, certificates and version. A generated default is only a starting point when original settings are missing.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm config**. Choose [kubeadm Configuration (v1beta4)](https://kubernetes.io/docs/reference/config-api/kubeadm-config.v1beta4/), then use Ctrl+F for `ClusterConfiguration`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A18.answer`

```plain
ClusterConfiguration InitConfiguration
```{{copy}}

**01   Save both the envelope and the value**

```bash
umask 077
mkdir -m 700 /root/reconstruct
cd /root/reconstruct
export KUBECONFIG=/etc/kubernetes/admin.conf
kubectl -n kube-system get cm kubeadm-config -o yaml > saved-cm.yaml
kubectl -n kube-system get cm kubeadm-config \
  -o jsonpath='{.data.ClusterConfiguration}' > cluster.yaml
kubectl -n kube-system get cm kubelet-config -o yaml > kubelet-cm.yaml
head cluster.yaml
```{{copy}}

Stop if a command fails. The first file restores evidence of the ConfigMap. Only the nested string is a ClusterConfiguration. It does not contain the node’s private keys, exact original InitConfiguration or current etcd database.

**02   Fill in the node-local documents**

```bash
kubeadm version -o short
kubeadm config print init-defaults \
  --component-configs KubeletConfiguration,KubeProxyConfiguration \
  > recovery.yaml
grep -n '^kind:' recovery.yaml
vi recovery.yaml
```{{copy}}

Replace the generated ClusterConfiguration document with the verified cluster.yaml. Keep one document per kind. Separate documents with three dashes. Reconstruct node name, CRI socket, local address and bind port from the host. Keep component documents only when correct for this cluster. A proxy-free design needs separate handling.

**03   Compare before using the file**

```bash
grep -n '^kind:' recovery.yaml
kubeadm config validate --config recovery.yaml
kubeadm config images list --config recovery.yaml
```{{copy}}

The notation CFG in some instructions represents a path you supply. Here it is /root/reconstruct/recovery.yaml. Defaults describe the installed tool’s template. Validation cannot detect the wrong historical subnet or CA.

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

Terminal help: `startexam help A18`
