## L10b · Binding failure or mount failure

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 16   /   The claim is Bound. The container remains in ContainerCreating with FailedMount.

**Question**

After binding, which node agent coordinates mounting through the storage interface? Give agent and interface acronym

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L10b.answer`

Select **Check** after solving. For details run `verifyexam L10b`. Read the prompt again with `cat ~/L10b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the current phase and binding UID before treating an old event as current. Then inspect the consumer’s mount events. A Bound claim cannot supply a separate missing ConfigMap or Secret.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `Bound`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L10b.answer`

```plain
kubelet CSI
```{{copy}}

```bash
alias k=kubectl
k -n data describe pod report
k -n data get pvc reports -o wide
k get volumeattachments.storage.k8s.io
```{{copy}}

Read the exact event. A missing Secret volume requires that named object and key in data. For an attachable CSI disk inspect the published node and CSI node plugin. Fix the cause and check the mount and a known file. A bound claim alone cannot prove a mount.

Differentiate FailedAttachVolume from FailedMount. Never detach an active writer just to clear a scheduling symptom.

</details>

Terminal help: `startexam help L10b`
