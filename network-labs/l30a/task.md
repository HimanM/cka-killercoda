## L30a · Policy scope and leftover Flannel state

Network 11   /   An allow rule intended for role=front in team-a admits every Pod in team-a and matching Pods from elsewhere.

Edit shop/allow to permit only role=front in team-a to api on TCP 8080. Test team-a/good, team-a/bad and team-b/good.

Select **Check** after solving. For details run `verifyexam L30a`. Read the prompt again with `cat ~/L30a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Put both selectors inside one peer.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare labels on the namespace and the source Pod. Conditions inside one peer are cumulative. Separate list entries allow alternatives. Test the correct Pod, a wrong label and the right label in the wrong namespace.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `namespaceSelector`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
vi policy.yaml
kubectl apply -f policy.yaml
```{{copy}}



```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow
  namespace: shop
spec:
  podSelector:
    matchLabels:
      app: api
  policyTypes:
  - Ingress
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          kubernetes.io/metadata.name: team-a
      podSelector:
        matchLabels:
          role: front
    ports:
    - port: 8080
```{{copy}}

</details>

Terminal help: `startexam help L30a`
