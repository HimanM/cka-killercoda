## J9 · NodePort works on one address only

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The external tester reaches w1:30080 but fails on w2. From w1, localhost:30080 also fails. Determine which result matters and how to repair the affected external path.

**Question**

Which Service field may restrict external traffic to local endpoints, and which value does so?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J9.answer`

Select **Check** after solving. For details run `verifyexam J9`. Read the prompt again with `cat ~/J9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the local endpoints on each addressed node with externalTrafficPolicy. Local can drop requests on a node without a backend. Verify the intended source-address behavior before changing policy.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Virtual IPs and Service Proxies](https://kubernetes.io/docs/reference/networking/virtual-ips/), then use Ctrl+F for `Traffic policies`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J9.answer`

```plain
externalTrafficPolicy Local
```{{copy}}

**Start from the address specified by the task**

```bash
alias k=kubectl
k get nodes -o wide
k -n shop get svc web-public -o yaml
k -n shop get endpointslices \
  -l kubernetes.io/service-name=web-public -o yaml
k -n kube-system get cm kube-proxy -o yaml |
  grep -E 'mode:|nodePortAddresses|localhostNodePorts' -A4
```{{copy}}

Check protocol, assigned nodePort, eligible node addresses, traffic policy and endpoint node names. Use an authorized client outside the cluster for the next test. Substitute the actual primary IPs.

```bash
curl -sv --max-time 3 http://10.0.0.11:30080/
curl -sv --max-time 3 http://10.0.0.12:30080/
```{{copy}}

**Case A   Local policy and no local backend**

If externalTrafficPolicy is Local and only w1 has a ready backend, direct traffic at nodes with local backends or arrange the required placement on w2. Keep Local when source IP preservation is a requirement. N14 covers the alternative when any node may forward.

**Case B   Secondary address or loopback**

In v1.37 nftables mode, the default NodePort address selection is primary. A secondary node address can fail while the primary address works. A localhost request also uses special behavior. Inspect the configured ranges and node firewall before changing the Service.

**Case C   The frontend never got an address**

For type LoadBalancer with EXTERNAL-IP pending, inspect Service events and the provider controller. A working NodePort is useful evidence about the backend, but cannot allocate a load balancer.

ss lists sockets. Kernel forwarding rules can serve NodePorts with no process listening on that socket. Verify a real request before concluding the port is closed.

</details>

Terminal help: `startexam help J9`
