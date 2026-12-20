## T11 · An API that answers but cannot serve

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A client reaches port 6443. kubectl returns InternalError for /readyz. The first two lines say ping and log are OK. Is this an authorization failure, a dead endpoint or an unhealthy dependency?

**Question**

Full verbose API readiness path including query string

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T11.answer`

Select **Check** after solving. For details run `verifyexam T11`. Read the prompt again with `cat ~/T11.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

An HTTP 500 can include “reason withheld.” Consult the API container log and authenticated etcd health check. Excluding a failed check from a diagnostic URL never repairs the dependency.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare a version reply with verbose readiness. The former proves a listener answered. A storage failure on readyz directs the investigation to local etcd, its manifest and the original data path.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `control plane nodes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T11.answer`

```plain
/readyz?verbose
```{{copy}}

**Reproduce the observation**

```bash
kubectl --request-timeout=10s get --raw='/readyz?verbose'
kubectl --request-timeout=10s get --raw='/livez?verbose'
```{{copy}}

In a disposable v1.37.0 API server, stopping its single etcd member produced the following abbreviated readiness output. This is a response excerpt.

**response excerpt**

```plain
[+]ping ok
[+]log ok
[-]etcd failed: reason withheld
[-]etcd-readiness failed: reason withheld
[+]informer-sync ok
```{{copy}}

**Work backward from the failed check**

The HTTPS exchange succeeded. The API process was able to return an error. The livez response also reported a failed etcd check in this experiment. Treat the detailed checks as evidence. A TCP listener by itself cannot establish API health.

```bash
sudo crictl ps -a --name kube-apiserver
sudo crictl ps -a --name etcd
sudo ss -lntp | grep -E ':(6443|2379|2380)\b'
sudo grep -E -- '--etcd-' /etc/kubernetes/manifests/kube-apiserver.yaml
```{{copy}}

**Worked decision**

The API log recorded failed connections to the configured loopback etcd address. If the member simply stopped, recover its original process and data first. For a wrong URL or a bad certificate, fix the client configuration. Use a snapshot only if the state itself needs recovery.

An HTTP 500 can include “reason withheld.” Consult the API container log and authenticated etcd health check. Excluding a failed check from a diagnostic URL never repairs the dependency.

</details>

Terminal help: `startexam help T11`
