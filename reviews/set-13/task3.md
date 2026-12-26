**Written checkpoint.** No cluster resources are provisioned.

An `HTTPRoute` was accepted by the API server, but no requests reach the backend. Its status reports `Accepted=True` and `ResolvedRefs=False` with reason `BackendNotFound` for `Service` `web`. Identify the backend kind and name to inspect.

Parent status reports `Accepted=True` and `ResolvedRefs=False` with reason `BackendNotFound` for `Service` `web`.

### Question

Accepted=True and ResolvedRefs=False with BackendNotFound for web. Which backend kind and name should be checked?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/G8.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Do not edit status. After a spec edit, match observedGeneration to the new generation and repeat the original request.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare observedGeneration with the current object generation and select the matching parent and controller. A previous success can outlive a failed edit. Retest the current rule through the intended listener.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Request flow`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/G8.answer`

```plain
Service web
```{{copy}}

**observed fields only**

```yaml
metadata:
  generation: 3
status:
  parents:
    - parentRef:
        name: edge
        sectionName: http
      controllerName: gateway.envoyproxy.io/gatewayclass-controller
      conditions:
        - type: Accepted
          status: "True"
          observedGeneration: 3
        - type: ResolvedRefs
          status: "False"
          reason: BackendNotFound
          observedGeneration: 3
```{{copy}}

**01   Read all three identifiers**

The parent is edge, its section is http and Envoy supplied the observation. Generation 3 matches the edited route. The attachment is current. A missing backend is now the first reported fault.

```bash
alias k=kubectl
k -n cka-gw get httproute web-route -o yaml
k -n cka-gw get svc web -o yaml
k -n cka-gw get endpointslice -l kubernetes.io/service-name=web -o wide
```{{copy}}

**02   Choose the next action**

Signal · Interpretation  

BackendNotFound · Confirm the referenced kind, namespace, name and Service port. Fix the typo, then check the updated condition.  

RefNotPermitted · Create or request a `ReferenceGrant` in the target namespace permitting the route's namespace.  

No fresh conditions · Read the class, controller replica count, image, watch scope and logs. Check whether the implementation owns this route.  

Resolved, still no HTTP · Inspect the proxy, application logs, endpoint readiness and policy. Test a matching host.  

Do not edit status. After a spec edit, match observedGeneration to the new generation and repeat the original request.

</details>

Terminal help: startexam help G8
