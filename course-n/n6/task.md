## N6 · Allow DNS and one egress path

Isolate role=client Pods in tools for egress. Allow direct CoreDNS access and connections to app=api Pods in shop on TCP 8080. Assume a standard CoreDNS label and no other egress allows.

Create client-egress. The server and clients are supplied.

Select **Check** after solving. For details run `verifyexam N6`. Read the prompt again with `cat ~/N6.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help N6`
