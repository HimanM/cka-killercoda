## q13 · Service traffic

Create echo-in, ingress only. Select app=echo, allow only role=probe from the same namespace on TCP port 80. Use matchLabels. Preserve isolate.

Keep both clients and isolate. The DNS exercise assumes the standard kube-dns labels and a policy-capable cluster.

Select **Check** after solving. For details run `verifyexam q13`. Read the prompt again with `cat ~/q13.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 3. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

First identify the destination Pods selected by the policy. Read the allowed source labels and the destination port independently. Test a matching and a nonmatching client so a server outage cannot masquerade as isolation.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `ingress`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

03   Limit the backend

**echo-in.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: echo-in
  namespace: pathlab
spec:
  podSelector:
    matchLabels:
      app: echo
  policyTypes:
    - Ingress
  ingress:
    - from:
        - podSelector:
            matchLabels:
              role: probe
      ports:
        - protocol: TCP
          port: 80
```{{copy}}

> **Tip** Apply with k apply -f echo-in.yaml. A lone podSelector selects peers in the policy namespace. Repeat the outsider request. It should fail once the policy is enforced.


# K12 · Answers C4 and C5  /  allow DNS and HTTP

</details>

Terminal help: `startexam help q13`
