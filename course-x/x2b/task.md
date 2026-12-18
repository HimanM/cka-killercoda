## X2b · API refusal or storage failure?

B   The API now listens. The only failing readiness check names etcd. The storage process is healthy and a recent edit changed --etcd-servers to the peer port 2380.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the default etcd client and peer port numbers in order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X2b.answer`

Select **Check** after solving. For details run `verifyexam X2b`. Read the prompt again with `cat ~/X2b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

2380 is normally peer traffic. A healthy store behind a wrong URL needs a client correction. Restoring an older database would lose writes.

</details>

<details><summary>Solution and commands</summary>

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
