## q9 · Application repair

Create NetworkPolicy web-in for app=web. Permit ingress only from role=client Pods in this namespace on TCP 80. Use matchLabels. Leave egress untouched. Test good and bad clients.

Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.

Select **Check** after solving. For details run `verifyexam q9`. Read the prompt again with `cat ~/q9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 2. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

First identify the destination Pods selected by the policy. Read the allowed source labels and the destination port independently. Test a matching and a nonmatching client so a server outage cannot masquerade as isolation.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `ingress`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Answer B4   Run the tests before and after applying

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

Terminal help: `startexam help q9`
