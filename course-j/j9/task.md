In namespace `drill` of this two-node `kind` cluster (`exam-control-plane` and `exam-worker`), update Service `web` so NodePort `30080` serves traffic through either node while keeping the single backend Pod on `exam-worker`. Verify reachability to the `exam-control-plane` node address saved in `~/node-address` from the host.

Use cluster context `kind-exam` (environment file `~/fault/env`). Preserve Service `web` and NodePort `30080`.

Select **Check** when finished.

<details><summary>Tip</summary>

Compare externalTrafficPolicy with the locations of the endpoints.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the local endpoints on each addressed node with externalTrafficPolicy. Local can drop requests on a node without a backend. Verify the intended source-address behavior before changing policy.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Virtual IPs and Service Proxies](https://kubernetes.io/docs/reference/networking/virtual-ips/), then use Ctrl+F for `Traffic policies`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl -n drill edit svc web
cat ~/node-address
```{{copy}}

Set externalTrafficPolicy to Cluster. Preserve port 30080.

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

Terminal help: startexam help J9
