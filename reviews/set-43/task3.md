## T28 · A Ready node has an old heartbeat

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Worker w2 returned after a restart. Someone ran kubectl wait and immediately saw Ready. The kubelet journal still shows connection errors. Decide whether the node has actually resumed reporting and which service to inspect next.

**Question**

Name the Lease spec field that must keep advancing after the restart

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T28.answer`

Select **Check** after solving. For details run `verifyexam T28`. Read the prompt again with `cat ~/T28.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A Lease is a lightweight heartbeat. Its timestamp and the node’s last condition transition describe different events. A stable Ready condition can legitimately have an old transition time.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare two Lease renewal times and the node conditions. A stale heartbeat and a SchedulingDisabled flag have different causes. After repair verify fresh renewal and whether a new Pod can be assigned.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **leases**. Choose [Leases](https://kubernetes.io/docs/concepts/architecture/leases/), then use Ctrl+F for `Node heartbeats`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T28.answer`

```plain
renewTime
```{{copy}}

**01   Take two independent observations**

```bash
alias k=kubectl
k get node w2 -o wide
k -n kube-node-lease get lease w2 -o yaml
k describe node w2
k -n kube-node-lease get lease w2 -w
```{{copy}}

Watch for changes, then press Ctrl+C and read spec.renewTime again. Compare with the current UTC time and the cluster’s configured heartbeat interval. A single wait can succeed against the condition already stored in the API.

**02   Separate a stale report from a reported failure**

Evidence · Next action  

Ready, old renewTime · Inspect kubelet and its route to the API. The stored condition can precede failure detection.  

Unknown, stale lease · Check power, node connectivity, kubelet service and credentials. Avoid an immediate rejoin.  

False, advancing lease · Read the Ready message. Runtime or CNI problems can coexist with a working kubelet heartbeat.  

Ready, advancing lease · Check cordon, taints and workload placement separately. A working heartbeat cannot prove a container started.  

**03   On w2, follow the error that repeats**

```bash
date -u
sudo systemctl is-active kubelet containerd
sudo journalctl -u kubelet -b --no-pager -n 50
sudo grep 'server:' /etc/kubernetes/kubelet.conf
sudo crictl info
```{{copy}}

For a stopped runtime with the confirmed expected socket, use M9. For a client certificate error, verify time and trust before T15. Once reporting resumes, check the node and a real workload from the administration host.

```bash
alias k=kubectl
k -n kube-node-lease get lease w2 -o jsonpath='{.spec.renewTime}{"\n"}'
k get pods -A --field-selector spec.nodeName=w2 -o wide
```{{copy}}

A Lease is a lightweight heartbeat. Its timestamp and the node’s last condition transition describe different events. A stable Ready condition can legitimately have an old transition time.

</details>

Terminal help: `startexam help T28`
