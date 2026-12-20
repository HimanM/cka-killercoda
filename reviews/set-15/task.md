## J11 · Applications cannot resolve names

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Clients cannot resolve kubernetes.default.svc.cluster.local. A direct connection to the API address succeeds. Use the observations below to plan your investigation.

**Question**

The server sends an unanswered request back to itself. Name the plugin that detects this and the stanza controlling upstream destinations.

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J11.answer`

Select **Check** after solving. For details run `verifyexam J11`. Read the prompt again with `cat ~/J11.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the previous container log before restarting. Trace the upstream resolver back to its destination. If forwarded queries return to the same listener, correct the upstream path and confirm stable restarts and fresh lookups.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **customizing DNS service**. Choose [Customizing DNS Service](https://kubernetes.io/docs/tasks/administer-cluster/dns-custom-nameservers/), then use Ctrl+F for `forward`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J11.answer`

```plain
loop forward
```{{copy}}

**Identify the process that detected the loop**

```bash
alias k=kubectl
k -n kube-system get pod -l k8s-app=kube-dns -o wide
k -n kube-system logs coredns-abcde --previous --tail=50
k -n kube-system get cm coredns -o yaml
k -n kube-system get deploy coredns -o yaml | grep dnsPolicy
```{{copy}}

Replace the Pod name. In this case the Corefile forwards unknown names to /etc/resolv.conf and the DNS Pod uses Default. Inspect how the kubelet on that worker populated its resolver file.

```bash
ssh w2
readlink -f /etc/resolv.conf
cat /etc/resolv.conf
cat /run/systemd/resolve/resolv.conf
sudo grep -i resolvConf /var/lib/kubelet/config.yaml
systemctl cat kubelet
```{{copy}}

**Worked repair for this host**

The stub contains 127.0.0.53. Inside this Pod it points back into the Pod network namespace. The second file contains verified upstream resolver addresses. Back up the active kubelet config and set its top-level field to that file when the lab permits node repair.

**kubelet configuration field**

```yaml
resolvConf: /run/systemd/resolve/resolv.conf
```{{copy}}

Restart the affected kubelet after review. Confirm it is active, then recreate affected DNS Pods through their controller one at a time with available capacity. Existing Pods may retain their old resolver settings.

```bash
sudo systemctl restart kubelet
sudo systemctl is-active kubelet
exit
kubectl -n kube-system rollout status deploy/coredns
```{{copy}}

Check that the new Pod has no loop errors and that internal and approved external queries both work. Removing the loop detector hides the failure. A public resolver can also break private domains.

</details>

Terminal help: `startexam help J11`
