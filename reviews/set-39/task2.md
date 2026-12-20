## T3 · A static Pod never starts

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

No API container appears in crictl ps -a. An operator moved files while editing the manifest. Recover the API server using the supplied original kubeadm configuration if needed.

**Question**

Kubelet config field controlling its watched static manifest directory

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T3.answer`

Select **Check** after solving. For details run `verifyexam T3`. Read the prompt again with `cat ~/T3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

When the API is unavailable, inspect local containers including exited attempts. Read the newest failed API log and compare the named endpoint or file with the static manifest. A missing container points earlier to kubelet or the manifest directory.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **crictl**. Choose [Debugging Kubernetes nodes with crictl](https://kubernetes.io/docs/tasks/debug/debug-cluster/crictl/), then use Ctrl+F for `crictl logs`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T3.answer`

```plain
staticPodPath
```{{copy}}

**Find the reader of the file**

```bash
sudo -i
systemctl status kubelet containerd --no-pager
systemctl cat kubelet
journalctl -u kubelet -b -n 100 --no-pager
grep staticPodPath /var/lib/kubelet/config.yaml
ls -la /etc/kubernetes/manifests
crictl info
```{{copy}}

If crictl cannot connect, first confirm its configured runtime endpoint against kubelet’s endpoint. If kubelet reports a YAML parse error, repair that file. A missing manifest has no container log. Check mounted host files for “no such file” errors before regenerating anything.

**Recover just the missing manifest**

For this case the node address, certificate paths, extra arguments and service CIDR match the saved configuration. Prefer an intact copy of the original manifest. Use the phase below only when that copy is unavailable and the manifest really is missing.

```bash
kubeadm config validate --config /root/original.yaml
kubeadm init phase control-plane apiserver \
  --config /root/original.yaml --dry-run
kubeadm init phase control-plane apiserver --config /root/original.yaml
crictl ps -a --name kube-apiserver
kubectl --kubeconfig=/etc/kubernetes/admin.conf get --raw=/readyz
```{{copy}}

Validation checks the configuration format. A successful parse cannot recover omitted SANs, admission plugins, encryption configuration or audit mounts. Compare the generated flags against the original cluster settings.

Deleting a mirror Pod cannot repair the static Pod definition. Keep kubelet running for manifest-based recovery. A full kubeadm reset can remove local state you still need.

</details>

Terminal help: `startexam help T3`
