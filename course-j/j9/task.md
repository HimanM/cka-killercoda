## J9 · NodePort works on one address only

The external tester reaches w1:30080 but fails on w2. From w1, localhost:30080 also fails. Determine which result matters and how to repair the affected external path.

In drill, make the original NodePort 30080 serve through either node. Keep one backend on the worker. Test the control-plane node address from the Ubuntu host. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam J9`. Read the prompt again with `cat ~/J9.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help J9`
