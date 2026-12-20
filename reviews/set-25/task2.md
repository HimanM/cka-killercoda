## L26b · A broken tunnel or an overlapping subnet

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 19   /   Connecting a VPN diverts a Pod subnet. Traffic to that subnet fails, while another remote subnet works.

**Question**

Which three command words reveal the winning route to the Pod?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L26b.answer`

Select **Check** after solving. For details run `verifyexam L26b`. Read the prompt again with `cat ~/L26b.txt`. Verify runtime behavior separately.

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

Save this line in `~/L26b.answer`

```plain
ip route get
```{{copy}}

```bash
ip rule
ip route get 10.244.2.9
k get nodes -o custom-columns=NAME:.metadata.name,CIDR:.spec.podCIDR
```{{copy}}

Compare the chosen interface and routing table with the intended Pod network and VPN prefixes. Check plugin pools too. Correct an accidental VPN route with its owner. True CIDR collisions require planned renumbering or a clean disposable rebuild.

ICMP may be filtered. A failed ping by itself cannot prove an MTU problem.

</details>

Terminal help: `startexam help L26b`
