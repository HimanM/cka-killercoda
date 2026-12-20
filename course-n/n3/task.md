## N3 · Expose an app on a fixed NodePort

Expose app=web Pods in shop on Service port 80 and node port 30081. The containers listen on 80. Preserve the existing internal Service by creating a separate one.

Create web-public. Keep web intact.

Select **Check** after solving. For details run `verifyexam N3`. Read the prompt again with `cat ~/N3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A NodePort may work through forwarding rules without a process listening on that port in ss. Test a request from the intended client network.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the local endpoints on each addressed node with externalTrafficPolicy. Local can drop requests on a node without a backend. Verify the intended source-address behavior before changing policy.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Virtual IPs and Service Proxies](https://kubernetes.io/docs/reference/networking/virtual-ips/), then use Ctrl+F for `Traffic policies`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Select the right exposure**

Service type · Client path  

ClusterIP · A virtual IP inside the cluster fronts one or more endpoints. A headless Service instead uses clusterIP set to None.  

NodePort · A reachable node address and allocated port forward to the Service backends. The default range is 30000 to 32767.  

LoadBalancer · A provider or controller provisions an external endpoint. Its address may remain pending when no implementation exists.  

**public.yaml**

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web-public
  namespace: shop
spec:
  type: NodePort
  selector:
    app: web
  ports:
    - name: http
      port: 80
      targetPort: 80
      nodePort: 30081
```{{copy}}

```bash
kubectl apply -f public.yaml
kubectl -n shop get svc web-public
kubectl -n shop get endpointslice -l kubernetes.io/service-name=web-public
kubectl get nodes -o wide
curl --max-time 3 http://10.0.0.12:30081/
```{{copy}}

Use the real reachable node address. An allocation conflict requires inspecting existing Services before changing the requested port. Check externalTrafficPolicy if traffic fails only on nodes without local endpoints.

A NodePort may work through forwarding rules without a process listening on that port in ss. Test a request from the intended client network.

</details>

Terminal help: `startexam help N3`
