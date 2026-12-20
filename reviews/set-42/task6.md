## T25 · The API replies while storage is down

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A version request succeeds on cp1. Another administrator reports a failing API health check. Decide whether to edit the client configuration, restart the API server or investigate its storage connection. You have administrator access.

**Question**

Which dependency should be investigated if /version works but readyz reports etcd failed?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T25.answer`

Select **Check** after solving. For details run `verifyexam T25`. Read the prompt again with `cat ~/T25.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A failed etcd check describes what the API experienced. Network loss, bad client credentials and a stopped store can produce similar symptoms. Keep the database intact while you identify the cause.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare a version reply with verbose readiness. The former proves a listener answered. A storage failure on readyz directs the investigation to local etcd, its manifest and the original data path.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `control plane nodes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T25.answer`

```plain
etcd
```{{copy}}

**01   Keep the context and endpoint fixed**

```bash
alias k=kubectl
k config current-context
k config view --minify -o jsonpath='{.clusters[0].cluster.server}{"\n"}'
k --request-timeout=9s get --raw=/version
k --request-timeout=9s get --raw=/livez
k --request-timeout=9s get --raw='/readyz?verbose'
k --request-timeout=9s get --raw=/readyz/etcd
```{{copy}}

A load balancer can send separate requests to different servers. In an HA cluster, confirm the affected member using its approved endpoint and a trusted certificate for that address.

**02   Compare the evidence from an isolated v1.37.0 API**

Request · Observed during a single-member storage outage  

/version · HTTP 200. The API process could answer a version query.  

/livez · The response listed a failed etcd check. The API process was still listening.  

/readyz?verbose · Both etcd and etcd-readiness failed. Other startup checks still reported success.  

/readyz/etcd · HTTP 500. The storage read exceeded its deadline.  

**03   Follow the failed dependency**

```bash
sudo crictl ps -a --name etcd
sudo crictl ps -a --name kube-apiserver
sudo grep -- '--etcd-' /etc/kubernetes/manifests/kube-apiserver.yaml
```{{copy}}

Check the configured endpoint from the control plane with T4 and compare TLS settings in T19. Read logs for connection refusal, expiry or disk errors. Recover the failed service using the intact store when possible. Repeat full readiness and the original operation.

A failed etcd check describes what the API experienced. Network loss, bad client credentials and a stopped store can produce similar symptoms. Keep the database intact while you identify the cause.

</details>

Terminal help: `startexam help T25`
