## W25 · A healthy server keeps restarting

Stabilize Deployment edge in studio. Use TCP 8080 to detect a dead process every 9 seconds with timeout 2 and failure threshold 4. Keep its original traffic check, image and command.

Select **Check** after solving. For details run `verifyexam W25`. Read the prompt again with `cat ~/W25.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Separate a process exit from a kubelet-initiated restart. The Events section can show both the failed check and the subsequent kill.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the port in the refusal with the actual listener. Look for Killing after repeated failures. A passing TCP check means a connection opened, so keep a separate HTTP readiness check for application behavior.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **Configure probes**. Choose [Configure Liveness, Readiness and Startup Probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/), then use Ctrl+F for `tcpSocket`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Distinguish restart from removal from traffic**

```bash
kubectl -n studio get pods -o wide
kubectl -n studio describe pods -l app=edge
kubectl -n studio get deploy edge -o yaml
```{{copy}}

The workload listens on 8080. A connection refusal on 8099 followed by Killing explains the rising restart count. Changing readiness would leave the restart loop in place. Keep readiness separate so it can still test HTTP.

**02   Replace the failing check in the template**

```bash
kubectl -n studio edit deploy edge
```{{copy}}

**Under spec.template.spec.containers, on app**

```yaml
livenessProbe:
  tcpSocket:
    port: 8080
  periodSeconds: 9
  timeoutSeconds: 2
  failureThreshold: 4
```{{copy}}

```bash
kubectl -n studio rollout status deploy/edge
kubectl -n studio get pods -w
```{{copy}}

Follow the new Pod name through at least four checks and stop the watch with Ctrl+C. A stable restart count and a Ready container are independent observations. A TCP connection alone cannot verify the response body.

</details>

Terminal help: `startexam help W25`
