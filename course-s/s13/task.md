A writer Pod has finished and been removed. Preserve PersistentVolumeClaim `exports` in namespace `vault` and its bound PersistentVolume.
- Create Pod `reader` in namespace `vault` with container `app` (`busybox:1.36`), mounting claim `exports` as volume `files` at `/data` (`readOnly: true`).
- Keep Pod `reader` running and save the unchanged `/data/receipt` line in `~/receipt.txt`.

Select **Check** when finished.

<details><summary>Tip</summary>

A Pod disappearing does not delete an independent PVC. The reclaim policy matters when the claim is released. Find the bound volume before investigating the mount.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the bound claim to its PV. Compare reclaim policy, provisioning and container mount permissions separately. Check the original file through a new consumer without modifying the data.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `persistentVolumeClaim`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect the original storage**

```bash
kubectl -n vault get pvc exports -o wide
kubectl get sc cka-session -o yaml
kubectl get pv
```{{copy}}

The setup uses an available local-path provisioner or prepares a static local PV. The live class identifies which path was used. Both variants preserve the writer’s actual file and require the same claim name.

**reader.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata: {name: reader, namespace: vault}
spec:
  containers:
    - name: app
      image: busybox:1.36
      command: ["sleep", "3600"]
      volumeMounts:
        - name: files
          mountPath: /data
          readOnly: true
  volumes:
    - name: files
      persistentVolumeClaim:
        claimName: exports
```{{copy}}

```bash
kubectl apply -f reader.yaml
kubectl -n vault wait pod/reader --for=condition=Ready --timeout=120s
kubectl -n vault exec reader -- cat /data/receipt > ~/receipt.txt
cat ~/receipt.txt
```{{copy}}

Redirection occurs on controlplane. The receipt differs between sessions. The read-only mount applies to this container even though the PVC allows a single node to mount it for writing.

</details>

Terminal help: startexam help S13
