## A20 · Resume bootstrap through the first API response

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A single-control-plane lab stopped partway through init. You have a validated /root/recovery.yaml and a protected copy of the host. Find the first missing output. The commands below are alternatives selected by evidence.

**Question**

After kubeadm init phase, name the phase that waits for the control plane

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A20.answer`

Select **Check** after solving. For details run `verifyexam A20`. Read the prompt again with `cat ~/A20.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A running kubelet can immediately start any manifest written into its watched path. Keep API writers held during an offline restore.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the last intact output, such as a client file, static manifest or published configuration. Run only the phase that owns the missing artifact. Verify it before continuing to later phases.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm init phase**. Choose [kubeadm init phase](https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/), then use Ctrl+F for `phase`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A20.answer`

```plain
wait-control-plane
```{{copy}}

**01   Preflight and images**

```bash
kubeadm init phase preflight --help
kubeadm config images list --config /root/recovery.yaml
crictl images
ss -lntp
```{{copy}}

Use the preflight phase for an intended new build. On an existing host, occupied ports and surviving files can belong to the correct cluster. Resolve an unavailable image or runtime first. Pull missing approved images with kubeadm config images pull --config /root/recovery.yaml when appropriate.

**02   Trust and client identities**

Check that the existing cluster CA, front proxy CA, etcd CA and service-account signing material agree with the retained configuration. See A21 for generating an individual missing kubeconfig. Do not generate a replacement root during ordinary leaf recovery.

**03   Storage and static manifests**

```bash
kubeadm init phase etcd local --config /root/recovery.yaml --dry-run
kubeadm init phase control-plane apiserver \
  --config /root/recovery.yaml --dry-run
```{{copy}}

A dry run previews the desired definition. Verify dataDir, original peer and client URLs, certificates and host mounts. For an external store skip local etcd. With lost data use T4-T6 before permitting writers. Regenerate only the confirmed missing file by repeating its phase without --dry-run.

**04   Start the reader and wait**

```bash
systemctl status kubelet
crictl ps -a
kubectl --kubeconfig=/etc/kubernetes/admin.conf get --raw='/readyz?verbose'
```{{copy}}

If local kubelet files were lost, review the node and kubelet documents before kubeadm init phase kubelet-start --config /root/recovery.yaml. This writes settings and restarts kubelet. wait-control-plane waits for health. Inspect exited containers if it times out.

A running kubelet can immediately start any manifest written into its watched path. Keep API writers held during an offline restore.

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

Terminal help: `startexam help A20`
