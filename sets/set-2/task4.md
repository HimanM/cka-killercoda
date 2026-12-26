**Namespace:** `repair`

In namespace `repair`, create NetworkPolicy `web-in` for `app=web`. Permit ingress only from Pods with `role=client` in the same namespace on TCP port `80`. Use `matchLabels`, leave egress untouched, and test both allowed and denied client Pods.

Keep the original Deployment `web` and client Pods in namespace `repair`. Verify the intended behavior in addition to the object.

Select **Check** when finished.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with `verifyexam cka-mock 2` and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

First identify the destination Pods selected by the policy. Read the allowed source labels and the destination port independently. Test a matching and a nonmatching client so a server outage cannot masquerade as isolation.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `ingress`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Run the tests before and after applying

**web-in.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: web-in
  namespace: repair
spec:
  podSelector:
    matchLabels:
      app: web
  policyTypes:
    - Ingress
  ingress:
    - from:
        - podSelector:
            matchLabels:
              role: client
      ports:
        - port: 80
          protocol: TCP
```{{copy}}

```bash
alias k=kubectl
k -n repair exec good -- wget -T 3 -O- http://front/
k -n repair exec bad -- wget -T 3 -O- http://front/
k apply -f web-in.yaml
k -n repair exec good -- wget -T 3 -O- http://front/
k -n repair exec bad -- wget -T 3 -O- http://front/
```{{copy}}

Before applying the policy both should work. After enforcement, good should return the NGINX page and bad should fail. Wait for policy propagation and retry with new connections. Confirm no competing policy permits the traffic.

</details>

Terminal help: startexam help q9
