## q14 · Service traffic

Create Egress-only policy probe-out for role=probe. Use one rule allowing app=echo in the same namespace on TCP 80. Keep isolate. DNS is a separate rule in q15.

Keep both clients and isolate. The DNS exercise assumes the standard kube-dns labels and a policy-capable cluster.

Select **Check** after solving. For details run `verifyexam q14`. Read the prompt again with `cat ~/q14.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 3. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the request in both directions of policy evaluation. The client must be allowed to send and the server to receive. Test the numeric application address separately from its DNS name.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `egress`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

04 and 05   Keep the two destinations separate

**probe-out.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: probe-out
  namespace: pathlab
spec:
  podSelector:
    matchLabels:
      role: probe
  policyTypes:
    - Egress
  egress:
    - to:
        - podSelector:
            matchLabels:
              app: echo
      ports:
        - protocol: TCP
          port: 80
    - to:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: kube-system
          podSelector:
            matchLabels:
              k8s-app: kube-dns
      ports:
        - protocol: UDP
          port: 53
        - protocol: TCP
          port: 53
```{{copy}}

```bash
alias k=kubectl
k -n pathlab apply -f probe-out.yaml
k -n pathlab get netpol
k -n pathlab exec probe -- nslookup entry.pathlab
k -n pathlab exec probe -- wget -T 3 -O- http://entry/
k -n pathlab exec outsider -- nslookup entry.pathlab
k -n pathlab exec outsider -- wget -T 3 -O- http://entry/
```{{copy}}

For q14 alone, use only the first rule and test HTTP against the numeric Service IP. DNS is still isolated. For q15 keep that rule and add DNS. Both clients should resolve entry. Only probe should receive the page.

> **Tip** Keep isolate. Allowed traffic is additive across policies in the same direction. Score policy fields and observed traffic separately.

</details>

Terminal help: `startexam help q14`
