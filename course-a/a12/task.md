## A12 · Choose the narrowest kubeadm phase

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A host still has its original CA, etcd data and confirmed configuration. Only kube-controller-manager.yaml is absent. Restore that manifest and explain which other phases could be dangerous here.

**Question**

After kubeadm init phase, which two words regenerate only the controller manager?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A12.answer`

Select **Check** after solving. For details run `verifyexam A12`. Read the prompt again with `cat ~/A12.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run kubeadm init phase --help on the installed version. Regenerating every phase can overwrite a working custom manifest or reintroduce an intentionally absent component.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the last intact output, such as a client file, static manifest or published configuration. Run only the phase that owns the missing artifact. Verify it before continuing to later phases.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm init phase**. Choose [kubeadm init phase](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/), then use Ctrl+F for `phase`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A12.answer`

```plain
control-plane controller-manager
```{{copy}}

**Verify that the file is actually missing**

```bash
sudo -i
kubeadm config validate --config /root/original.yaml
ls -l /etc/kubernetes/manifests
ls -l /etc/kubernetes/controller-manager.conf
kubeadm init phase control-plane controller-manager \
  --config /root/original.yaml --dry-run
```{{copy}}

After reviewing the output and backing up the original directory, invoke the same phase without --dry-run. Check the local container before expecting the API mirror object to update.

```bash
kubeadm init phase control-plane controller-manager --config /root/original.yaml
crictl ps -a --name kube-controller-manager
export KUBECONFIG=/etc/kubernetes/admin.conf
kubectl -n kube-system get lease kube-controller-manager -o yaml
```{{copy}}

**What the other phases change**

Phase family · Artifact or operation  

certs · Creates certificates and keys. Preserve original trust roots and CA material.  

kubeconfig · Creates client configuration for the chosen component. An intact client file needs no replacement.  

etcd local · Produces the local etcd static manifest. It cannot recover missing key-value data.  

kubelet-start · Writes kubelet settings and starts or restarts the service. Inspect node-specific flags first.  

upload-config · Publishes configuration to ConfigMaps using the API. It does not extract the previous configuration.  

kubelet-finalize · Updates kubelet credentials after TLS bootstrap. Verify the rotating PEM already exists.  

addon · Installs selected add-ons. Confirm the networking design before enabling kube-proxy.  

Run kubeadm init phase --help on the installed version. Regenerating every phase can overwrite a working custom manifest or reintroduce an intentionally absent component.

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

Terminal help: `startexam help A12`
