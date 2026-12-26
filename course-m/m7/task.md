Isolate ingress to Pods in namespace `shop` labeled `app=api`. Allow only Pods in namespace `tools` labeled `role=client` on TCP port `8080`, leaving egress and all other Pods unchanged. No earlier policy selects these servers.

Name the NetworkPolicy `allow-client` in namespace `shop`. Check `/health` on TCP port `8080` from Pods `good` and `wrong` in namespace `tools` and Pod `local` in namespace `shop` before and after isolating.

Select **Check** when finished.

<details><summary>Tip</summary>

If you cannot identify the next check after a few minutes, flag the task. Record the specific command you want to run on return.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare labels on the namespace and the source Pod. Conditions inside one peer are cumulative. Separate list entries allow alternatives. Test the correct Pod, a wrong label and the right label in the wrong namespace.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `namespaceSelector`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**07   Require the namespace and the client label**

**allow-client.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: {name: allow-client, namespace: shop}
spec:
  podSelector:
    matchLabels: {app: api}
  policyTypes:
    - Ingress
  ingress:
    - from:
        - namespaceSelector:
            matchLabels: {kubernetes.io/metadata.name: tools}
          podSelector:
            matchLabels: {role: client}
      ports:
        - {protocol: TCP, port: 8080}
```{{copy}}

```bash
alias k=kubectl
k apply -f allow-client.yaml
kubectl -n shop describe networkpolicy allow-client
```{{copy}}

Test HTTP on port `8080` from Pods `good` and `wrong` in namespace `tools` and Pod `local` in namespace `shop`. Only tools/good should reach port 8080.

</details>

Terminal help: startexam help m7
