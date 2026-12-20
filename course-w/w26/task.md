## W26 · Give a slow application time to start

The studio/edge process needs 12 seconds to initialize. Allow roughly 40 seconds for startup using /health on port 8080, a 4 second interval and 1 second timeout. Preserve the fast steady-state checks and the container command.

Select **Check** after solving. For details run `verifyexam W26`. Read the prompt again with `cat ~/W26.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The time budget belongs to initialization. Increasing the running application’s failure threshold would also slow detection of a real outage.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Multiply the period by the failure threshold and compare that window with the slowest boot. A startup gate postpones liveness until initialization succeeds while preserving fast failure detection later.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **Configure probes**. Choose [Configure Liveness, Readiness and Startup Probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/), then use Ctrl+F for `startupProbe`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Compare the startup delay and failure budget**

```bash
kubectl -n studio get deploy edge -o yaml
kubectl -n studio describe pods -l app=edge
```{{copy}}

Look at the initial sleep and the repeated connection refusals. Two failed checks at a three-second interval can kill this process before it listens. Gate the existing checks until the first successful startup response.

**02   Add a sibling of livenessProbe**

```bash
kubectl -n studio edit deploy edge
```{{copy}}

**Under the existing app container**

```yaml
startupProbe:
  httpGet:
    path: /health
    port: 8080
  periodSeconds: 4
  timeoutSeconds: 1
  failureThreshold: 10
```{{copy}}

```bash
kubectl -n studio rollout status deploy/edge --timeout=120s
kubectl -n studio get pods
kubectl -n studio describe pods -l app=edge
```{{copy}}

Ten attempts at a four-second period give a nominal 40-second budget. The first success enables the normal checks immediately. Initial warnings can be expected. Watch the newest Pod for readiness and a stable restart count.

</details>

Terminal help: `startexam help W26`
