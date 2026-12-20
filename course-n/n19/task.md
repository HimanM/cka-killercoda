## N19 · Read ports as paths between peers

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A firewall change restored kubectl get pods but cross-node traffic still fails. Determine the protocol, source and destination before requesting any rule.

**Question**

For standard Flannel VXLAN on Linux give transport and default destination port

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N19.answer`

Select **Check** after solving. For details run `verifyexam N19`. Read the prompt again with `cat ~/N19.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Never open all listed ports. Determine the running mode, watch direction and return path, and change only the demonstrated dependency.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare loopback, Pod IP and Service access in order. Containers in one Pod share a network namespace. A loopback-only listener can answer locally while peers fail, and a second process cannot own the same socket.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `Pods working`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N19.answer`

```plain
UDP 8472
```{{copy}}

Path · Common defaults and scope  

Control plane · TCP 6443 serves the API. etcd accepts clients on TCP 2379 and talks to peers on TCP 2380. Keep these storage paths tightly scoped.  

Node and control · Kubelet TCP 10250 supports API-to-node operations. Controller manager 10257 and scheduler 10259 are usually local secure endpoints. Proxy health may use 10256.  

Applications · DNS uses UDP and TCP 53. HTTP and HTTPS often use TCP 80 and 443. NodePort defaults to 30000–32767 for the configured protocol.  

Flannel · Default Linux VXLAN typically uses UDP 8472. The older UDP backend uses 8285. host-gw uses routing rather than a VXLAN port.  

Calico · BGP uses TCP 179. IP-in-IP uses IP protocol 4. VXLAN typically uses UDP 4789. WireGuard commonly uses UDP 51820 for IPv4 and 51821 for IPv6.  

Cilium · VXLAN commonly uses UDP 8472, Geneve 6081 and WireGuard 51871. Health can use TCP 4240 or ICMP. Hubble server and relay can use TCP 4244 and 4245.  

**Inspect only the path in use**

```bash
sudo ss -lntup
ip -br link
ip rule
ip route get 192.168.1.12
sudo nft list ruleset
sudo iptables-save
nc -vz 192.168.1.12 10250
```{{copy}}

Use installed tools. Netfilter rules and transport sockets show different evidence. An eBPF implementation requires its own status and service maps. A TCP probe to the API does not exercise UDP overlay traffic.

Never open all listed ports. Determine the running mode, watch direction and return path, and change only the demonstrated dependency.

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

Terminal help: `startexam help N19`
