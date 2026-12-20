## X15a · Policy directions and port translation

A   In tools, only Pods with role=reader should initiate connections to app=db in data on TCP 5432. Their DNS is already allowed by a separate rule. Add only the outbound database rule.

Use NetworkPolicy db-out. Do not add a DNS rule to this object.

Select **Check** after solving. For details run `verifyexam X15a`. Read the prompt again with `cat ~/X15a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Replies to an allowed connection are implicitly permitted. Avoid adding a reverse-direction rule for arbitrary new connections just to permit the response.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare labels on the namespace and the source Pod. Conditions inside one peer are cumulative. Separate list entries allow alternatives. Test the correct Pod, a wrong label and the right label in the wrong namespace.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `namespaceSelector`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**db-out.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: db-out
  namespace: tools
spec:
  podSelector:
    matchLabels:
      role: reader
  policyTypes:
    - Egress
  egress:
    - to:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: data
          podSelector:
            matchLabels:
              app: db
      ports:
        - protocol: TCP
          port: 5432
```{{copy}}

Assume other clients are already isolated and no broader allows exist. Apply the file. Check the destination’s independent ingress rules. Test from reader and a previously denied control. If other Pods were unrestricted, this one policy alone could not impose the stated exclusivity.

</details>

Terminal help: `startexam help X15a`
