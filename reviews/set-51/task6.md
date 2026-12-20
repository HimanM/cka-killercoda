## m2 · Timed case 02

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Create a verified live snapshot at /var/backups/cka/before.db using the configured client credentials. Save a checksum alongside it. Do not interrupt the API or restart etcd.

Evidence exercise only. Write your plan on this playground. Do not run host or storage changes here.
On a prepared single-member kubeadm lab, check the snapshot path is unused. The local client listens on https://127.0.0.1:2379. The manifest mounts /etc/kubernetes/pki/etcd, including ca.crt, healthcheck-client.crt and healthcheck-client.key. The backup destination allows root access. Offline, record the commands and required successful checks without inventing output.

**Question**

Give the three-word live save command followed by the offline status command for etcd 3.6

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/m2.answer`

Select **Check** after solving. For details run `verifyexam m2`. Read the prompt again with `cat ~/m2.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Verify that the chosen endpoint can serve a read before saving. Snapshot status reports revision and key count. Record a separate checksum so a later transfer can be checked without touching production data.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `snapshot save`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/m2.answer`

```plain
etcdctl snapshot save etcdutl snapshot status
```{{copy}}

**02   Save and verify without a restart**

If this is a new terminal, repeat the four exports above. Stop if before.db exists. Check the revision and checksum.

```bash
umask 077
install -d -m 700 /var/backups/cka
cd /var/backups/cka
test ! -e before.db && etcdctl snapshot save before.db
etcdutl snapshot status before.db -w table
sha256sum before.db > before.sha256
sha256sum -c before.sha256
```{{copy}}

The snapshot task ends with the verified file. Do not stop etcd or restore it for question 02.

</details>

Terminal help: `startexam help m2`
