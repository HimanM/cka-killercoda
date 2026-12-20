## T21 · A healthy member serves the wrong state

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A single-member restore was meant to recover the May invoice batch. All health checks pass. The API still reports June. You have the verified May snapshot and a separate saved manifest. Find the wrong disk without discarding either directory.

**Question**

Expected invoice batch, then directory flag in the etcd command to trace through the mount

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T21.answer`

Select **Check** after solving. For details run `verifyexam T21`. Read the prompt again with `cat ~/T21.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If the API points to another store, the local volume edit cannot fix that connection. Check the actual endpoint, context and namespace before stopping any healthy process.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Record an original object UID and expected value. Restore to a fresh host directory and inspect the running mount after restart. A healthy API backed by the wrong database can still return objects with familiar names.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `restoring`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T21.answer`

```plain
may --data-dir
```{{copy}}

**Check the actual Pod and its mount**

```bash
sudo -i
crictl ps --name etcd
cd /etc/kubernetes/manifests
grep -nE 'data-dir|mountPath|hostPath|path:|etcd-data' etcd.yaml
grep -- --etcd-servers kube-apiserver.yaml
ls -ld /var/lib/etcd /var/lib/etcd-restored
ls -l /var/lib/etcd-restored/member/snap/db
```{{copy}}

Trace --data-dir to a container mountPath. Match that mount’s name to volumes[].name and inspect the associated hostPath. Check the live container with crictl inspect using its ID. The manifest may have changed since startup.

**Worked answer for this fault**

Location · Before and after  

Container data directory · /var/lib/etcd in both cases.  

Volume mount · The etcd-data volume is mounted at /var/lib/etcd in both cases.  

Host directory · The running Pod still uses /var/lib/etcd. The intended recovered member is in /var/lib/etcd-restored.  

**Switch only after confirming the recovery plan**

Protect any newer writes before an authorized cutover. Quiesce writers and stop the components in T5 order. Reuse the verified restored directory if it is still pristine and matches this member. Stage the hostPath correction outside the watched directory and follow T6.

```bash
kubectl --kubeconfig=/etc/kubernetes/admin.conf get --raw=/readyz
kubectl -n checkout get cm invoice -o jsonpath='{.data.batch}{"\n"}' \
  --kubeconfig=/etc/kubernetes/admin.conf
```{{copy}}

If the API points to another store, the local volume edit cannot fix that connection. Check the actual endpoint, context and namespace before stopping any healthy process.

</details>

Terminal help: `startexam help T21`
