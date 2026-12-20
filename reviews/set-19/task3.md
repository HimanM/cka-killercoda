## L8a · Static files and a silent scheduler

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 12   /   The API mirror Pod disappeared. No running API container appears locally. Determine which manifest kubelet watches.

**Question**

Name the kubelet configuration field governing the watched directory

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L8a.answer`

Select **Check** after solving. For details run `verifyexam L8a`. Read the prompt again with `cat ~/L8a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L8a.answer`

```plain
staticPodPath
```{{copy}}

```bash
sudo grep staticPodPath /var/lib/kubelet/config.yaml
sudo ls -la /etc/kubernetes/manifests
sudo journalctl -u kubelet -n 50 --no-pager
```{{copy}}

Confirm the active kubelet config path. If a manifest disappeared after an edit, compare the protected copy against the expected address, trust paths and mounts. Restore only the missing file. Observe local containers before waiting for the mirror Pod.

</details>

Terminal help: `startexam help L8a`
