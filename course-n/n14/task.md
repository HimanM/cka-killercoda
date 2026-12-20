## N14 · Read EndpointSlices and proxy behavior

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Direct Pod requests work. Traffic through one NodePort fails only when sent to a node with no local backend. Determine whether this is expected and retain the client source address if required.

**Question**

Give the externalTrafficPolicy value that excludes remote endpoints

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N14.answer`

Select **Check** after solving. For details run `verifyexam N14`. Read the prompt again with `cat ~/N14.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Retest from the original external client. A successful in-cluster curl or port-forward follows a different path and cannot prove a NodePort repair.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace Service port to targetPort and then to the actual socket. A named target must match the container port name. Check the resolved port in the EndpointSlice before retrying from a client.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `targetPort`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N14.answer`

```plain
Local
```{{copy}}

**Inspect both the Service and all its slices**

```bash
kubectl -n shop get svc web-public -o yaml
kubectl -n shop get endpointslice \
  -l kubernetes.io/service-name=web-public -o yaml
kubectl -n shop get pod -l app=web -o wide
kubectl -n kube-system get ds
```{{copy}}

Read each slice’s ports, addresses, nodeName and conditions. A Service can have many slices. The order and number of slices do not identify the number of distinct usable backends.

Observation · Likely explanation  

externalTrafficPolicy Local · External traffic uses a local eligible backend. A node without one cannot forward to a ready Pod on another node in the ordinary case.  

internalTrafficPolicy Local · Internal traffic also needs a node-local endpoint when this independent field is set.  

ready false · Check readiness probe events and termination state. Inspect serving and terminating for draining endpoints.  

No kube-proxy DaemonSet · Some CNIs implement Service forwarding themselves. Identify the active implementation before trying to restore kube-proxy.  

**Worked answer**

Use a node with a local ready endpoint, or arrange appropriate backend placement and load-balancer health checks. If the task instead requires every eligible node to forward and permits losing source-IP preservation, change externalTrafficPolicy to Cluster.

```bash
kubectl -n shop patch svc web-public --type=merge \
  -p '{"spec":{"externalTrafficPolicy":"Cluster"}}'
kubectl -n shop get svc web-public -o yaml
```{{copy}}

Retest from the original external client. A successful in-cluster curl or port-forward follows a different path and cannot prove a NodePort repair.

**Follow the Service port to the target port**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  selector:
    app: api
  ports:
    - name: http
      port: 80
      targetPort: 8080
```

</details>

Terminal help: `startexam help N14`
