## L36b · An exact path and a beta header

Gateway 06   /   Start again from G2. Only requests with X-Version set to beta should reach canary.

Edit cka-gw/shop. Route only X-Version: beta to canary. Keep web as fallback. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L36b`. Read the prompt again with `cat ~/L36b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare specific matches with the fallback rule. Test both a matching request and a near miss. For weighting, repeat requests and compare the trend since one response cannot prove a distribution.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
vi repair.yaml
kubectl apply -f repair.yaml
```{{copy}}



```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: shop
  namespace: cka-gw
spec:
  parentRefs:
  - name: edge
    sectionName: http
  hostnames:
  - app.example.com
  rules:
  - matches:
    - headers:
      - name: X-Version
        value: beta
    backendRefs:
    - name: canary
      port: 80
  - backendRefs:
    - name: web
      port: 80
```{{copy}}

</details>

Terminal help: `startexam help L36b`
