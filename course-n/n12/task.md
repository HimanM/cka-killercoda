## N12 · Choose addresses and ports by caller

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A new cluster must coexist with host network 10.0.0.0/16. The proposed Pod range is 10.0.16.0/20 and Service range is 10.96.0.0/12. Find the overlap and propose a safer alternative.

**Question**

Which proposed CIDR is inside the host network?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N12.answer`

Select **Check** after solving. For details run `verifyexam N12`. Read the prompt again with `cat ~/N12.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

These are defaults for diagnosis. Read the actual flags and Service ports. A troubleshooting table is not a firewall rule set.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start from where the caller runs. A pending external address can reflect absent load-balancer infrastructure while the Service already has endpoints. Test the supported path and report which address was actually reached.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `LoadBalancer`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N12.answer`

```plain
10.0.16.0/20
```{{copy}}

**Solve the subnet problem**

The host network spans 10.0.0.0 through 10.0.255.255. The entire proposed Pod range falls inside it. The Service range spans 10.96.0.0 through 10.111.255.255. Use 10.244.0.0/16 for Pods only after checking other routed, peered and VPN networks. Confirm the CNI IP allocator is configured for that range.

```bash
ip -br address
ip route
kubectl get nodes -o custom-columns=NODE:.metadata.name,CIDR:.spec.podCIDR
kubectl get svc kubernetes -n default
kubectl -n kube-system get cm kubeadm-config -o yaml
```{{copy}}

**Find the relevant connection**

Default listener · Who needs to reach it  

TCP 6443 · kubectl, kubelets and components reach the API endpoint. Some load balancers use a different front-end port.  

TCP 2379 / 2380 · etcd clients use 2379. Peers replicate over 2380. Keep both restricted to the intended members and clients.  

TCP 10250 · The API server and authorized metrics clients reach the kubelet HTTPS API.  

TCP 10257 / 10259 · Controller-manager and scheduler secure endpoints. In many kubeadm labs they bind to loopback.  

UDP and TCP 53 · Pod DNS queries to the configured resolver. Larger responses may need TCP.  

30000-32767 · Default NodePort range. Use the Service protocol and the actual assigned port.  

**Worked failure**

kubectl get pods works but kubectl logs fails with a timeout to a worker on 10250. Check API-to-worker reachability, the advertised node address and kubelet serving identity. Repairing the external 6443 load balancer is unlikely to help.

These are defaults for diagnosis. Read the actual flags and Service ports. A troubleshooting table is not a firewall rule set.

**Follow the Service port to the target port**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  selector:
    app: api
  ports:
    - name: http
      port: 80
      targetPort: 8080
```

</details>

Terminal help: `startexam help N12`
