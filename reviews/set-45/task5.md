## X2b · API refusal or storage failure?

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   The API now listens. The only failing readiness check names etcd. The storage process is healthy and a recent edit changed --etcd-servers to the peer port 2380.

**Question**

Give the default etcd client and peer port numbers in order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X2b.answer`

Select **Check** after solving. For details run `verifyexam X2b`. Read the prompt again with `cat ~/X2b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

2380 is normally peer traffic. A healthy store behind a wrong URL needs a client correction. Restoring an older database would lose writes.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

When the API is unavailable, inspect local containers including exited attempts. Read the newest failed API log and compare the named endpoint or file with the static manifest. A missing container points earlier to kubelet or the manifest directory.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **crictl**. Choose [Debugging Kubernetes nodes with crictl](https://kubernetes.io/docs/tasks/debug/debug-cluster/crictl/), then use Ctrl+F for `crictl logs`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X2b.answer`

```plain
2379 2380
```{{copy}}

**Answer B   Correct the client URL**

```bash
grep -- '--etcd-servers' /etc/kubernetes/manifests/kube-apiserver.yaml
grep -- '--listen-client-urls' /etc/kubernetes/manifests/etcd.yaml
```{{copy}}

Use the advertised, certificate-valid client endpoint, typically https://127.0.0.1:2379 in this stacked lab. Correct the manifest following the same backup procedure. Check readyz and read a known ConfigMap.

2380 is normally peer traffic. A healthy store behind a wrong URL needs a client correction. Restoring an older database would lose writes.

</details>

Terminal help: `startexam help X2b`
