## L31a · No outside address and an HTTP error

Network 13   /   A LoadBalancer Service has a working ClusterIP but the external address remains Pending.

Adapted lab. The kind environment has no cloud load balancer. Preserve the existing LoadBalancer and demonstrate a working fallback by saving the NodePort response to ~/response. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L31a`. Read the prompt again with `cat ~/L31a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the node port provided by the local cluster.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start from where the caller runs. A pending external address can reflect absent load-balancer infrastructure while the Service already has endpoints. Test the supported path and report which address was actually reached.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `LoadBalancer`.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
cat ~/node-address
curl -fsS "$(cat ~/node-address)" > ~/response
```{{copy}}

</details>

Terminal help: `startexam help L31a`
