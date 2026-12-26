**Written checkpoint.** No cluster resources are provisioned.

A Pod attempts to mount a `Bound` raw `Block` PersistentVolumeClaim `raw` in namespace `data` as a filesystem directory, whereas the task requires direct unformatted device access.

### Question

Give the container array key and path key for raw block access

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X27a.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

A Bound claim proves the control plane paired two objects. Verify the device or expected application files from a real consumer before declaring recovery complete.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read volumeMode before editing the Pod. A raw block device needs a device path under volumeDevices. A filesystem mountPath describes a different interface.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `volumeDevices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X27a.answer`

```plain
volumeDevices devicePath
```{{copy}}

**Map a device**

```bash
alias k=kubectl
k -n data get pvc raw -o yaml
k -n data describe pod consumer
k -n data edit deploy consumer
```{{copy}}

**inside the target container**

```yaml
volumeDevices:
  - name: rawdisk
    devicePath: /dev/records
```{{copy}}

**under spec.template.spec**

```yaml
volumes:
  - name: rawdisk
    persistentVolumeClaim:
      claimName: raw
```{{copy}}

Remove the conflicting volumeMount for this device. After rollout, use k -n data exec deploy/consumer -- ls -l /dev/records. Inspect the device without writing to it.

</details>

Terminal help: startexam help X27a
