## T8 · Isolate a NotReady worker

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Node w2 stopped reporting after a reboot. Other nodes are Ready. Determine whether the problem is a stopped kubelet, a dead runtime or networking. Recover w2 without resetting it.

**Question**

Namespace of the node heartbeat and advancing field within Lease spec

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T8.answer`

Select **Check** after solving. For details run `verifyexam T8`. Read the prompt again with `cat ~/T8.txt`. Verify runtime behavior separately.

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
kubectl describe node w2
kubectl -n kube-node-lease get lease w2 -o yaml
kubectl get pods -A --field-selector spec.nodeName=w2 -o wide
```{{copy}}

Ready=Unknown with an old lease suggests the node stopped reporting. Ready=False with a fresh lease means kubelet can still describe a problem. Record the condition message. Connect to w2 from base for the next checks.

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
kubectl wait node/w2 --for=condition=Ready --timeout=120s
kubectl get pods -A --field-selector spec.nodeName=w2
```{{copy}}

A node can be Ready and still be cordoned. Check spec.unschedulable and the maintenance plan before changing its scheduling state.

</details>

Terminal help: `startexam help T8`
