## X17b · A route attaches to the wrong listener

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   The route is Accepted but ResolvedRefs is false with RefNotPermitted. It points at Service orders in data. Another team asks you to relax allowedRoutes.

**Question**

Permission kind and namespace authorizing the backend

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X17b.answer`

Select **Check** after solving. For details run `verifyexam X17b`. Read the prompt again with `cat ~/X17b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

allowedRoutes controls which routes may attach to a listener. ReferenceGrant authorizes a cross-namespace object reference in the destination namespace. A change to one cannot substitute for the other.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read Accepted separately from ResolvedRefs. A permitted route can still lack authorization to use a backend. Check the grant in the target namespace and restrict it to the required source kind and destination.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[ReferenceGrant](https://gateway-api.sigs.k8s.io/reference/api-types/referencegrant/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X17b.answer`

```plain
ReferenceGrant data
```{{copy}}

**Answer B   Find the permission boundary**

```bash
alias k=kubectl
k -n data get referencegrants -o yaml
k -n data get svc orders -o yaml
k -n shop get httproute store -o yaml
```{{copy}}

Use N9 to add a narrow ReferenceGrant in data from HTTPRoute in shop to Service orders. Check the Service port, current conditions and a TLS request using the intended hostname.

allowedRoutes controls which routes may attach to a listener. ReferenceGrant authorizes a cross-namespace object reference in the destination namespace. A change to one cannot substitute for the other.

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

Terminal help: `startexam help X17b`
