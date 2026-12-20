## A25 · Choose the command for a missing phase

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A recovery checklist names phases but does not specify what to type. Match the confirmed missing output with its command. These are independent alternatives on the intended host. Never run the whole page as a sequence.

**Question**

Two arguments after kubeadm init phase to rebuild only the API manifest

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A25.answer`

Select **Check** after solving. For details run `verifyexam A25`. Read the prompt again with `cat ~/A25.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A missing kubeadm-certs Secret can be normal. Check whether certificates were uploaded and whether the distribution window expired. See A22 and A23 for registration, discovery and remaining phases.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the last intact output, such as a client file, static manifest or published configuration. Run only the phase that owns the missing artifact. Verify it before continuing to later phases.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm init phase**. Choose [kubeadm init phase](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/), then use Ctrl+F for `phase`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A25.answer`

```plain
control-plane apiserver
```{{copy}}

**01   Files and initialization**

Run as root on the correct control plane. Start with help and a reviewed input. Existing manifests, credentials and working configuration require a protected backup and a comparison before any write.

```bash
kubeadm init phase --help
kubeadm config validate --config /root/recovery.yaml
kubeadm init phase preflight --config /root/recovery.yaml
```{{copy}}

Preflight is for an intended initialization. For a confirmed missing local component, preview the exact phase. Omit --dry-run only after checking the diff. Do not replace a whole group to fix one component.

```bash
kubeadm init phase control-plane scheduler \
  --config /root/recovery.yaml --dry-run
kubeadm init phase control-plane controller-manager \
  --config /root/recovery.yaml --dry-run
kubeadm init phase kubeconfig controller-manager \
  --config /root/recovery.yaml --dry-run
kubeadm init phase kubeconfig admin --config /root/recovery.yaml --dry-run
```{{copy}}

**02   Readiness, in-cluster records and optional distribution**

The wait phase has no --config flag in v1.37. The next two write separate ConfigMaps. Pick only the missing record when the API is healthy. Compare the recovered local settings with the cluster before replacing anything.

```bash
kubeadm init phase wait-control-plane
kubeadm init phase upload-config kubeadm --config /root/recovery.yaml
kubeadm init phase upload-config kubelet --config /root/recovery.yaml
```{{copy}}

Only for a planned additional control plane, protect the short-lived key from terminal logs. A worker join needs no uploaded PKI.

```bash
kubeadm init phase upload-certs --upload-certs --config /root/recovery.yaml
```{{copy}}

**03   Verify a specific result**

```bash
kubectl -n kube-system get cm kubeadm-config kubelet-config
kubectl -n kube-system get secret kubeadm-certs
```{{copy}}

A missing kubeadm-certs Secret can be normal. Check whether certificates were uploaded and whether the distribution window expired. See A22 and A23 for registration, discovery and remaining phases.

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

Terminal help: `startexam help A25`
