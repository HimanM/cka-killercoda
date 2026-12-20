## A10 · Where kubeadm configuration comes from

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

An instruction says to use --config "$CFG", but there is no such file in the backup. The API is still available. Recover the cluster-wide settings and identify which node-specific values are missing.

**Question**

Namespace, ConfigMap name and data key for kubeadm cluster settings

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A10.answer`

Select **Check** after solving. For details run `verifyexam A10`. Read the prompt again with `cat ~/A10.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

kubeadm config print init-defaults is a template generator. Its sample node name, address and token cannot reconstruct a missing cluster.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the recorded kubeadm settings with the live manifests. Preserve service CIDR, endpoint, certificates and version. A generated default is only a starting point when original settings are missing.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm config**. Choose [kubeadm Configuration (v1beta4)](https://kubernetes.io/docs/reference/config-api/kubeadm-config.v1beta4/), then use Ctrl+F for `ClusterConfiguration`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A10.answer`

```plain
kube-system kubeadm-config ClusterConfiguration
```{{copy}}

**Extract the inner YAML, keeping its wrapper separately**

CFG is a Bash variable. It has no default value supplied by Kubernetes. On a working control plane, enter a protected shell with the correct admin credentials.

```bash
sudo -i
umask 077
export KUBECONFIG=/etc/kubernetes/admin.conf
mkdir -m 700 /root/cluster-config
k -n kube-system get cm kubeadm-config -o yaml > \
  /root/cluster-config/wrapper.yaml
kubectl -n kube-system get cm kubeadm-config \
  -o jsonpath='{.data.ClusterConfiguration}' > /root/cluster-config/cluster.yaml
k -n kube-system get cm kubelet-config -o yaml > \
  /root/cluster-config/kubelet-cm.yaml
head /root/cluster-config/cluster.yaml
kubeadm config validate --config /root/cluster-config/cluster.yaml
```{{copy}}

The wrapper is a Kubernetes ConfigMap. Its data value is a kubeadm ClusterConfiguration. Passing the entire ConfigMap to kubeadm selects the wrong API type. The extracted configuration can still omit the local node address, nodeRegistration values, local patches and host-only settings.

**Collect evidence even when the API is unavailable**

```bash
hostname
ip -br address
grep -E -- '--advertise-address|--service-cluster-ip-range|--etcd-' \
  /etc/kubernetes/manifests/kube-apiserver.yaml
grep -E -- '--name=|--data-dir|--initial-cluster=' \
  /etc/kubernetes/manifests/etcd.yaml
cat /var/lib/kubelet/kubeadm-flags.env
openssl x509 -in /etc/kubernetes/pki/apiserver.crt \
  -noout -ext subjectAltName
```{{copy}}

Compare saved settings, manifests, systemd arguments and certificate identities. Add local values intentionally as in A11. An external etcd setup may correctly have no local etcd manifest.

kubeadm config print init-defaults is a template generator. Its sample node name, address and token cannot reconstruct a missing cluster.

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

Terminal help: `startexam help A10`
