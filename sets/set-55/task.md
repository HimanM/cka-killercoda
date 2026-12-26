In namespace `shop`, Pod `api` carries label `app=api` and listens on port `8080`, while Service `api` has a mismatched selector and `targetPort`.
- Repair Service `api` so it selects `app=api` and sets `targetPort` to `8080` on Service port `80`.
- Preserve Service `api` and its existing `clusterIP`.

Backend Pod `api` exposes `/health`. Verify Service connectivity from Pod `client` in namespace `shop`.

Select **Check** when finished.

<details><summary>Tip</summary>

Clients use the Service port. The receiving process listens on the target port. A declaration of containerPort alone never starts a listener.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Distinguish discovery from forwarding**

```bash
kubectl -n shop get svc api -o yaml
kubectl -n shop get pods -l app=api --show-labels
kubectl -n shop get endpointslice -l kubernetes.io/service-name=api -o yaml
```{{copy}}

A selector controls which Pods appear. A numeric targetPort can be wrong even when all addresses appear. Inspect conditions.ready and the resolved ports on every slice.

**Edit only the fields that differ**

Use kubectl -n shop edit svc api. This is the desired minimal definition for this example. Preserve any other ports, IP family settings and allocated addresses on the actual Service.

**api.yaml**

```yaml
apiVersion: v1
kind: Service
metadata:
  name: api
  namespace: shop
spec:
  selector:
    app: api
  ports:
    - name: http
      port: 80
      targetPort: 8080
```{{copy}}

```bash
kubectl -n shop get endpointslice -l kubernetes.io/service-name=api
kubectl -n shop exec client -- curl -fsS --max-time 3 http://api/health
```{{copy}}

Expect the right backend IPs and a successful health response. If the endpoint exists but is unready, diagnose the readiness probe. A named targetPort must resolve to a matching named container port.

Clients use the Service port. The receiving process listens on the target port. A declaration of containerPort alone never starts a listener.

</details>

Terminal help: startexam help N2
