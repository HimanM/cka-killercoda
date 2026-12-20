## A23 · Finish configuration, discovery and add-ons

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The recovered API now accepts writes. Determine which remaining phases are missing. Work from a root shell with the intended administrative kubeconfig. Restore any required snapshot first so it cannot roll back newly repaired objects.

**Question**

Phase for bootstrap discovery tokens and phase group for DNS and proxy

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A23.answer`

Select **Check** after solving. For details run `verifyexam A23`. Read the prompt again with `cat ~/A23.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Validate a new join, scheduling, application logs, Pod-to-Pod traffic and a DNS lookup. A successful init phase establishes only that phase’s result.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the last intact output, such as a client file, static manifest or published configuration. Run only the phase that owns the missing artifact. Verify it before continuing to later phases.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm init phase**. Choose [kubeadm init phase](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/), then use Ctrl+F for `phase`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A23.answer`

```plain
bootstrap-token addon
```{{copy}}

**01   Compare the stored configuration**

```bash
kubectl -n kube-system get cm kubeadm-config kubelet-config
kubectl -n kube-public get cm cluster-info
kubectl get csr
kubectl -n kube-system get deploy,ds,svc
```{{copy}}

Use upload-config kubeadm or upload-config kubelet only for an absent or confirmed incorrect object with reviewed input. The separate upload-certs phase is optional for secure control-plane joining. Keep its decryption key and bootstrap tokens private.

**02   Resume discovery and rotation independently**

```bash
kubeadm init phase bootstrap-token --config /root/recovery.yaml
kubectl -n kube-public get role,rolebinding
kubectl get csr
```{{copy}}

Run the first command only for the missing discovery setup in A15. Verify the precise anonymous read only if that discovery model is intended. For client rotation, verify the current signed PEM with A22 and check rotateCertificates first.

```bash
kubeadm init phase kubelet-finalize all --config /root/recovery.yaml
grep -E 'client-certificate:|client-key:' /etc/kubernetes/kubelet.conf
```{{copy}}

This changes the active kubelet client references. A pending, expired or mismatched client is a reason to stop and diagnose the CSR and signer.

**03   Reconcile only missing, intended add-ons**

```bash
kubeadm init phase addon coredns --config /root/recovery.yaml
kubectl -n kube-system rollout status deploy/coredns
```{{copy}}

For a standard missing proxy use kubeadm init phase addon kube-proxy with the same config. Skip it in an intentional replacement design. Check the DaemonSet. show-join-command displays instructions. A fresh kubeadm token create --print-join-command supplies a live bootstrap token.

Validate a new join, scheduling, application logs, Pod-to-Pod traffic and a DNS lookup. A successful init phase establishes only that phase’s result.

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

Terminal help: `startexam help A23`
