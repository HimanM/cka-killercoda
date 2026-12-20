## T23 · Take a snapshot with explicit flags

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Save /var/backups/cka/direct.db from the local TLS endpoint. Do not stop the API server. A previous command reported “conflicting environment variable”. Finish with a checksum and an offline restore test in a new directory.

**Question**

Environment variable conflicting with an explicit etcdctl --endpoints flag

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T23.answer`

Select **Check** after solving. For details run `verifyexam T23`. Read the prompt again with `cat ~/T23.txt`. Verify runtime behavior separately.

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

Save this line in `~/T23.answer`

```plain
ETCDCTL_ENDPOINTS
```{{copy}}

**01   Start in a fresh root shell**

```bash
sudo -i
grep -E 'urls|file|data-dir' /etc/kubernetes/manifests/etcd.yaml
cd /etc/kubernetes/pki/etcd
ls ca.crt healthcheck-client.crt healthcheck-client.key
```{{copy}}

Use the actual client URL and credentials from your lab. If T4’s four exports are still active in this practice shell, clear them before passing the same options explicitly.

```bash
unset ETCDCTL_ENDPOINTS ETCDCTL_CACERT ETCDCTL_CERT ETCDCTL_KEY
```{{copy}}

**02   Save once from one endpoint**

```bash
umask 077
install -d -m 700 /var/backups/cka
ls -la /var/backups/cka
```{{copy}}

Stop if any destination exists. Keep the current directory in pki/etcd so the relative certificate paths resolve.

```bash
etcdctl --endpoints=https://127.0.0.1:2379 \
  --cacert=ca.crt --cert=healthcheck-client.crt \
  --key=healthcheck-client.key snapshot save /var/backups/cka/direct.db
cd /var/backups/cka
etcdutl snapshot status direct.db -w table
sha256sum direct.db > direct.db.sha256
sha256sum -c direct.db.sha256
```{{copy}}

**03   Test a restore only when requested**

```bash
etcdutl snapshot restore direct.db --data-dir /var/backups/cka/trial
ls -lh /var/backups/cka/trial/member/snap/db
```{{copy}}

The trial writes sensitive data to a new, private directory. It never starts a member. For an actual single-member cutover use T5-T6 with the correct peer URLs, membership, revision handling and manifest paths. Keep the trusted checksum separately.

Both etcdctl 3.6.5 and 3.7.0 rejected an explicit endpoint when ETCDCTL_ENDPOINTS was set to that same value. That error occurs before a network request. Changing certificates or restarting etcd cannot fix it.

</details>

Terminal help: `startexam help T23`
