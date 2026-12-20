## A16 · Resume init from a known checkpoint

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

An interrupted kubeadm initialization left a healthy local etcd and static API Pod. Determine how far initialization reached. A second host has lost its CA keys and all etcd data. Explain why the two cases need different decisions.

**Question**

Endpoint for API readiness, then the ConfigMap confirming cluster config upload

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A16.answer`

Select **Check** after solving. For details run `verifyexam A16`. Read the prompt again with `cat ~/A16.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A missing ConfigMap after an interrupted installation can justify a reviewed upload-config subphase. A missing original CA calls for a recovery decision before any certificate generation.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the last intact output, such as a client file, static manifest or published configuration. Run only the phase that owns the missing artifact. Verify it before continuing to later phases.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm init phase**. Choose [kubeadm init phase](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/), then use Ctrl+F for `phase`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A16.answer`

```plain
/readyz kubeadm-config
```{{copy}}

**Inspect before resuming**

```bash
sudo -i
kubeadm init --help | head -48
crictl ps -a
export KUBECONFIG=/etc/kubernetes/admin.conf
kubectl get --raw='/readyz?verbose'
kubectl -n kube-system get cm kubeadm-config kubelet-config
kubectl get nodes --show-labels
kubectl -n kube-public get cm cluster-info
kubectl -n kube-system get deploy,ds
```{{copy}}

Phase or checkpoint · Evidence to compare with the intended setup  

preflight through certs · Host prerequisites pass. Original CA and component identities match the configuration and endpoints.  

kubeconfig through control-plane · Expected clients, etcd manifest and component manifests exist. A12 shows how to replace one missing file.  

kubelet-start and wait-control-plane · Kubelet reads the right config, runtime is healthy and readiness checks succeed.  

upload-config and upload-certs · Required ConfigMaps exist. Shared certificate upload is optional and sensitive.  

mark-control-plane and bootstrap-token · Expected labels and taint are present. Verify discovery through A15.  

kubelet-finalize · Inspect the client certificate symlink and rotating kubeconfig before touching credentials. See T15.  

addon and show-join-command · Verify CoreDNS and the intended Service routing design. Regenerate a short-lived join command if needed.  

**Second host   Recover identity first**

Find trusted off-host copies and any surviving control-plane peers. Recover original keys, encryption settings and a verified database together. Without a surviving store or usable snapshot, previous API objects cannot be reconstructed by init. A fresh build creates a new cluster and requires an explicit rebuild plan.

A missing ConfigMap after an interrupted installation can justify a reviewed upload-config subphase. A missing original CA calls for a recovery decision before any certificate generation.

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

Terminal help: `startexam help A16`
