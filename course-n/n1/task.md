## N1 · Trace a request across nodes

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

In shop, client can reach a local backend but times out reaching the same app on w2. Find the first failing hop. All examples use an existing curl-capable Pod named client.

**Question**

After testing a local Pod, which numeric address avoids DNS and Service translation on the remote worker? Use PodIP or ClusterIP

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N1.answer`

Select **Check** after solving. For details run `verifyexam N1`. Read the prompt again with `cat ~/N1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A successful ping cannot prove TCP access. Use the requested protocol and port. Pod CIDRs may be managed by the CNI outside Node.spec.podCIDR.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare loopback, Pod IP and Service access in order. Containers in one Pod share a network namespace. A loopback-only listener can answer locally while peers fail, and a second process cannot own the same socket.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `Pods working`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N1.answer`

```plain
PodIP
```{{copy}}

**Build a test ladder**

```bash
kubectl -n shop get pods -o wide --show-labels
kubectl -n shop get svc api -o wide
kubectl -n shop get endpointslice -l kubernetes.io/service-name=api -o yaml
kubectl -n shop get networkpolicy
kubectl get nodes -o custom-columns=NODE:.metadata.name,NET:.spec.podCIDR
```{{copy}}

Use the actual addresses. Here the app listens on 8080 and Service port 80 maps to it. Repeat the test from the same source so that policy and DNS search paths stay constant.

```bash
alias k=kubectl
k -n shop exec client -- curl -sS -m 3 http://10.244.1.7:8080/health
k -n shop exec client -- curl -sS -m 3 http://10.244.2.9:8080/health
k -n shop exec client -- curl -sS -m 3 http://10.96.2.4:80/health
k -n shop exec client -- curl -sS -m 3 http://api.shop.svc.cluster.local/health
```{{copy}}

First failure · Likely next step  

All Pod IPs · Check process binding, port, Pod readiness, policy and source egress.  

Only remote Pod IP · Confirm remote listener works locally. Inspect both nodes’ CNI agents, routes and encapsulation rules.  

Only Service IP · Compare EndpointSlice addresses, port and ready conditions. Inspect kube-proxy or its replacement.  

Only DNS name · Inspect resolv.conf, DNS Service and egress for TCP and UDP 53.  

A successful ping cannot prove TCP access. Use the requested protocol and port. Pod CIDRs may be managed by the CNI outside Node.spec.podCIDR.

**Compare the EndpointSlice backend port and readiness**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
ports:
  - port: 8080
    protocol: TCP
endpoints:
  - addresses: ["10.244.2.8"]
    conditions:
      ready: true
```

</details>

Terminal help: `startexam help N1`
