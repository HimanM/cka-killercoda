Create a `NetworkPolicy` named `client-egress` in namespace `tools`:
- Apply to Pods with label `role=client` in namespace `tools` (`policyTypes: ["Egress"]`).
- Allow egress DNS traffic (`UDP` and `TCP` port `53`) to `kube-dns` Pods (`k8s-app=kube-dns`) in namespace `kube-system`.
- Allow egress on `TCP` port `8080` to Pods with label `app=api` in namespace `shop`.

The backend server and test client Pods are already deployed.

Select **Check** when finished.

<details><summary>Tip</summary>

Keep DNS and app destinations in distinct rules so that each has its own ports. For Service traffic, test the real path too. Address translation and node-local DNS can change what a plugin sees.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the request in both directions of policy evaluation. The client must be allowed to send and the server to receive. Test the numeric application address separately from its DNS name.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `egress`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**client-egress.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: client-egress
  namespace: tools
spec:
  podSelector:
    matchLabels:
      role: client
  policyTypes:
    - Egress
  egress:
    - to:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: kube-system
          podSelector:
            matchLabels:
              k8s-app: kube-dns
      ports:
        - {protocol: UDP, port: 53}
        - {protocol: TCP, port: 53}
    - to:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: shop
          podSelector:
            matchLabels:
              app: api
      ports:
        - {protocol: TCP, port: 8080}
```{{copy}}

**Check both directions**

Apply with kubectl apply -f client-egress.yaml. From a selected Pod, resolve api.shop, then test the API Pod IP on 8080. A direct request to another previously reachable Pod should time out. Confirm the server’s ingress rule also permits this client.

Keep DNS and app destinations in distinct rules so that each has its own ports. For Service traffic, test the real path too. Address translation and node-local DNS can change what a plugin sees.

</details>

Terminal help: startexam help N6
