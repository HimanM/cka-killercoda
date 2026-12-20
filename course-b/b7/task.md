## B7 · Find the extra Cilium deny rule

In namespace cilium-drill the standard ingress policy allows role=client to app=api on TCP 8080. The authorized client still fails. Remove only the obsolete Cilium deny object, preserve the Kubernetes policy and demonstrate that the wrong client remains blocked.

Requires CiliumNetworkPolicy v2 and a policy-enforcing Cilium installation. Use the regular CKA playground.

Select **Check** after solving. For details run `verifyexam B7`. Read the prompt again with `cat ~/B7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

No CNI replacement is required. This fault is confined to the new namespace. In an automatic session omit the startexam line.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Prove both clients can reach the same live Pod IP before isolation. Repeat both tests afterward. Flannel by itself supplies connectivity without policy enforcement. Check for a policy engine and provider-specific denies.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `Prerequisites`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect both policy APIs**

```bash
startexam B7
k -n cilium-drill get pods --show-labels
k -n cilium-drill get netpol,cnp
k -n cilium-drill get cnp retired -o yaml
k -n cilium-drill get netpol protect -o yaml
```{{copy}}

Use the regular CKA playground with CiliumNetworkPolicy installed. The Cilium ingressDeny selects the same API Pods and blocks the very client that the standard rule permits. An explicit Cilium deny has precedence over an allow.

**02   Compare the same two requests**

```bash
alias k=kubectl
k -n cilium-drill exec good -- wget -T 3 -O- http://api/health
k -n cilium-drill exec bad -- wget -T 3 -O- http://api/health
```{{copy}}

Confirm the server is Ready and api has a ready endpoint. Before repair both calls should fail. Check whether the names resolve before treating a failure as enforcement evidence.

**03   Remove only the retired rule**

```bash
alias k=kubectl
k -n cilium-drill delete cnp retired
k -n cilium-drill get netpol protect
k -n cilium-drill exec good -- wget -T 3 -O- http://api/health
k -n cilium-drill exec bad -- wget -T 3 -O- http://api/health
verifyexam B7
```{{copy}}

Expect ok from good and a failed connection from bad. The verifier sends both requests. Allow time for endpoint policy updates. Keep the original Kubernetes policy in place.

No CNI replacement is required. This fault is confined to the new namespace. In an automatic session omit the startexam line.

**Read the destination selector and allowed source together**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  podSelector:
    matchLabels:
      app: api
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: tools
```

</details>

Terminal help: `startexam help B7`
