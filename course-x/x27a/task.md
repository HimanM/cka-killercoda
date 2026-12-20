## X27a · Mount a block device or recover a claim

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   A Pod tries to mount a Bound raw Block claim as a filesystem directory. The task requires direct access to the device without formatting. The claim data/raw is already correct.

**Question**

Give the container array key and path key for raw block access

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X27a.answer`

Select **Check** after solving. For details run `verifyexam X27a`. Read the prompt again with `cat ~/X27a.txt`. Verify runtime behavior separately.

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

**Answer A   Map a device**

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

Terminal help: `startexam help X27a`
