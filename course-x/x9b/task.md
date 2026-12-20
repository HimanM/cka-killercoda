## X9b · Maintain a cluster without losing evidence

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   A saved etcd snapshot is present but the operator cannot establish whether it predates an accidental deletion. Determine what is safe to conclude.

**Question**

Can a successful status check alone prove the deleted data exists? Answer yes or no

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X9b.answer`

Select **Check** after solving. For details run `verifyexam X9b`. Read the prompt again with `cat ~/X9b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Snapshot verification answers whether a file is consistent. Only a recovered state check answers whether it contains the object you need.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inventory manifests, service flags, CA files and the datastore separately. A snapshot recovers API objects but cannot recreate host-only signing keys. Confirm which trust material survives before rebuilding.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `control plane nodes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X9b.answer`

```plain
no
```{{copy}}

**Answer B   Separate integrity from history**

```bash
cd /var/backups/cka
sha256sum -c before.sha256
etcdutl snapshot status before.db -w table
stat before.db
```{{copy}}

Compare with the protected backup record and the known deletion revision or audit timestamp. A copied file can have a new modification time. The internal revision alone cannot identify a wall-clock time. Use an isolated restore and query a known marker using T7 and T12 before deciding to roll back.

Snapshot verification answers whether a file is consistent. Only a recovered state check answers whether it contains the object you need.

**Distinguish the shared endpoint from a node address**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: kubeadm.k8s.io/v1beta4
kind: ClusterConfiguration
controlPlaneEndpoint: api.lab:6443
networking:
  serviceSubnet: 10.96.0.0/12
```

</details>

Terminal help: `startexam help X9b`
