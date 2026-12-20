## J32 · Prove a policy with three clients

In timed case 07, protect app=api in shop on TCP 8080. Only role=client in tools may connect. Demonstrate both selector requirements while keeping DNS and Service forwarding out of the first test.

Use NetworkPolicy allow-client. The three test clients are supplied.

Select **Check** after solving. For details run `verifyexam J32`. Read the prompt again with `cat ~/J32.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Two separate peers make the namespace and Pod alternatives. Putting both selectors beneath one dash requires both. A negative test is meaningful only after you showed that the path worked before isolation.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare labels on the namespace and the source Pod. Conditions inside one peer are cumulative. Separate list entries allow alternatives. Test the correct Pod, a wrong label and the right label in the wrong namespace.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `namespaceSelector`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Establish a working baseline**

Use the case 07 starter in a fresh lab with an enforcing provider. Wait until each client is Running and the server is Ready. Check existing policies in both namespaces. Replace the sample address with the current API Pod IP.

```bash
alias k=kubectl
k -n shop get pod api -o wide
k -n tools get pod good wrong --show-labels
k -n shop get pod local --show-labels
k -n shop get netpol
k -n tools get netpol
k -n tools exec good -- wget -T 3 -O- http://10.244.2.8:8080/health
k -n tools exec wrong -- wget -T 3 -O- http://10.244.2.8:8080/health
k -n shop exec local -- wget -T 3 -O- http://10.244.2.8:8080/health
```{{copy}}

**02   Apply M7 and repeat those three requests**

```bash
alias k=kubectl
k apply --dry-run=server -f allow-client.yaml
k apply -f allow-client.yaml
k -n shop describe netpol allow-client
```{{copy}}

Client · Expected baseline and final result  

tools/good · Success, then success. Both namespace and role match.  

tools/wrong · Success, then blocked. Namespace matches but the role is other.  

shop/local · Success, then blocked. The role matches but the namespace is wrong.  

**03   Add the Service path back**

```bash
alias k=kubectl
k -n tools exec good -- nslookup api.shop
k -n tools exec good -- wget -T 3 -O- http://api.shop/health
```{{copy}}

If all three still succeed, check for a broad second allow and test the provider using J5. If all fail, inspect namespace labels, Pod labels, target selection and source egress. Wait for convergence and use fresh connections.

Two separate peers make the namespace and Pod alternatives. Putting both selectors beneath one dash requires both. A negative test is meaningful only after you showed that the path worked before isolation.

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

Terminal help: `startexam help J32`
