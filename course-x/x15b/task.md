## X15b · Policy directions and port translation

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   The frontend Service exposes 80 and sends to 8080. An ingress policy permits only TCP 80 on the server Pods. Direct access to 8080 fails from an otherwise eligible Pod.

**Question**

Transport and port to allow at the server Pod

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X15b.answer`

Select **Check** after solving. For details run `verifyexam X15b`. Read the prompt again with `cat ~/X15b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Replies to an allowed connection are implicitly permitted. Avoid adding a reverse-direction rule for arbitrary new connections just to permit the response.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace Service port to targetPort and then to the actual socket. A named target must match the container port name. Check the resolved port in the EndpointSlice before retrying from a client.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Service](https://kubernetes.io/docs/concepts/services-networking/service/), then use Ctrl+F for `targetPort`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X15b.answer`

```plain
TCP 8080
```{{copy}}

**Answer B   Inspect the receiving port**

```bash
kubectl -n shop get svc api -o yaml
kubectl -n shop describe netpol api-in
kubectl -n shop edit netpol api-in
```{{copy}}

Correct the ingress port to 8080 on the receiving Pod. Test the direct listener and the Service separately. Confirm a nonmatching client still fails.

Replies to an allowed connection are implicitly permitted. Avoid adding a reverse-direction rule for arbitrary new connections just to permit the response.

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

Terminal help: `startexam help X15b`
