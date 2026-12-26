Create Gateway `edge` in namespace `cka-gw` using GatewayClass `cka-eg` with exactly one listener named `http` (`HTTP`, port `80`, hostname `app.example.com`), and verify it becomes `Programmed`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the class and listener before attaching a route. Match the parent name, namespace and sectionName. Confirm the Gateway is Programmed, then inspect the conditions for the intended route parent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Gateway`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
vi repair.yaml
kubectl apply -f repair.yaml
```{{copy}}



```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: edge
  namespace: cka-gw
spec:
  gatewayClassName: cka-eg
  listeners:
  - name: http
    hostname: app.example.com
    port: 80
    protocol: HTTP
```{{copy}}

</details>

Terminal help: startexam help L35a
