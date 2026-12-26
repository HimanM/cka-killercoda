Bound PersistentVolumeClaim `data` in namespace `vault` is pinned to the tainted control-plane node.
- Recreate `Pending` Pod `reader` in namespace `vault` with the required toleration while keeping container `app`, its command, and the node taint and disk.
- Add container `audit` using `busybox:1.36` with command `["sleep", "3600"]`.
- Mount volume `files` at `/data` in both containers: writable for `app` and read-only for `audit`.

Select **Check** when finished.

<details><summary>Tip</summary>

ReadWriteOnce limits the number of mounting nodes. Per-container write protection belongs on the individual volumeMount.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A Pod using a local PV must run on a compatible node. A toleration permits placement. Volume affinity still constrains it.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `readOnly`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Identify the constraint and preserve the writer**

```bash
kubectl -n vault describe pod reader
kubectl get pv cka-share -o yaml
kubectl -n vault get pod reader -o yaml > reader.yaml
vi reader.yaml
```{{copy}}

Keep the original app command and volume. Remove status and server-generated metadata. Add the following toleration under spec and append audit to the existing containers list. Do not overwrite app.

**Fields under spec to merge**

```yaml
tolerations:
  - key: node-role.kubernetes.io/control-plane
    operator: Exists
    effect: NoSchedule
containers:
  - name: audit
    image: busybox:1.36
    command: [sleep, "3600"]
    volumeMounts:
      - {name: files, mountPath: /data, readOnly: true}
```{{copy}}

**02   Replace only the Pod**

```bash
kubectl -n vault delete pod reader
kubectl apply -f reader.yaml
kubectl -n vault wait pod/reader --for=condition=Ready --timeout=120s
kubectl -n vault exec reader -c app -- cat /data/record
kubectl -n vault exec reader -c audit -- cat /data/record
kubectl -n vault exec reader -c audit -- touch /data/blocked
```{{copy}}

Both reads must agree. The final write should fail with a read-only filesystem error. If scheduling still fails, compare the PV affinity with node labels and the remaining taints.

</details>

Terminal help: startexam help S16
