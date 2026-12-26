**Written checkpoint.** No cluster resources are provisioned.

Client Pod `probe` in namespace `tools` times out after a `NetworkPolicy` rollout when reaching Service `api` in namespace `shop` (which publishes port `80` and routes to backend port `8080`).
- Determine how to diagnose and resolve the outage without deleting the isolation policies.

### Question

Give the port to check at the backend, and both policy directions, caller first

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J15.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the request in both directions of policy evaluation. The client must be allowed to send and the server to receive. Test the numeric application address separately from its DNS name.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `egress`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J15.answer`

```plain
8080 egress ingress
```{{copy}}

**Collect three independent observations**

```bash
alias k=kubectl
k -n tools get pod probe -o wide --show-labels
k -n shop get svc api -o wide
k -n shop get endpointslice -l kubernetes.io/service-name=api -o yaml
k -n tools exec probe -- wget -T 3 -O- http://10.244.2.9:8080/health
k -n tools exec probe -- wget -T 3 -O- http://10.96.2.4:80/health
k -n tools exec probe -- nslookup api.shop
```{{copy}}

Substitute the observed addresses. The client image has wget and nslookup. In this exercise both HTTP calls return the expected healthy body. The lookup times out.

**Compare the same resolver from a second Pod**

```bash
alias k=kubectl
k -n tools exec probe -- cat /etc/resolv.conf
k -n tools exec control -- nslookup api.shop
k -n tools get netpol -o yaml
k -n kube-system get pods -l k8s-app=kube-dns --show-labels
k -n kube-system get svc kube-dns -o wide
```{{copy}}

The control Pod resolves the name. Both Pods use the same kube-dns IP. Only probe has role=client. Its egress policy permits the app on 8080 and no DNS traffic. The backend’s ingress permits this client.

**Make and prove the narrow repair**

Add the DNS rule with both selectors in a single peer. Preserve the existing app rule. Confirm UDP and TCP 53 work, retry probe by Service name and verify an unrelated destination remains blocked. Inspect the specific resolver path if the cluster uses NodeLocal DNS.

```bash
alias k=kubectl
k -n tools exec probe -- nslookup api.shop
k -n tools exec probe -- wget -T 3 -O- http://api.shop/health
```{{copy}}

If the Pod IP fails, check CNI and node routing. If only the Service IP fails, check selectors, ports, and kube-proxy. If a hostname resolves but HTTP returns 404, inspect the Host header, path, and routing rules.

</details>

Terminal help: startexam help J15
