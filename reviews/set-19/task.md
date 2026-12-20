## L7a · Read the host before changing the node

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 11   /   A worker stops updating its lease after a reboot. The runtime is active but kubelet is failed.

**Question**

Give the systemd service and the Lease spec field used to confirm recovery

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L7a.answer`

Select **Check** after solving. For details run `verifyexam L7a`. Read the prompt again with `cat ~/L7a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L7a.answer`

```plain
kubelet renewTime
```{{copy}}

```bash
alias k=kubectl
k -n kube-node-lease get lease w2 -o yaml
sudo systemctl status kubelet
sudo journalctl -u kubelet -b -n 60 --no-pager
```{{copy}}

Run host commands on w2. If the journal names a malformed kubelet setting, restore its known-good value in the active configuration. Start kubelet and verify both a fresh renewTime and Ready=True. Avoid rejoining a node with intact identity.

</details>

Terminal help: `startexam help L7a`
