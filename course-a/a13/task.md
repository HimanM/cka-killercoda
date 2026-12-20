## A13 · Back up the host and its trust chain

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A single kubeadm lab has a current etcd snapshot. Its host disk is failing. Preserve the local files needed to use the snapshot on a replacement host. The node uses containerd and stacked etcd.

**Question**

Default kubeadm directory containing local signing keys and certificates

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A13.answer`

Select **Check** after solving. For details run `verifyexam A13`. Read the prompt again with `cat ~/A13.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A ConfigMap export is an API object. Extract its embedded ClusterConfiguration before using kubeadm --config. A worker’s private key belongs to that worker.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inventory manifests, service flags, CA files and the datastore separately. A snapshot recovers API objects but cannot recreate host-only signing keys. Confirm which trust material survives before rebuilding.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `control plane nodes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A13.answer`

```plain
/etc/kubernetes/pki
```{{copy}}

**Use a fresh, private backup directory**

```bash
sudo -i
umask 077
mkdir -m 700 /root/cka-host
grep -En 'encryption-provider|audit-|hostPath|path:|--config' \
  "/etc/kubernetes/manifests"/*.yaml
systemctl cat kubelet > /root/cka-host/kubelet-units.txt
cp -a /etc/kubernetes /root/cka-host/
cp -a /var/lib/kubelet/pki /root/cka-host/kubelet-pki
cp -a /var/lib/kubelet/config.yaml /root/cka-host/kubelet-config.yaml
cp -a /var/lib/kubelet/kubeadm-flags.env /root/cka-host/
cp -a /etc/containerd /root/cka-host/
cp -a /etc/cni/net.d /root/cka-host/cni-config
```{{copy}}

Verify each copy. Where paths differ, use the actual unit, manifest and runtime settings. Include any encryption configuration, external keys, patches, audit policy, image registry trust and referenced files outside those directories. Preserve ownership and modes.

**Save the live configuration and verify an inventory**

```bash
export KUBECONFIG=/etc/kubernetes/admin.conf
k -n kube-system get cm kubeadm-config -o yaml > /root/cka-host/cluster.yaml
k -n kube-system get cm kubelet-config -o yaml > /root/cka-host/kubelet.yaml
kubeadm version -o short > /root/cka-host/version
cd /root/cka-host
find . -type f ! -name SHA256SUMS -print0 |
  sort -z | xargs -0 sha256sum > SHA256SUMS
sha256sum -c SHA256SUMS
```{{copy}}

Store the backup in approved encrypted storage off the failing host. Test access and compare a trusted checksum. Keep PKI separate from public lab materials. Use T4 for the live database and the storage provider’s backup process for application volumes.

A ConfigMap export is an API object. Extract its embedded ClusterConfiguration before using kubeadm --config. A worker’s private key belongs to that worker.

**Trace the API certificate to its mounted files**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
command:
  - kube-apiserver
  - --tls-cert-file=/etc/kubernetes/pki/apiserver.crt
  - --tls-private-key-file=/etc/kubernetes/pki/apiserver.key
  - --client-ca-file=/etc/kubernetes/pki/ca.crt
```

</details>

Terminal help: `startexam help A13`
