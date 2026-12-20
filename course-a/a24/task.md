## A24 · Recovery when the original trust is lost

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

You have a data snapshot. The control-plane disk is gone. Decide what can be restored before generating certificates or starting a replacement host.

**Question**

Can the snapshot alone recover the original CA private key? Give yes/no and the standard key filename

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A24.answer`

Select **Check** after solving. For details run `verifyexam A24`. Read the prompt again with `cat ~/A24.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A new kubeadm init against existing state can make recovery harder. For a surviving HA quorum use member repair in T13. A fresh lab rebuild is a separate decision from restoring the original cluster.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inventory manifests, service flags, CA files and the datastore separately. A snapshot recovers API objects but cannot recreate host-only signing keys. Confirm which trust material survives before rebuilding.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `control plane nodes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A24.answer`

```plain
no ca.key
```{{copy}}

**01   Inventory the three kinds of state**

State · Required evidence  

Kubernetes API data · The snapshot revision and integrity, original topology, encryption configuration and any external KMS access. Encrypted records can remain unreadable without the original encryption keys.  

Host identity · Original CA and signer material, manifests, kubeconfigs, service-account keys, front proxy trust, runtime and kubelet settings. Search surviving hosts and protected offline backups.  

Workload data · Volume snapshots or other application backups. Restoring a PV object only recovers its descriptor.  

**02   If the original trust chain survives**

With relevant writers stopped, recover matched host files and verify identity, addresses, versions and mounts. Preserve a healthy data directory. If the database is lost, restore T5 before enabling the API. Start the runtime and kubelet, confirm etcd, restore the API, then return controllers and scheduling. Prove the expected marker and a new write.

**03   If the original signing keys are irrecoverable**

A new CA creates a new trust relationship. For a disposable rebuild, preserve the old state and use a reviewed fresh configuration. Plan reissuing clients and component credentials, worker bootstrap, discovery CA and signed tokens. Review root CA ConfigMaps, webhook CA bundles, aggregated API trust, external clients and service-account tokens. Existing keys or data dependencies can prevent a full recovery.

```bash
kubectl get --raw='/readyz?verbose'
kubectl -n kube-public get cm cluster-info
kubectl get apiservice
kubectl get nodes -o wide
kubectl get pods -A
```{{copy}}

A new kubeadm init against existing state can make recovery harder. For a surviving HA quorum use member repair in T13. A fresh lab rebuild is a separate decision from restoring the original cluster.

**Trace the API certificate to its mounted files**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
command:
  - kube-apiserver
  - --tls-cert-file=/etc/kubernetes/pki/apiserver.crt
  - --tls-private-key-file=/etc/kubernetes/pki/apiserver.key
  - --client-ca-file=/etc/kubernetes/pki/ca.crt
```

</details>

Terminal help: `startexam help A24`
