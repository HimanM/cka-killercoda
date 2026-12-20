## T1 · When kubectl stops working

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

On cp1, kubectl returns “connection refused” for port 6443. Identify whether the problem is local configuration, the API process or its dependency on etcd. Preserve all data.

**Question**

Local runtime CLI for failed API containers, then API readiness endpoint

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T1.answer`

Select **Check** after solving. For details run `verifyexam T1`. Read the prompt again with `cat ~/T1.txt`. Verify runtime behavior separately.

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

Save this line in `~/T1.answer`

```plain
crictl /readyz
```{{copy}}

**Compare two clients before changing the server**

```bash
kubectl config view --minify | grep server
kubectl --request-timeout=4s get --raw='/readyz?verbose'
sudo -i
export KUBECONFIG=/etc/kubernetes/admin.conf
kubectl config view --minify | grep server
kubectl --request-timeout=4s get --raw='/readyz?verbose'
ss -lntp | grep -E ':(6443|2379|2380|10250)\b'
crictl ps -a
```{{copy}}

Observation · Next discriminating check  

Admin works · Compare endpoints and CA data. A dead load balancer may affect only the remote client.  

No 6443 listener · Read the last API container logs. If no container exists, inspect kubelet and the static Pod directory.  

Timeout · Check the resolved address, route, firewall and load balancer. A timeout alone cannot identify a crashed process.  

TLS error · Check UTC time, issuer, expiry and SAN against the host in the server URL.  

401 / 403 · Inspect the presented identity. A 403 can also be an anonymous request or an admission denial. Read the message.  

readyz fails etcd · Compare the API server’s etcd URL and client certificates with a direct etcd health check.  

**Worked finding**

The ordinary kubeconfig points at 127.0.0.1:6444. The supplied admin configuration succeeds on 6443. Back up the affected user config, correct only its named cluster’s server URL using the trusted endpoint and repeat the request as that user.

A successful /livez means the configured liveness checks passed. A successful /readyz tells you it can serve requests. Finish by repeating the original operation.

</details>

Terminal help: `startexam help T1`
