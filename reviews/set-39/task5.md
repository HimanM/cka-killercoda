## T6 · Switch storage and prove recovery

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Continue T5. The static Pod mounts host /var/lib/etcd at /var/lib/etcd inside the container. Start from the restored database, then verify a ConfigMap that existed at snapshot time.

**Question**

Which volume field points to the restored directory on the host? Use dot notation starting with hostPath

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T6.answer`

Select **Check** after solving. For details run `verifyexam T6`. Read the prompt again with `cat ~/T6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Record an original object UID and expected value. Restore to a fresh host directory and inspect the running mount after restart. A healthy API backed by the wrong database can still return objects with familiar names.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `restoring`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T6.answer`

```plain
hostPath.path
```{{copy}}

**Keep the path inside the container stable**

Edit the staged etcd.yaml in the hold directory. Locate the volume by its name in volumeMounts. Change only the matching hostPath.path. This is a fragment of the updated Pod.

**volume fragment**

```yaml
volumes:
  - name: etcd-data
    hostPath:
      path: /var/lib/etcd-restored
      type: DirectoryOrCreate
```{{copy}}

The mountPath and --data-dir inside etcd still say /var/lib/etcd. Confirm ownership, permissions and security labels suit the process. A wrong hostPath with DirectoryOrCreate may start an empty database.

```bash
cd /root/hold
test -s /var/lib/etcd-restored/member/snap/db
vi etcd.yaml
diff -u original/etcd.yaml etcd.yaml
mv etcd.yaml /etc/kubernetes/manifests/
crictl ps -a --name etcd
etcdctl endpoint health
etcdctl member list -w table
```{{copy}}

**Start each layer only after the preceding check passes**

```bash
mv kube-apiserver.yaml /etc/kubernetes/manifests/
export KUBECONFIG=/etc/kubernetes/admin.conf
kubectl get --raw='/readyz?verbose'
kubectl -n shop get cm release -o jsonpath='{.data.color}{"\n"}'
mv kube-controller-manager.yaml kube-scheduler.yaml /etc/kubernetes/manifests/
kubectl get nodes
kubectl get pods -A
```{{copy}}

Wait between steps. The expected color is blue. If missing, pause reconciliation and verify the snapshot and mount. To revert before accepting writes, stop the API and etcd in order, then restore the saved manifest only if the old store is usable.

A revision bump must exceed the possible gap since backup. One billion is an example. Marking revisions compacted forces old watches to relist so controllers discard stale cached state.

</details>

Terminal help: `startexam help T6`
