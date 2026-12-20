## X19a · A resolver works only for some clients

A   An agent DaemonSet uses hostNetwork. Ordinary Pods resolve api.shop but this agent uses node DNS. Preserve host networking and enable cluster lookup.

Update the agent DaemonSet template. Its selector intentionally has no matching nodes.

Select **Check** after solving. For details run `verifyexam X19a`. Read the prompt again with `cat ~/X19a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

An ordinary nslookup demonstrates one successful query. It cannot prove that TCP fallback works. Use dig +tcp when a suitable image is available.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect hostNetwork and dnsPolicy together. Host networking can inherit the node resolver. Verify the effective resolv.conf inside the Pod and repeat a cluster-domain query.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **DNS services pods**. Choose [DNS for Services and Pods](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/), then use Ctrl+F for `ClusterFirstWithHostNet`.

**Worked solution**

**Answer A   Use the host-network DNS policy**

```bash
alias k=kubectl
k -n ops get ds agent -o yaml
k -n ops patch ds agent --type=merge \
  -p '{"spec":{"template":{"spec":{"dnsPolicy":"ClusterFirstWithHostNet"}}}}'
k -n ops rollout status ds/agent
k -n ops get pods -o wide
```{{copy}}

Confirm the new agent’s /etc/resolv.conf and test the qualified name. This exercise assumes Linux. Keep the cluster domain and nameserver consistent with other working Pods on that node.

</details>

Terminal help: `startexam help X19a`
