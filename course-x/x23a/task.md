## X23a · Startup failures and blocked maintenance

A   A new version needs 95 seconds to start. Liveness kills it after 30 seconds. Under spec.template.spec.containers, add a startup probe for /started on 8080 with a nominal two-minute allowance. Preserve the running-state checks.

Repair Deployment api. The grader checks the probe configuration. This nginx stand-in serves the existing root checks only.

Select **Check** after solving. For details run `verifyexam X23a`. Read the prompt again with `cat ~/X23a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The eviction budget applies to voluntary disruption. It cannot prevent an involuntary node outage. A scale command creates desired capacity and a readiness check proves usable capacity.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Multiply the period by the failure threshold and compare that window with the slowest boot. A startup gate postpones liveness until initialization succeeds while preserving fast failure detection later.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **Configure probes**. Choose [Configure Liveness, Readiness and Startup Probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/), then use Ctrl+F for `startupProbe`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Answer A   Protect initialization**

```bash
alias k=kubectl
k -n shop edit deploy api
```{{copy}}

**inside the existing application container**

```yaml
startupProbe:
  httpGet:
    path: /started
    port: 8080
  periodSeconds: 5
  failureThreshold: 24
```{{copy}}

```bash
alias k=kubectl
k -n shop rollout status deploy/api --timeout=180s
k -n shop get pods -l app=api
```{{copy}}

The startup probe gates liveness and readiness until it succeeds. Verify restarts stop increasing. The process must implement the selected path.

</details>

Terminal help: `startexam help X23a`
