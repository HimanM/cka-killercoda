## S9 · A free local volume on the wrong node

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The 1Gi claim seat/chair stays Pending while rack-two remains Available. The class delays binding. Preserve the local data and identify which consumer can use it.

**Question**

The volume is on host two. Give its binding mode and eligible hostname

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/S9.answer`

Select **Check** after solving. For details run `verifyexam S9`. Read the prompt again with `cat ~/S9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Changing a local volume’s node affinity cannot move its files. Keep the physical location accurate. An assigned Pod and Bound claim alone cannot prove a successful mount.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the volume’s node affinity with the consumer’s placement constraints. Delayed binding needs a schedulable consumer. A forced nodeName bypasses the scheduler that selects the volume.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **storage classes**. Choose [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), then use Ctrl+F for `WaitForFirstConsumer`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/S9.answer`

```plain
WaitForFirstConsumer two
```{{copy}}

**01   Follow the claim to the disk**

```bash
alias k=kubectl
k -n seat get pvc chair -o yaml
k get sc late-local -o yaml
k get pv rack-two -o yaml
k -n seat describe pod wrong-rack
k get nodes -L kubernetes.io/hostname
```{{copy}}

The class uses kubernetes.io/no-provisioner and WaitForFirstConsumer. No dynamic disk appears. With no consumer, the binder waits. Once a consumer exists, the scheduler checks its placement and the volume’s node affinity together.

**PersistentVolume spec excerpt**

```yaml
local:
  path: /mnt/cka-lab/seat
nodeAffinity:
  required:
    nodeSelectorTerms:
      - matchExpressions:
          - key: kubernetes.io/hostname
            operator: In
            values:
              - two
```{{copy}}

**02   Resolve the conflict without moving a disk**

The first consumer selected one, but the volume is accessible only on two. The event reported no available persistent volumes to bind on the requested host. If the consumer may move, correct its template or submit a permitted new candidate targeting two.

```bash
alias k=kubectl
k create -f correct-rack.yaml
k -n seat get pod correct-rack -o wide
k -n seat get pvc chair -o wide
k get pv rack-two
```{{copy}}

The candidate was assigned to two. Both the claim and volume became Bound. The first candidate remained Pending. A real worker must also have the intended directory, permissions and data.

**03   Confirm the mount on a live worker**

```bash
alias k=kubectl
k -n seat describe pod correct-rack
k -n seat exec correct-rack -- ls -la /work
```{{copy}}

Changing a local volume’s node affinity cannot move its files. Keep the physical location accurate. An assigned Pod and Bound claim alone cannot prove a successful mount.

</details>

Terminal help: `startexam help S9`
