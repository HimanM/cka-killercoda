**Written checkpoint.** No cluster resources are provisioned.

Worker `node01` stopped reporting after a reboot while other nodes remain `Ready`.
- Determine whether the fault is a stopped `kubelet`, an inactive container runtime, or node networking, and recover `node01` without resetting it.

### Question

Namespace of the node heartbeat and advancing field within Lease spec

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/T8.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare two Lease renewal times and the node conditions. A stale heartbeat and a SchedulingDisabled flag have different causes. After repair verify fresh renewal and whether a new Pod can be assigned.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **leases**. Choose [Leases](https://kubernetes.io/docs/concepts/architecture/leases/), then use Ctrl+F for `Node heartbeats`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T8.answer`

```plain
kube-node-lease renewTime
```{{copy}}

**Start from the working API**

```bash
kubectl describe node node01
kubectl -n kube-node-lease get lease node01 -o yaml
kubectl get pods -A --field-selector spec.nodeName=node01 -o wide
```{{copy}}

Ready=Unknown with an old lease suggests the node stopped reporting. Ready=False with a fresh lease means kubelet can still describe a problem. Record the condition message. Connect to node01 from controlplane for the next checks.

```bash
sudo -i
systemctl is-active kubelet containerd
journalctl -u kubelet -b --no-pager -n 80
crictl --runtime-endpoint unix:///run/containerd/containerd.sock info
swapon --show
df -h
df -i
```{{copy}}

Evidence · Repair for this finding  

Socket absent · Read containerd logs. Correct its configuration or start the intended runtime. Verify the socket against kubelet flags.  

NetworkPluginNotReady · Check CNI configuration, binaries and the node agent. Compare a working node with the same role.  

Swap rejected · If the lab requires swap off and memory allows, use swapoff -a and correct the specific boot entry.  

Unauthorized · Inspect kubelet.conf, its referenced client certificate and clock. Check pending CSRs before considering rejoin.  

**Worked result**

This node had a disabled containerd service and the configured socket did not exist. Start it with systemctl enable --now containerd if it is meant to start at boot. Confirm crictl info succeeds and check the node from the administration host.

```bash
kubectl wait node/node01 --for=condition=Ready --timeout=120s
kubectl get pods -A --field-selector spec.nodeName=node01
```{{copy}}

A node can be Ready and still be cordoned. Check spec.unschedulable and the maintenance plan before changing its scheduling state.

</details>

Terminal help: startexam help T8
