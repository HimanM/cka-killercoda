## X23a · Startup failures and blocked maintenance

### A   Deployment shop/api needs 95 seconds to initialize. Liveness currently interrupts startup. Add an HTTP startup probe for /started on port 8080 with a nominal two-minute allowance.

Preserve the existing readiness and liveness checks. Restore both replicas.

Select **Check** or run `verifyexam X23a`.

<details><summary>Tip</summary>

Compare the probe failure window with the time needed for initialization. A new Pod may be Running long before it is Ready.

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
k -n shop rollout status deploy/api --timeout=300s
k -n shop get pods -l app=api
```{{copy}}

The startup probe gates liveness and readiness until it succeeds. Verify restarts stop increasing. Each new Pod waits 95 seconds before serving HTTP. A rolling update can initialize the replicas in sequence.

</details>

Terminal help: `startexam help X23a`
