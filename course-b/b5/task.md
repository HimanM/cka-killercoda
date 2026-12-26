On cluster context `kind-exam` (environment file `~/fault/env`), cluster Pod networking is working, but a newly exposed Service `site` in namespace `drill` cannot be reached on port `80`. Identify the missing Service-forwarding component on `exam-control-plane` and restore it without modifying the application.

This single-node `kind` cluster runs only `exam-control-plane` in context `kind-exam` (environment file `~/fault/env`). Restore `kube-proxy` placement on `exam-control-plane` and prove Pod `probe` in namespace `drill` can reach Service `site` on port `80` while leaving the application intact.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect the DaemonSet scheduling constraints on the affected node.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

From the same client compare a Pod IP with the Service IP. If only the virtual address fails, check the node’s proxy or replacement agent. Port forwarding bypasses that normal data path.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `kube-proxy`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Source `~/fault/env` and confirm context `kind-exam` first.

```bash
kubectl -n kube-system edit ds kube-proxy
kubectl -n kube-system rollout status ds/kube-proxy
kubectl -n drill exec probe -- wget -O- http://site/
```{{copy}}

Remove the injected drill.invalid/pool or kubernetes.io/hostname constraint. Keep the operating system selector.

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

Terminal help: startexam help B5
