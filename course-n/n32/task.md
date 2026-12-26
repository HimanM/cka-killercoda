In namespace `edge-web`, Deployment `echo` runs two replicas without a declared container port.

- Update Deployment `echo` so its container declares port `8080` with name `http` and protocol `TCP`.
- Create Service `echo-svc` of type `NodePort` in namespace `edge-web` exposing port `80`, targeting named port `http`, with nodePort `30088`.
- Create Ingress `echo-ingress` in namespace `edge-web` routing host `echo.lab` and path `/echo` (`Prefix`) to Service `echo-svc` on port `80`.

Select **Check** when finished.

<details><summary>Tip</summary>

A Service targeting a named port (`targetPort: http`) requires the Pod container to declare a matching `ports[].name` on port `8080`.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Named targetPorts decouple Service definitions from numeric Pod ports, but the Pod template must declare the matching port name. NodePort Services expose fixed cluster-wide node ports across node IPs.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **ingress**. Choose [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), then use Ctrl+F for `pathType`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Add the named container port to Deployment echo**

**echo-patch.yaml**

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: echo
  namespace: edge-web
spec:
  template:
    spec:
      containers:
        - name: app
          ports:
            - name: http
              containerPort: 8080
              protocol: TCP
```{{copy}}

```bash
kubectl -n edge-web patch deploy echo --type=strategic -p '{"spec":{"template":{"spec":{"containers":[{"name":"app","ports":[{"name":"http","containerPort":8080,"protocol":"TCP"}]}]}}}}'
kubectl -n edge-web rollout status deploy/echo
```{{copy}}

**02   Create the NodePort Service and Ingress**

**edge-web.yaml**

```yaml
apiVersion: v1
kind: Service
metadata:
  name: echo-svc
  namespace: edge-web
spec:
  type: NodePort
  selector:
    app: echo
  ports:
    - port: 80
      targetPort: http
      nodePort: 30088
      protocol: TCP
---
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: echo-ingress
  namespace: edge-web
spec:
  rules:
    - host: echo.lab
      http:
        paths:
          - path: /echo
            pathType: Prefix
            backend:
              service:
                name: echo-svc
                port:
                  number: 80
```{{copy}}

```bash
kubectl apply -f edge-web.yaml
NODE_IP=$(kubectl get nodes -o jsonpath='{.items[0].status.addresses[?(@.type=="InternalIP")].address}')
curl -fsS "http://${NODE_IP}:30088/"
```{{copy}}

</details>

Terminal help: startexam help N32
