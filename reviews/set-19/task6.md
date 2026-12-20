## L9b · The API points at the wrong database

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 40   /   The control plane moved. The API still calls the previous external etcd address. Preserve all member data.

**Question**

Name the API server argument that controls the datastore URLs

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L9b.answer`

Select **Check** after solving. For details run `verifyexam L9b`. Read the prompt again with `cat ~/L9b.txt`. Verify runtime behavior separately.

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

Save this line in `~/L9b.answer`

```plain
--etcd-servers
```{{copy}}

```bash
sudo crictl ps -a --name kube-apiserver
sudo grep -- --etcd-servers /etc/kubernetes/manifests/kube-apiserver.yaml
sudo ss -lntp
```{{copy}}

Obtain the authoritative client URLs from the external cluster owner. Test TLS health against the intended client port before editing the backed-up API manifest. Preserve CA and client flags. Verify readyz and a known object. Update the maintained configuration too.

Changing an API client address is distinct from changing the peer URLs of a voting etcd member.

</details>

Terminal help: `startexam help L9b`
