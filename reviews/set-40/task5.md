**Written checkpoint.** No cluster resources are provisioned.

A prior snapshot contains ConfigMap `release` with `color=blue` in namespace `shop`, whereas the live ConfigMap currently has `color=green`.
- Restore the earlier state in an isolated lab and verify that new writes succeed without relying solely on a healthy socket.

### Question

Expected recovered color and the kubectl verb for changing one field to test a write

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/T12.answer`.

Select **Check** when finished.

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

Save this line in `~/T12.answer`

```plain
blue patch
```{{copy}}

**Make the before and after states unambiguous**

On a fresh lab namespace create the marker. Take the snapshot after the first command and before changing the value.

```bash
kubectl -n shop create configmap release --from-literal=color=blue
# Take and verify the snapshot here
kubectl -n shop patch cm release --type=merge \
  -p '{"data":{"color":"green"}}'
kubectl -n shop get cm release -o jsonpath='{.data.color}{"\n"}'
```{{copy}}

**Restore and verify independently**

For a single-node kubeadm lab, perform an offline restore into a new directory and update the static Pod hostPath. In the test behind this example the API and etcd were separate local processes. After simulated failure, the API was stopped, a fresh directory was restored and etcd was brought back before restarting the API.

```bash
kubectl get --raw=/readyz
kubectl -n shop get cm release -o jsonpath='{.data.color}{"\n"}'
kubectl -n shop create cm post-check --from-literal=ok=yes
kubectl -n shop get cm post-check -o jsonpath='{.data.ok}{"\n"}'
```{{copy}}

Observed in the lab · What it proves  

Snapshot revision 212 · A concrete recovery point existed. Your revision will differ.  

green before failure · A later write occurred after the backup.  

ok and blue · The restarted API passed readiness and saw the expected earlier object.  

post-check created, yes · A new API write succeeded and a subsequent read retrieved it.  

Use a dedicated verification object only in an authorized lab. On a task asking solely for a backup, stop after verifying the file. A restore is a separate, disruptive operation.

</details>

Terminal help: startexam help T12
