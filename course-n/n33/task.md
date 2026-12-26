Three candidate NetworkPolicy manifests are located in `~/netpol-options/` (`policy-a.yaml`, `policy-b.yaml`, and `policy-c.yaml`).

- Inspect all three files without modifying them.
- Apply only the least-permissive NetworkPolicy so that Pods in namespace `frontend` with label `app=web` can reach Service `api` in namespace `backend` on TCP port `8080`, while other Pods such as `other` in `frontend` and `rogue` in `external` are blocked.
- Do not create any other NetworkPolicy in namespace `backend`.

Select **Check** when finished.

<details><summary>Tip</summary>

Two separate items under `from:` act as logical OR; placing `namespaceSelector` and `podSelector` in the same list item combines them with logical AND.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

In NetworkPolicy peer lists, multiple entries under from act as OR, whereas combining namespaceSelector and podSelector in a single entry acts as AND. Always test allowed and denied clients across namespaces.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `namespaceSelector`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect the three manifests**

```bash
cat ~/netpol-options/policy-a.yaml
cat ~/netpol-options/policy-b.yaml
cat ~/netpol-options/policy-c.yaml
```{{copy}}

`policy-a.yaml` uses two list items under `from:`, which allows all Pods in `frontend` OR any `app=web` Pod in any namespace. `policy-c.yaml` omits `from:` and allows all ingress on port `8080`. Only `policy-b.yaml` combines `namespaceSelector` and `podSelector` inside a single `from:` item.

**policy-b.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-api
  namespace: backend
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
              kubernetes.io/metadata.name: frontend
          podSelector:
            matchLabels:
              app: web
      ports:
        - protocol: TCP
          port: 8080
```{{copy}}

**02   Apply policy-b.yaml and test live traffic**

```bash
kubectl apply -f ~/netpol-options/policy-b.yaml
kubectl -n frontend exec deploy/web -- wget -T 3 -qO- http://api.backend/
kubectl -n frontend exec pod/other -- wget -T 3 -O- http://api.backend/
kubectl -n external exec pod/rogue -- wget -T 3 -O- http://api.backend/
```{{copy}}

</details>

Terminal help: startexam help N33
