## L7b · Read the host before changing the node

Native two-node lab. Worker w2 is node01. Use ssh node01. Restore the original worker, a renewing lease and cka-proof/waiting. Keep the worker registration and data intact.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam L7b`. Read the prompt again with `cat ~/L7b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the lease and inspect both worker services before choosing one.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the kubelet journal for the socket it actually dials. Test the runtime at that path. A healthy daemon on another socket cannot start this kubelet’s Pods.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **container runtimes systemd**. Choose [Container Runtimes](https://kubernetes.io/docs/setup/production-environment/container-runtimes/), then use Ctrl+F for `containerd`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl get nodes
kubectl -n kube-node-lease get lease node01 -o yaml
ssh node01
systemctl is-active kubelet containerd
journalctl -u kubelet -n 12 --no-pager
systemctl start containerd
exit
kubectl wait node/node01 --for=condition=Ready --timeout=120s
kubectl -n kube-node-lease get lease node01 -o yaml
kubectl -n cka-proof get pod waiting -o wide
```{{copy}}

Compare renewTime before and after. A cached Ready condition alone is weak evidence. Allow the worker time to pull the test image.

**Compare the kubelet runtime socket and cgroup driver**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
kind: KubeletConfiguration
apiVersion: kubelet.config.k8s.io/v1beta1
containerRuntimeEndpoint: unix:///run/containerd/containerd.sock
cgroupDriver: systemd
```

</details>

Terminal help: `startexam help L7b`
