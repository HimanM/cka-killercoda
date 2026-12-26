**Written checkpoint.** No cluster resources are provisioned.

After boot, `kubelet` cannot contact the configured `containerd` endpoint because the service is disabled. Restore the intended service and verify node readiness from the administration host.

Evidence exercise only; write your answer on this playground without changing host or storage state.
The host uses `containerd` and `kubelet` points to `unix:///run/containerd/containerd.sock`. The socket is missing and the service is inactive and disabled with no configuration error. Do not stop a working runtime.

### Question

Give the systemctl command to start the runtime now and at future boots

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/m12.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the kubelet journal for the socket it actually dials. Test the runtime at that path. A healthy daemon on another socket cannot start this kubelet’s Pods.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **container runtimes systemd**. Choose [Container Runtimes](https://kubernetes.io/docs/setup/production-environment/container-runtimes/), then use Ctrl+F for `containerd`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/m12.answer`

```plain
systemctl enable --now containerd
```{{copy}}

**12   Restore the configured runtime**

This case is evidence-only in written review. On `node01`, confirm the kubelet endpoint and intended boot configuration. If the runtime fails to start, inspect its journal.

```bash
sudo systemctl status containerd kubelet --no-pager
sudo systemctl enable --now containerd
sudo crictl --runtime-endpoint unix:///run/containerd/containerd.sock info
sudo journalctl -u kubelet -n 25 --no-pager
```{{copy}}

Back on the authorized administration host, verify the node and its Pods.

```bash
kubectl wait node/node01 --for=condition=Ready --timeout=120s
kubectl -n kube-node-lease get lease node01 -o yaml
kubectl get pods -A --field-selector spec.nodeName=node01
```{{copy}}

After the runtime is healthy kubelet may reconnect without a restart. A stale lease or NetworkPluginNotReady condition calls for a different next check.

</details>

Terminal help: startexam help m12
