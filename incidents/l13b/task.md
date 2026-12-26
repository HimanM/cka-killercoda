In namespace `shop`, Deployment `init-shop` is stuck in `Init:0/1` because init container `init` polls Service `db` on the wrong port. Update init container `init` to use the actual port exposed by Service `db` so the main container starts and becomes `Ready`.

Inspect Service `db` and the logs of init container `init` in namespace `shop` before updating Deployment `init-shop`.

Select **Check** when finished.

<details><summary>Tip</summary>

Look at the Service frontend, not the backend port.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check initContainerStatuses and logs for the first unmet prerequisite. Verify the dependency’s Service port from the client namespace. The main process cannot start until initialization succeeds.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug pods**. Choose [Debug Running Pods](https://kubernetes.io/docs/tasks/debug/debug-application/debug-running-pod/), then use Ctrl+F for `init`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop get svc db
kubectl -n shop edit deploy init-shop
```{{copy}}

Change db:8081 to db:80 in the initializer.

**Find the failed container before reading previous logs**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
status:
  containerStatuses:
    - name: api
      restartCount: 4
      lastState:
        terminated:
          reason: Error
          exitCode: 1
```

</details>

Terminal help: startexam help L13b
