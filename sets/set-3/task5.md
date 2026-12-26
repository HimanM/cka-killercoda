**Namespace:** `pathlab`

In NetworkPolicy `probe-out` in namespace `pathlab`, allow `role=probe` to reach only Pods labeled `k8s-app=kube-dns` in namespace `kube-system` on UDP and TCP port `53`. Use `matchLabels` in one combined peer, keep the `app=echo` TCP port `80` rule, and verify `probe` and `outsider`.

Keep both client Pods and NetworkPolicy `isolate` in namespace `pathlab`. DNS checks assume standard `kube-dns` labels and a policy-capable cluster.

Select **Check** when finished.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with `verifyexam cka-mock 3` and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the resolver actually used by the client. Check UDP and TCP 53 separately because a truncated response may require TCP. Retest name resolution and application access while preserving default isolation.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `egress`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Keep the two destinations separate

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

When adding only the application egress rule, test HTTP against the numeric Service IP because DNS is still isolated. When adding DNS egress as well, include both rules. Both clients should resolve entry. Only probe should receive the page.

> **Tip** Keep isolate. Allowed traffic is additive across policies in the same direction. Score policy fields and observed traffic separately.

</details>

Terminal help: startexam help q15
