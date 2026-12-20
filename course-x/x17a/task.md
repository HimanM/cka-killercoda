## X17a · A route attaches to the wrong listener

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   Gateway edge in shop has HTTP listener public and HTTPS listener secure. HTTPRoute store attaches to public. Move only that route to secure without creating a new Gateway.

**Question**

Parent reference field and listener name to use

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X17a.answer`

Select **Check** after solving. For details run `verifyexam X17a`. Read the prompt again with `cat ~/X17a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

allowedRoutes controls which routes may attach to a listener. ReferenceGrant authorizes a cross-namespace object reference in the destination namespace. A change to one cannot substitute for the other.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the exact parent status entry, listener name, allowed namespace and overlapping hostnames. An attachment failure occurs before backend routing. Recheck Accepted for the same listener after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X17a.answer`

```plain
sectionName secure
```{{copy}}

**Answer A   Patch one parent reference**

```bash
alias k=kubectl
k -n shop get gateway edge -o yaml
k -n shop get httproute store -o yaml
k -n shop patch httproute store --type=json -p='[
  {"op":"test","path":"/spec/parentRefs/0/sectionName","value":"public"},
  {"op":"replace","path":"/spec/parentRefs/0/sectionName","value":"secure"}
]'
k -n shop describe httproute store
```{{copy}}

Confirm that the first reference names edge, the hostname intersects the listener’s hostname, the route type is allowed and the TLS Secret is usable. Check current Accepted and ResolvedRefs for the right parent.

**Follow the parent listener and backend Service port**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  parentRefs:
    - name: edge
      sectionName: http
  rules:
    - backendRefs:
        - name: api
          port: 80
```

</details>

Terminal help: `startexam help X17a`
