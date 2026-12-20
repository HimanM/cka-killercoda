## G4 · Design matches before assigning weights

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Test three independent changes to G2. Replace only spec.rules for each attempt. Keep the same Route, hostname and parent. Before testing each change, read the latest parent conditions.

**Question**

Path match type for /health only, then the field for proportional backend distribution

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/G4.answer`

Select **Check** after solving. For details run `verifyexam G4`. Read the prompt again with `cat ~/G4.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help G4`
