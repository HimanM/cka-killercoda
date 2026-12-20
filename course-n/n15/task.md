## N15 · Send canary traffic by header and weight

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

For store.lab, route requests carrying X-Track equal to preview to canary. Send all other requests to stable and canary in a 9 to 1 ratio. Both Services expose port 80 in shop.

**Question**

Give stable and canary weights for non-preview requests, reduced to the smallest integers

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N15.answer`

Select **Check** after solving. For details run `verifyexam N15`. Read the prompt again with `cat ~/N15.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Repeat the final request with the Up arrow. Weights describe a distribution over many requests. A few responses can all come from stable even when the route is correct.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare specific matches with the fallback rule. Test both a matching request and a near miss. For weighting, repeat requests and compare the trend since one response cannot prove a distribution.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP traffic splitting](https://gateway-api.sigs.k8s.io/guides/user-guides/traffic-splitting/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N15.answer`

```plain
9 1
```{{copy}}

**split.yaml**

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: split
  namespace: shop
spec:
  parentRefs:
    - name: edge
      sectionName: http
  hostnames:
    - store.lab
  rules:
    - matches:
        - headers:
            - type: Exact
              name: X-Track
              value: preview
      backendRefs:
        - name: canary
          port: 80
    - backendRefs:
        - name: stable
          port: 80
          weight: 9
        - name: canary
          port: 80
          weight: 1
```{{copy}}

**Check a distinctive backend response**

Use an isolated listener with no competing paths. The more specific header match directs preview requests. Services in this lab must return different identifying text. Substitute the actual proxy address.

```bash
alias k=kubectl
k apply -f split.yaml
k -n shop describe httproute split
curl -H 'Host: store.lab' -H 'X-Track: preview' http://10.0.0.40/
curl -H 'Host: store.lab' http://10.0.0.40/
```{{copy}}

Repeat the final request with the Up arrow. Weights describe a distribution over many requests. A few responses can all come from stable even when the route is correct.

</details>

Terminal help: `startexam help N15`
