## T4 · Make a verifiable etcd backup

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

On cp1, save a live snapshot at /var/backups/cka/before.db. Record a checksum and inspect the revision. The cluster has one local etcd member and uses kubeadm certificates.

**Question**

Give the two three-word commands for online capture and offline status in etcd 3.6

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T4.answer`

Select **Check** after solving. For details run `verifyexam T4`. Read the prompt again with `cat ~/T4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Verify that the chosen endpoint can serve a read before saving. Snapshot status reports revision and key count. Record a separate checksum so a later transfer can be checked without touching production data.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `snapshot save`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T4.answer`

```plain
etcdctl snapshot save etcdutl snapshot status
```{{copy}}

**Find the actual credentials**

Run as root. Check the client endpoint and mounted paths against the manifest. Set these four standard etcdctl environment values once for the local TLS session. Use a client authorized to take snapshots.

```bash
grep -E 'urls|file|data-dir' /etc/kubernetes/manifests/etcd.yaml
grep -E -- '--etcd-' /etc/kubernetes/manifests/kube-apiserver.yaml
export ETCDCTL_ENDPOINTS=https://127.0.0.1:2379
export ETCDCTL_CACERT=/etc/kubernetes/pki/etcd/ca.crt
export ETCDCTL_CERT=/etc/kubernetes/pki/etcd/healthcheck-client.crt
export ETCDCTL_KEY=/etc/kubernetes/pki/etcd/healthcheck-client.key
etcdctl endpoint health
etcdctl endpoint status -w table
etcdctl member list -w table
```{{copy}}

**Take the snapshot from one healthy endpoint**

```bash
umask 077
install -d -m 700 /var/backups/cka
cd /var/backups/cka
test ! -e before.db && etcdctl snapshot save before.db
etcdutl snapshot status before.db -w table
sha256sum before.db > before.sha256
sha256sum -c before.sha256
```{{copy}}

Stop on error or if before.db exists. Status reports hash, revision, keys and size. Keep a trusted checksum separately. A test restore independently confirms recoverability.

An etcd snapshot holds API data, including Secrets. Preserve host PKI, static manifests, kubeadm settings, encryption keys and the contents of persistent volumes separately. A checksum proves file consistency. A test restore proves much more.

</details>

Terminal help: `startexam help T4`
