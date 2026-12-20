## N11 · Debug a Gateway from its status

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The Gateway has an address. Requests return 404 through the proxy, but direct requests to the backend at /health succeed. The public URL must remain /api/health.

**Question**

Which HTTP request header selects the virtual host and which route field lists names?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N11.answer`

Select **Check** after solving. For details run `verifyexam N11`. Read the prompt again with `cat ~/N11.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A rewrite changes the upstream request. A redirect returns a new location to the client. Keep the two filters in separate rules. Recheck acceptance and verify the backend now receives /health.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare observedGeneration with the current object generation and select the matching parent and controller. A previous success can outlive a failed edit. Retest the current rule through the intended listener.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Request flow`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N11.answer`

```plain
Host hostnames
```{{copy}}

**Inspect status before editing**

```bash
kubectl get gatewayclass public -o yaml
kubectl -n shop describe gateway edge
kubectl -n shop get httproute store -o yaml
kubectl -n shop get svc api -o yaml
kubectl -n shop get endpointslice -l kubernetes.io/service-name=api
```{{copy}}

Signal · Decision  

No status at all · Check the class controllerName and running controller. An installed schema can store an unreconciled resource.  

Programmed=False · Read listener conditions, certificate references and provisioning messages. Check observedGeneration.  

Accepted=False · Inspect parent namespace, sectionName, host intersection, allowedRoutes and compatible listener protocol.  

ResolvedRefs=False · Read the reason. Check the Service name, port, kind and any cross-namespace grant.  

All current and true · Test the exact hostname and path. Compare direct backend requests and proxy logs.  

**Worked repair for an upstream 404**

The backend access log shows /api/health returning 404 while /health succeeds. If the controller supports URLRewrite, add this filters field beside backendRefs in the PathPrefix /api rule.

**rule fragment**

```yaml
filters:
  - type: URLRewrite
    urlRewrite:
      path:
        type: ReplacePrefixMatch
        replacePrefixMatch: /
```{{copy}}

A rewrite changes the upstream request. A redirect returns a new location to the client. Keep the two filters in separate rules. Recheck acceptance and verify the backend now receives /health.

</details>

Terminal help: `startexam help N11`
