Deployment `orders` (`2` replicas) in namespace `cka-proof` has no ReplicaSet and no Pods, and new Pods across the cluster stay unscheduled.

- Diagnose the control-plane components on `controlplane` and repair their configuration (reference copies are under `/root/cka-recovery`).
- Verify Deployment `orders` reaches `2` `Ready` replicas.

Select **Check** when finished.

<details><summary>Tip</summary>

Check crictl ps -a and /var/log/pods on controlplane, then diff /etc/kubernetes/manifests against /root/cka-recovery.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

When Deployments create no ReplicaSets or new Pods stay Pending cluster-wide, inspect kube-controller-manager and kube-scheduler containers on the control plane via crictl and verify their static Pod manifests and /healthz endpoints.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **static pods**. Choose [Create static Pods](https://kubernetes.io/docs/tasks/configure-pod-container/static-pod/), then use Ctrl+F for `/etc/kubernetes/manifests`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect stopped control-plane containers and diff against /root/cka-recovery**

```bash
crictl ps -a
diff -u /root/cka-recovery/kube-controller-manager.yaml /etc/kubernetes/manifests/kube-controller-manager.yaml
diff -u /root/cka-recovery/kube-scheduler.yaml /etc/kubernetes/manifests/kube-scheduler.yaml
```{{copy}}

`kube-controller-manager.yaml` references `/etc/kubernetes/controller-manager.cfg` instead of `.conf`, and `kube-scheduler.yaml` has command `kube-schedular` instead of `kube-scheduler`.

**Expected corrected lines in the static Pod manifests**

```yaml
# kube-controller-manager.yaml
- --kubeconfig=/etc/kubernetes/controller-manager.conf
# kube-scheduler.yaml
command:
- kube-scheduler
```{{copy}}

**02   Restore the manifests atomically and verify health and Deployment rollout**

```bash
cp /root/cka-recovery/kube-controller-manager.yaml /tmp/kcm.yaml && mv /tmp/kcm.yaml /etc/kubernetes/manifests/kube-controller-manager.yaml
cp /root/cka-recovery/kube-scheduler.yaml /tmp/ksch.yaml && mv /tmp/ksch.yaml /etc/kubernetes/manifests/kube-scheduler.yaml
curl -sk https://127.0.0.1:10257/healthz
curl -sk https://127.0.0.1:10259/healthz
kubectl -n cka-proof rollout status deploy/orders --timeout=150s
```{{copy}}

</details>

Terminal help: startexam help T43
