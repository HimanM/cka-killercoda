**Written checkpoint.** No cluster resources are provisioned.

On an `HTTPRoute` attached to `Gateway` `edge` for host `app.example.com` in namespace `cka-gw`, configure rules to match `/health` only, route header `X-Version: beta` to `canary`, and split traffic `80`/`20` between `web` and `canary`. Identify the path match type for `/health` only and the field for proportional backend weighting.

### Question

Path match type for /health only, then the field for proportional backend distribution

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/G4.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Use k -n cka-gw edit httproute web-route. Keep exactly one rules key. Inspect Accepted, ResolvedRefs and both backend logs. The next two drills use this same baseline.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare specific matches with the fallback rule. Test both a matching request and a near miss. For weighting, repeat requests and compare the trend since one response cannot prove a distribution.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP traffic splitting](https://gateway-api.sigs.k8s.io/guides/user-guides/traffic-splitting/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/G4.answer`

```plain
Exact weight
```{{copy}}

**01   An exact path wins over a prefix**

**replace spec.rules**

```yaml
rules:
  - matches:
      - path: {type: Exact, value: /health}
    backendRefs:
      - name: api
        port: 80
  - backendRefs:
      - name: web
        port: 80
```{{copy}}

The first rule matches /health. Its child /health/live falls to the default prefix. Confirm the distinction in the backend logs.

**02   A header selects a preview**

**replace spec.rules**

```yaml
rules:
  - matches:
      - headers:
          - name: X-Version
            value: beta
    backendRefs:
      - name: canary
        port: 80
  - backendRefs:
      - name: web
        port: 80
```{{copy}}

**03   Split traffic within one rule**

**replace spec.rules**

```yaml
rules:
  - backendRefs:
      - name: web
        port: 80
        weight: 80
      - name: canary
        port: 80
        weight: 20
```{{copy}}

Use k -n cka-gw edit httproute web-route. Keep exactly one rules key. Inspect Accepted, ResolvedRefs and both backend logs. The next two drills use this same baseline.

</details>

Terminal help: startexam help G4
