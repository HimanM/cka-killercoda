NetworkPolicy `allow` in namespace `shop` currently admits all Pods in `team-a` as well as `role=front` Pods in other namespaces. Edit NetworkPolicy `allow` in namespace `shop` to permit only Pods with label `role=front` in namespace `team-a` to reach Service `api` on TCP port `8080`.

Preserve the original NetworkPolicy `allow` UID and test from Pod `good` and Pod `bad` in `team-a` and Pod `good` in `team-b`.

Select **Check** when finished.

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

Terminal help: startexam help L30a
