## T12 · Prove a Kubernetes object came back

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A previous snapshot contains shop/release with color blue. The current value is green. Restore the earlier state in an isolated lab and show that new writes work. Do not count a healthy socket as success.

**Question**

Expected recovered color and the kubectl verb for changing one field to test a write

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T12.answer`

Select **Check** after solving. For details run `verifyexam T12`. Read the prompt again with `cat ~/T12.txt`. Verify runtime behavior separately.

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

On a fresh lab namespace create the marker. Take the T4 snapshot after the first command and before changing the value.

```bash
kubectl -n shop create configmap release --from-literal=color=blue
# Take and verify the snapshot here
kubectl -n shop patch cm release --type=merge \
  -p '{"data":{"color":"green"}}'
kubectl -n shop get cm release -o jsonpath='{.data.color}{"\n"}'
```{{copy}}

**Restore and verify independently**

For a single-node kubeadm lab follow T5-T6. In the test behind this example the API and etcd were separate local processes. After simulated failure, the API was stopped, a fresh directory was restored and etcd was brought back before restarting the API.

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

Terminal help: `startexam help T12`
