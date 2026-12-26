Create a `NetworkPolicy` named `allow-client` in namespace `shop`:
- Apply to Pods with label `app=api` in namespace `shop` (`policyTypes: ["Ingress"]`).
- Allow ingress on `TCP` port `8080` only from Pods with label `role=client` in namespace `tools`.
- Leave other Pods in namespace `shop` unaffected.

Verify connectivity from Pod `good` and Pod `wrong` in namespace `tools`, and from Pod `local` in namespace `shop`.

Select **Check** when finished.

<details><summary>Tip</summary>

Policies add their allows together. A second permissive policy can defeat the restriction. If everything succeeds, check both the full policy set and whether the network plugin enforces policies.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare labels on the namespace and the source Pod. Conditions inside one peer are cumulative. Separate list entries allow alternatives. Test the correct Pod, a wrong label and the right label in the wrong namespace.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `namespaceSelector`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**One peer, two conditions**

**allow-client.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-client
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
              kubernetes.io/metadata.name: tools
          podSelector:
            matchLabels:
              role: client
      ports:
        - protocol: TCP
          port: 8080
```{{copy}}

The destination selector operates in shop. The two source selectors share one list item, so both must match. A second dash before podSelector would create an alternative peer and widen access.

**Compare before and after**

Before applying the policy, all three BusyBox clients must return ok. Run the same requests again after applying it. Only tools/good should succeed. The other two should time out. Allow time for policy propagation.

```bash
kubectl -n tools get pod --show-labels
kubectl -n shop get pod --show-labels
kubectl -n tools exec good -- wget -T 3 -O- http://api.shop/health
kubectl -n tools exec wrong -- wget -T 3 -O- http://api.shop/health
kubectl -n shop exec local -- wget -T 3 -O- http://api.shop/health
```{{copy}}

```bash
kubectl apply -f allow-client.yaml
```{{copy}}

Repeat the three wget commands. A successful request from tools/wrong points to a missing Pod restriction. Success from shop/local points to a missing namespace restriction. If everyone succeeds, inspect other policies and the network plugin.

</details>

Terminal help: startexam help N5
