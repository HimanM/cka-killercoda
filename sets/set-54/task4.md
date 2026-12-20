## J13 · Prove whether policy is enforced

In a disposable lab, distinguish broken HTTP from missing ingress enforcement. Use two ordinary Pods as clients. Keep DNS and the Service proxy out of the test.

Server and both clients are ready to inspect. Add only-good for app=server allowing only role=good in this namespace over TCP 80.

Select **Check** after solving. For details run `verifyexam J13`. Read the prompt again with `cat ~/J13.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run k apply -f only-good.yaml. Wait for propagation, then repeat both wget commands. Expect good to succeed and bad to fail. For IPv6, put brackets around the address.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Prove both clients can reach the same live Pod IP before isolation. Repeat both tests afterward. Flannel by itself supplies connectivity without policy enforcement. Check for a policy engine and provider-specific denies.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `Prerequisites`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**First prove both clients can reach the same direct IP**

```bash
alias k=kubectl
k -n policytrial wait pod --all --for=condition=Ready --timeout=120s
k -n policytrial get pod -o wide
```{{copy}}

Replace 10.244.1.9 with the server Pod IP. Check both clients before applying only-good.yaml. Stop if either baseline fails.

```bash
alias k=kubectl
k -n policytrial exec good -- wget -T 3 -O- http://10.244.1.9/
k -n policytrial exec bad -- wget -T 3 -O- http://10.244.1.9/
```{{copy}}

**only-good.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: only-good
  namespace: policytrial
spec:
  podSelector:
    matchLabels:
      app: server
  policyTypes:
    - Ingress
  ingress:
    - from:
        - podSelector:
            matchLabels:
              role: good
      ports:
        - protocol: TCP
          port: 80
```{{copy}}

Run k apply -f only-good.yaml. Wait for propagation, then repeat both wget commands. Expect good to succeed and bad to fail. For IPv6, put brackets around the address.

</details>

Terminal help: `startexam help J13`
