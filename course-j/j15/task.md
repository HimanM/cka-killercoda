## J15 · Run the incident from start to finish

The checkout client in tools gets a timeout after a policy rollout. The app in shop listens on 8080. Its Service api publishes port 80. Resolve the incident without deleting the isolation policies.

Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop.

Select **Check** after solving. For details run `verifyexam J15`. Read the prompt again with `cat ~/J15.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect both directions. DNS and application traffic are separate.

</details>

<details><summary>Solution and commands</summary>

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

Terminal help: `startexam help J15`
