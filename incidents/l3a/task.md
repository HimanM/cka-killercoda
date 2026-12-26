In namespace `shop`, container `app` in Deployment `checkout` restarted after a command edit. Save its previous container log to `~/previous.log`, then repair Deployment `checkout` so both containers (`app` and `sidecar`) become `Ready` while keeping their names and images (`busybox:1.36`).

Capture the previous log into `~/previous.log` before replacing the failing Pod.

Select **Check** when finished.

<details><summary>Tip</summary>

Look for the previous container instance.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the restarting container from its status. Read the previous instance quickly, then compare its last termination reason and exit code. Capture only the requested stream in the answer file.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl logs**. Choose [kubectl logs](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/), then use Ctrl+F for `previous`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop logs deploy/checkout -c app --previous > ~/previous.log
cat ~/previous.log
kubectl -n shop get deploy checkout -o yaml
```{{copy}}

The app command prints config-missing and exits with code 12. No missing ConfigMap is involved. Replace only the app command with ["sleep", "7200"]. Keep both images and the sidecar intact.

```bash
kubectl -n shop edit deploy checkout
kubectl -n shop rollout status deploy/checkout --timeout=120s
kubectl -n shop get pods -l app=checkout
```{{copy}}

Expect 2/2 Ready. The old Pod’s previous log disappears when that Pod is removed.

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

Terminal help: startexam help L3a
