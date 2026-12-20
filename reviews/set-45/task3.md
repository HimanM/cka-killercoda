## X1b · A worker stops accepting Pods

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   The node now shows Unknown. The API is healthy. The lease has stopped advancing and the worker’s runtime is healthy. On w2, kubelet is inactive after boot.

**Question**

Give the systemctl command to enable kubelet persistently and start it now

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X1b.answer`

Select **Check** after solving. For details run `verifyexam X1b`. Read the prompt again with `cat ~/X1b.txt`. Verify runtime behavior separately.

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

**Answer B   Restore the expected service**

```bash
alias k=kubectl
k -n kube-node-lease get lease w2 -o yaml
ssh w2
sudo systemctl status kubelet --no-pager
sudo journalctl -u kubelet -b -n 50
sudo systemctl enable --now kubelet
exit
k wait --for=condition=Ready node/w2 --timeout=120s
k -n kube-node-lease get lease w2 -o yaml
```{{copy}}

Expect a new renewTime. Verify recent Pod events. If the logs say Unauthorized, investigate credentials in T15. Repeated service restarts cannot renew a missing identity.

Ready is a health condition. Unschedulable is a placement decision. A stale lease is evidence of missing heartbeats. Keep those observations separate.

</details>

Terminal help: `startexam help X1b`
