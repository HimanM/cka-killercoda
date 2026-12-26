Unused PersistentVolumeClaim `archive` in namespace `vault` is `Pending`.
- Record only the binding event reason in `~/binding.txt`.
- Replace only this empty, never-bound claim `archive` in namespace `vault` with a `1Gi` classless `ReadWriteOnce` claim that preserves the existing selector and binds to the original `1Gi` PersistentVolume `cka-archive`.

Select **Check** when finished.

<details><summary>Tip</summary>

An omitted storageClassName can select the default class. An explicit empty string requests a volume with no class. Compare requested capacity with the PV before editing anything.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare requested capacity with the available volume and verify the claim has never bound. A replacement claim has a new UID. An existing data volume must keep its identity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `Binding`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Establish that replacement is safe**

```bash
kubectl -n vault describe pvc archive
kubectl -n vault get pvc archive -o yaml
kubectl get pv cka-archive -o yaml
kubectl -n vault get pods -o wide
```{{copy}}

The claim requests 2Gi. The matching PV has only 1Gi. Read the Reason column even when Type is Normal. Filtering for warnings can hide FailedBinding. Save the reason before deletion. Stop if the claim has bound or a Pod uses it.

**archive.yaml**

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata: {name: archive, namespace: vault}
spec:
  storageClassName: ""
  accessModes: [ReadWriteOnce]
  selector:
    matchLabels:
      lab.example/volume: archive
  resources:
    requests:
      storage: 1Gi
```{{copy}}

```bash
echo FailedBinding > ~/binding.txt
kubectl -n vault delete pvc archive
kubectl apply -f archive.yaml
kubectl -n vault get pvc archive
kubectl get pv cka-archive
```{{copy}}

Expect Bound on both objects and vault/archive in the claim column. Shrinking a bound volume is unsupported. This procedure uses explicit permission to replace a never-bound request.

</details>

Terminal help: startexam help S12
