**Written checkpoint.** No cluster resources are provisioned.

Worker node `node01` now shows `Unknown`. The API server is healthy, the node lease has stopped advancing, the container runtime is healthy, and `kubelet` is inactive after boot.

### Question

Give the systemctl command to enable kubelet persistently and start it now

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X1b.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Ready is a health condition. Unschedulable is a placement decision. A stale lease is evidence of missing heartbeats. Keep those observations separate.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare two Lease renewal times and the node conditions. A stale heartbeat and a SchedulingDisabled flag have different causes. After repair verify fresh renewal and whether a new Pod can be assigned.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **leases**. Choose [Leases](https://kubernetes.io/docs/concepts/architecture/leases/), then use Ctrl+F for `Node heartbeats`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X1b.answer`

```plain
systemctl enable --now kubelet
```{{copy}}

**Restore the expected service**

```bash
alias k=kubectl
k -n kube-node-lease get lease worker01 -o yaml
ssh worker01
sudo systemctl status kubelet --no-pager
sudo journalctl -u kubelet -b -n 50
sudo systemctl enable --now kubelet
exit
k wait --for=condition=Ready node/worker01 --timeout=120s
k -n kube-node-lease get lease worker01 -o yaml
```{{copy}}

Expect a new renewTime. Verify recent Pod events. If the logs say Unauthorized, investigate the kubelet client certificate and kubeconfig credentials. Repeated service restarts cannot renew a missing identity.

Ready is a health condition. Unschedulable is a placement decision. A stale lease is evidence of missing heartbeats. Keep those observations separate.

</details>

Terminal help: startexam help X1b
