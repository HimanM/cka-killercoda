## J15 · Run the incident from start to finish

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The checkout client in tools gets a timeout after a policy rollout. The app in shop listens on 8080. Its Service api publishes port 80. Resolve the incident without deleting the isolation policies.

**Question**

Give the port to check at the backend, and both policy directions, caller first

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J15.answer`

Select **Check** after solving. For details run `verifyexam J15`. Read the prompt again with `cat ~/J15.txt`. Verify runtime behavior separately.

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
k -n tools get pod checkout -o wide --show-labels
k -n shop get svc api -o wide
k -n shop get endpointslice -l kubernetes.io/service-name=api -o yaml
k -n tools exec checkout -- wget -T 3 -O- http://10.244.2.9:8080/health
k -n tools exec checkout -- wget -T 3 -O- http://10.96.2.4:80/health
k -n tools exec checkout -- nslookup api.shop
```{{copy}}

Substitute the observed addresses. The client image has wget and nslookup. In this exercise both HTTP calls return the expected healthy body. The lookup times out.

**Compare the same resolver from a second Pod**

```bash
alias k=kubectl
k -n tools exec checkout -- cat /etc/resolv.conf
k -n tools exec control -- nslookup api.shop
k -n tools get netpol -o yaml
k -n kube-system get pods -l k8s-app=kube-dns --show-labels
k -n kube-system get svc kube-dns -o wide
```{{copy}}

The control Pod resolves the name. Both Pods use the same kube-dns IP. Only checkout has role=client. Its egress policy permits the app on 8080 and no DNS traffic. The backend’s ingress permits this client.

**Make and prove the narrow repair**

Use N6 to add the DNS rule with both selectors in a single peer. Preserve the existing app rule. Confirm UDP and TCP 53 work, retry checkout by Service name and verify an unrelated destination remains blocked. Inspect the specific resolver path in J10 if the cluster uses NodeLocal DNS.

```bash
alias k=kubectl
k -n tools exec checkout -- nslookup api.shop
k -n tools exec checkout -- wget -T 3 -O- http://api.shop/health
```{{copy}}

If the Pod IP fails, return to J2-J5. If only the Service IP fails, use J6-J9. If a hostname resolves but HTTP returns 404, inspect the Host header, path and routing rules in N7-N11.

</details>

Terminal help: `startexam help J15`
