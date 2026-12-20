## J1 · Network triage on one sheet

Client probe in tools cannot open web.shop on TCP 80. Decide what to inspect in the first two minutes. Assume the client image has wget and nslookup. Run each test from that client.

Repair the existing Service web in shop. Preserve port 80. Test from tools/probe.

Select **Check** after solving. For details run `verifyexam J1`. Read the prompt again with `cat ~/J1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read the labels in shop. Test from tools/probe.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop get pod web --show-labels
kubectl -n shop get svc web -o yaml
kubectl -n shop patch svc web --type=merge -p '{"spec":{"selector":{"app":"web"}}}'
kubectl -n shop get endpointslice
kubectl -n tools exec probe -- wget -T 3 -O- http://web.shop/
```{{copy}}

Alternatively, use kubectl -n shop edit svc web and set spec.selector.app to web. Keep port 80. The endpoint can appear before the Service starts forwarding. Retry the last request from the same client until it returns ok.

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

Terminal help: `startexam help J1`
