Using cluster context `kind-exam` (environment file `~/fault/env`), upgrade control-plane node `exam-control-plane` from `v1.37.0` to `v1.37.1` using the binaries `kubeadm.next`, `kubelet.next`, and `kubectl.next` under `/root` inside that node. Keep `exam-worker` at `v1.37.0`, and ensure both nodes are `Ready` and schedulable.

Select **Check** when finished.

<details><summary>Tip</summary>

The node is a Docker container. Only install binaries inside exam-control-plane. Use a fresh lab with enough time for image pulls.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Patch the control plane first. The server version, node agent version and client version describe different processes. Verify each and preserve cluster identity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **upgrading kubeadm clusters**. Choose [Upgrading kubeadm clusters](https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/), then use Ctrl+F for `kubeadm upgrade apply`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Confirm the target on the host**

```bash
source ~/fault/env
kubectl config current-context
kubectl get nodes
docker exec -it exam-control-plane bash
```{{copy}}

Stop unless the context is kind-exam and both nodes are Ready. The following commands run inside the control-plane container. In a real maintenance window, verify a restorable backup before changing the cluster. This drill uses a disposable nested cluster.

**02   Upgrade kubeadm and review its plan**

```bash
export KUBECONFIG=/etc/kubernetes/admin.conf
command -v kubeadm kubelet kubectl
ls -l /root/*.next
install -m 755 /root/kubeadm.next /usr/bin/kubeadm
kubeadm version -o short
kubeadm upgrade plan v1.37.1
kubeadm upgrade apply v1.37.1 \
  --ignore-preflight-errors=SystemVerification
```{{copy}}

Only in this disposable kind node, the host kernel configuration can be invisible. The flag permits that specific preflight check to warn. On a real host, omit the flag and investigate failures. Use the paths printed by command -v. Confirm the target, then wait for kubeadm to update the static Pods.

**03   Drain before restarting the node agent**

```bash
kubectl drain exam-control-plane --ignore-daemonsets \
  --delete-emptydir-data --force
systemctl stop kubelet
install -m 755 /root/kubelet.next /usr/bin/kubelet
install -m 755 /root/kubectl.next /usr/bin/kubectl
systemctl daemon-reload
systemctl start kubelet
systemctl is-active kubelet
```{{copy}}

The disposable probe can be removed if it blocks drain. Inspect the reported Pod first. The emptyDir flag permits local scratch data to be discarded only in this training cluster. A worker can continue serving eligible applications while the control plane is cordoned.

**04   Verify from the node, then return to the host**

```bash
kubectl wait node/exam-control-plane --for=condition=Ready \
  --timeout=180s
kubectl uncordon exam-control-plane
kubectl version
kubectl get nodes
kubectl get --raw=/readyz
exit
kubectl get nodes
```{{copy}}

The client inside the node and the server should show v1.37.1. The host’s separate kubectl binary can still show v1.37.0. Check the control-plane kubelet version in the node list. Do not upgrade the worker in this task.

**Version after restart**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
status:
  nodeInfo:
    kubeletVersion: v1.37.1
```

</details>

Terminal help: startexam help A35
