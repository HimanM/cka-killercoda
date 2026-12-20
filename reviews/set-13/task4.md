## J1 · Network triage on one sheet

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Client probe in tools cannot open web.shop on TCP 80. Decide what to inspect in the first two minutes. Assume the client image has wget and nslookup. Run each test from that client.

**Question**

Backend listens on 8080. Give the two numeric ports to test, direct Pod then Service

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J1.answer`

Select **Check** after solving. For details run `verifyexam J1`. Read the prompt again with `cat ~/J1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J1.answer`

```plain
8080 80
```{{copy}}

**01   Node, sandbox and network agent**

```bash
alias k=kubectl
k get nodes
k get pods -A -o wide | grep -Ei 'probe|web|calico|cilium|flannel|weave'
k -n tools describe pod probe
k get ds -A
```{{copy}}

For FailedCreatePodSandBox, inspect the affected node and its agent logs. On that host use sudo journalctl -u kubelet -n 60 and sudo ls -l /etc/cni/net.d. For an unreachable API, start with T1 and crictl on the correct control plane.

**02   Pod IP, Service IP and port**

```bash
alias k=kubectl
k -n shop get pod -l app=web -o wide
k -n shop get svc web -o yaml
k -n shop get endpointslice -l kubernetes.io/service-name=web -o yaml
k -n tools exec probe -- wget -T 3 -O- http://10.244.2.8:8080/
k -n tools exec probe -- wget -T 3 -O- http://10.96.12.30:80/
```{{copy}}

Replace both addresses. Use the listener port for the Pod and the published port for the Service. A direct success narrows the next check to selector, readiness, targetPort or service routing. Repeat across nodes if only remote backends fail.

**03   Resolver and policy on both ends**

```bash
alias k=kubectl
k -n tools exec probe -- cat /etc/resolv.conf
k -n tools exec probe -- nslookup kubernetes.default
k -n tools exec probe -- nslookup web.shop.svc.cluster.local
k -n kube-system get svc kube-dns
k -n kube-system get pods -l k8s-app=kube-dns
k -n tools get netpol -o yaml
k -n shop get netpol -o yaml
```{{copy}}

Use the cluster’s actual domain. A default-deny egress rule can block DNS as well as HTTP. Match the original client labels and test a denied control. A successful ping cannot prove an HTTP listener works.

</details>

Terminal help: `startexam help J1`
