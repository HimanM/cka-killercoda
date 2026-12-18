## T12 · Prove a Kubernetes object came back

A previous snapshot contains shop/release with color blue. The current value is green. Restore the earlier state in an isolated lab and show that new writes work. Do not count a healthy socket as success.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Expected recovered color and the kubectl verb for changing one field to test a write

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T12.answer`

Select **Check** after solving. For details run `verifyexam T12`. Read the prompt again with `cat ~/T12.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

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
