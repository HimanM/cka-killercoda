## X25a · Delayed provisioning and an empty class

A   A claim named scratch in dev uses a StorageClass with WaitForFirstConsumer. It remains Pending with no Pods using it. Create a consumer without bypassing the scheduler.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which exact Pod spec field bypasses scheduling and must be avoided?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X25a.answer`

Select **Check** after solving. For details run `verifyexam X25a`. Read the prompt again with `cat ~/X25a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

WaitForFirstConsumer is a timing rule. The empty class is a provisioning choice. Diagnose those separately.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/X25a.answer`

```plain
nodeName
```{{copy}}

**Answer A   Generate the Pod and add a mount**

```bash
alias k=kubectl
k -n dev describe pvc scratch
k -n dev run check --image=busybox:1.36 --dry-run=client -o yaml \
  --command -- sleep 3600 > check.yaml
vi check.yaml
```{{copy}}

**add under spec**

```yaml
volumes:
  - name: disk
    persistentVolumeClaim:
      claimName: scratch
```{{copy}}

**add inside the existing container**

```yaml
volumeMounts:
  - name: disk
    mountPath: /scratch
```{{copy}}

```bash
alias k=kubectl
k -n dev apply -f check.yaml
k -n dev get pod,pvc -o wide
k -n dev exec check -- df -h /scratch
```{{copy}}

If Pending persists, inspect both the Pod and claim events. Use nodeSelector when placement is required. Direct nodeName assignment skips normal scheduling and can stall delayed binding.

</details>

Terminal help: `startexam help X25a`
