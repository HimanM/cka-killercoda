Default-deny policies isolate namespaces `tools` and `shop`, preventing Pod `probe` (label `role=client`) in namespace `tools` from reaching Service `api` in namespace `shop` on TCP port `8080`. Configure NetworkPolicy rules in namespace `tools` only to allow DNS (`UDP` and `TCP` port `53`) and HTTP to Pod `api` in namespace `shop` on TCP port `8080`, while denying direct HTTP to Pod `private` in namespace `shop`.

Preserve isolation in namespace `tools` and leave all existing NetworkPolicy objects in namespace `shop` unchanged.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect both directions. DNS and application traffic are separate.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the resolver actually used by the client. Check UDP and TCP 53 separately because a truncated response may require TCP. Retest name resolution and application access while preserving default isolation.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `egress`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
vi policy.yaml
kubectl apply -f policy.yaml
kubectl -n tools exec probe -- wget -T 3 -O- http://api.shop/
```{{copy}}



```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: repair
  namespace: tools
spec:
  podSelector:
    matchLabels:
      role: client
  policyTypes:
  - Egress
  egress:
  - ports:
    - protocol: TCP
      port: 53
    - protocol: UDP
      port: 53
  - to:
    - namespaceSelector:
        matchLabels:
          kubernetes.io/metadata.name: shop
      podSelector:
        matchLabels:
          app: api
    ports:
    - protocol: TCP
      port: 8080
```{{copy}}

</details>

Terminal help: startexam help L6a
