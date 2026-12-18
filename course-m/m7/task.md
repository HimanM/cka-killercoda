## m7 · Timed case 07

Isolate ingress to shop Pods labeled app=api. Allow only role=client Pods in tools on TCP 8080. Leave egress and all other Pods unchanged. No earlier policy selects these servers.

Name the policy allow-client. Check tools/good, tools/wrong and shop/local against the server Pod on TCP 8080 before isolating it. The server provides /health. Full credit needs policy enforcement.

Select **Check** after solving. For details run `verifyexam m7`. Read the prompt again with `cat ~/m7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If you cannot identify the next check after a few minutes, flag the task. Record the specific command you want to run on return.

</details>

<details><summary>Solution and commands</summary>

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

Use the three tests in J32. Only tools/good should reach port 8080.

</details>

Terminal help: `startexam help m7`
