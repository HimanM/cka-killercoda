Worker node `node01` is `NotReady` after a host configuration change, and Pod `waiting` in namespace `cka-proof` cannot start.

- Connect to `node01` over SSH, diagnose the host service, and restore `kubelet`.
- Verify `node01` returns to `Ready` and Pod `waiting` runs `Ready` on `node01`.

Select **Check** when finished.

<details><summary>Tip</summary>

SSH to node01 and inspect systemctl status kubelet, journalctl -u kubelet, and the systemd drop-in under kubelet.service.d.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

When a node becomes NotReady and Pods stay Pending, inspect kubelet service status, systemd unit drop-in files, and journal logs on that host to verify the flags and configuration paths passed to the kubelet binary.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm kubelet systemd**. Choose [Configuring each kubelet in your cluster using kubeadm](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/kubelet-integration/), then use Ctrl+F for `10-kubeadm.conf`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Diagnose kubelet on node01 via SSH**

```bash
ssh node01 'systemctl status kubelet --no-pager; journalctl -u kubelet -n 25 --no-pager'
ssh node01 'systemctl cat kubelet'
```{{copy}}

The kubelet systemd drop-in (`10-kubeadm.conf`) points `--config` to `/var/lib/kubelet/config.yml` instead of `/var/lib/kubelet/config.yaml`.

**Relevant kubelet configuration reference**

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
```{{copy}}

**02   Restore the drop-in path, reload systemd, and verify node01 and waiting**

```bash
ssh node01 'sed -i "s|--config=/var/lib/kubelet/config.yml|--config=/var/lib/kubelet/config.yaml|g" /etc/systemd/system/kubelet.service.d/10-kubeadm.conf /usr/lib/systemd/system/kubelet.service.d/10-kubeadm.conf 2>/dev/null; systemctl daemon-reload && systemctl restart kubelet'
kubectl wait node/node01 --for=condition=Ready --timeout=120s
kubectl -n cka-proof wait pod/waiting --for=condition=Ready --timeout=120s
kubectl get nodes
```{{copy}}

</details>

Terminal help: startexam help T42
