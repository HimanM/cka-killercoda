## J15 · Run the incident from start to finish

The checkout client in tools gets a timeout after a policy rollout. The app in shop listens on 8080. Its Service api publishes port 80. Resolve the incident without deleting the isolation policies.

Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop.

Select **Check** after solving. For details run `verifyexam J15`. Read the prompt again with `cat ~/J15.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect both directions. DNS and application traffic are separate.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the request in both directions of policy evaluation. The client must be allowed to send and the server to receive. Test the numeric application address separately from its DNS name.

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

Terminal help: `startexam help J15`
