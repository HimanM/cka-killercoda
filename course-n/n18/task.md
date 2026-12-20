## N18 · Map the address before testing it

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A worker has 192.168.1.12. A Pod has 10.244.2.8. A Service has 10.96.12.30. An engineer proposes using the entire 10.0.0.0/8 range as a new Pod pool. Determine why this is unsafe.

**Question**

Give the Pod address, then the virtual Service address

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N18.answer`

Select **Check** after solving. For details run `verifyexam N18`. Read the prompt again with `cat ~/N18.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A running Pod has a network namespace shared by its containers. A connection to localhost reaches that Pod’s network, unless the Pod deliberately shares the host network.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare loopback, Pod IP and Service access in order. Containers in one Pod share a network namespace. A loopback-only listener can answer locally while peers fail, and a second process cannot own the same socket.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `Pods working`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N18.answer`

```plain
10.244.2.8 10.96.12.30
```{{copy}}

Network · Example and owner  

Node network · 192.168.1.0/24 carries node interfaces. The underlay must support the routed or encapsulated traffic the plugin uses.  

Pod range · 10.244.0.0/16 can be divided into 256 blocks of size /24. A block such as 10.244.2.0/24 has 256 addresses before reservations.  

Node allocation · The controller manager can allocate node.spec.podCIDR from its cluster range. Some IPAM implementations allocate separately.  

Service range · 10.96.0.0/12 covers 10.96.0.0 through 10.111.255.255. The proposed /8 includes this interval and can overlap private destinations.  

**01   Check actual allocation on this cluster**

```bash
alias k=kubectl
k get nodes -o custom-columns='NAME:.metadata.name,CIDRS:.spec.podCIDRs'
k get servicecidrs
k -n default get svc kubernetes -o yaml
k -n shop get svc web -o yaml
k get pod -A -o wide
```{{copy}}

On a kubeadm control plane compare the active --cluster-cidr, --allocate-node-cidrs and --service-cluster-ip-range arguments. Check the CNI’s own IPAM objects. Include VPC, peering, host, VPN and other routed networks before reserving addresses.

**02   Inspect both families**

```bash
alias k=kubectl
k -n shop get svc web -o jsonpath='{.spec.ipFamilies}{" "}{.spec.clusterIPs}'
echo
k -n shop get endpointslices -l kubernetes.io/service-name=web -o wide
```{{copy}}

Dual-stack Services can have separate IPv4 and IPv6 entries. Read addressType on each slice. Test both families with a capable client. Enclose an IPv6 literal in brackets when composing a URL.

A running Pod has a network namespace shared by its containers. A connection to localhost reaches that Pod’s network, unless the Pod deliberately shares the host network.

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

Terminal help: `startexam help N18`
