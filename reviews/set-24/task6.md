## L25b · IP pools and remote Pod paths

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 04   /   Two Pods on w1 communicate. The same client times out only against a backend on w2.

**Question**

Give the Linux command prefix for looking up the remote Pod IP route

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L25b.answer`

Select **Check** after solving. For details run `verifyexam L25b`. Read the prompt again with `cat ~/L25b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare local and remote direct Pod traffic. A cross-node-only failure warrants checking the route to the remote Pod CIDR and its next hop. A more specific route can override the expected tunnel.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **services networking**. Choose [Services, Load Balancing, and Networking](https://kubernetes.io/docs/concepts/services-networking/), then use Ctrl+F for `Pod network`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L25b.answer`

```plain
ip route get
```{{copy}}

```bash
alias k=kubectl
k -n tools get pods -o wide
k -n tools exec probe -- wget -T 3 -O- http://10.244.2.9:8080/
ip route get 10.244.2.9
ip -d link show
```{{copy}}

Check policy first. On the source node compare the expected remote subnet and tunnel or BGP path with the healthy node. Check return routing and the active backend’s transport. Restore the missing route advertisement or permitted peer path. Repeat both requests.

Do not expand an address pool into existing host, Service or VPN ranges. An available IP can still be unroutable.

</details>

Terminal help: `startexam help L25b`
