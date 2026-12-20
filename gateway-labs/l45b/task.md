## L45b · Wrong identity and stale observations

Gateway 24   /   The route has generation 5 but its Accepted condition describes generation 3. It still says True.

Restore the original Envoy Gateway controller to one replica. Verify current-generation conditions and traffic on the new route. This lab reproduces a stalled controller by scaling it down. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L45b`. Read the prompt again with `cat ~/L45b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare observedGeneration with the current object generation and select the matching parent and controller. A previous success can outlive a failed edit. Retest the current rule through the intended listener.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Request flow`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n envoy-gateway-system scale deploy envoy-gateway --replicas=1
kubectl -n envoy-gateway-system rollout status deploy/envoy-gateway
```{{copy}}

**Check controller ownership and observed generation**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
status:
  conditions:
    - type: Accepted
      status: "True"
      observedGeneration: 3
```

</details>

Terminal help: `startexam help L45b`
