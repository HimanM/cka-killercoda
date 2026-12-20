## L27a · Which Service field changed?

Network 06   /   The rollout succeeded. The Service selector includes track=old while the current Pod template has track=stable.

Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe.

Select **Check** after solving. For details run `verifyexam L27a`. Read the prompt again with `cat ~/L27a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the Service selector with the labels on the live Pod.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop get pod catalog --show-labels
kubectl -n shop get svc catalog -o yaml
kubectl -n shop patch svc catalog --type=merge -p '{"spec":{"selector":{"track":"stable"}}}'
kubectl -n shop get endpointslice
kubectl -n tools exec probe -- wget -T 3 -O- http://catalog.shop/
```{{copy}}

Alternatively, use kubectl -n shop edit svc catalog and set spec.selector.track to stable. Keep port 80. The endpoint can appear before the Service starts forwarding. Retry the last request from the same client until it returns ok.

**Compare the EndpointSlice backend port and readiness**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
ports:
  - port: 8080
    protocol: TCP
endpoints:
  - addresses: ["10.244.2.8"]
    conditions:
      ready: true
```

</details>

Terminal help: `startexam help L27a`
