Create two `NetworkPolicy` resources in namespace `shop`:
- `isolate-all`: select all Pods (`podSelector: {}`) and deny both `Ingress` and `Egress` by default.
- `worker-out`: select Pods with label `app=worker` and allow `Egress` on `TCP` port `443` to CIDR `203.0.113.0/24` excluding `203.0.113.128/25`.

Use the exact CIDR `203.0.113.0/24` and exception `203.0.113.128/25`.

Select **Check** when finished.

<details><summary>Tip</summary>

Both ends must be numeric, ordered and supported by the plugin. Denying all egress also affects DNS. Add an explicit resolver allow when using names. Policies combine additively.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the source CIDR and exclusions together. Check the address seen at the policy boundary because translation can change the apparent source. Test one included address and one exception.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `ipBlock`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**restricted-egress.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-all
  namespace: shop
spec:
  podSelector: {}
  policyTypes:
    - Ingress
    - Egress
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: worker-out
  namespace: shop
spec:
  podSelector:
    matchLabels:
      app: worker
  policyTypes:
    - Egress
  egress:
    - to:
        - ipBlock:
            cidr: 203.0.113.0/24
            except:
              - 203.0.113.128/25
      ports:
        - protocol: TCP
          port: 443
```{{copy}}

**Read the rule like a packet**

The second rule adds permission for selected workers. With no other allow rules, 203.0.113.20 is in the allowed range and 203.0.113.180 is excluded. The documentation network is not a public test server. Use two known reachable lab addresses and confirm baseline access first.

**alternative numeric port interval**

```yaml
ports:
  - protocol: TCP
    port: 32000
    endPort: 32767
```{{copy}}

Both ends must be numeric, ordered and supported by the plugin. Denying all egress also affects DNS. Add an explicit resolver allow when using names. Policies combine additively.

</details>

Terminal help: startexam help N25
