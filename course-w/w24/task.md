## W24 · A running process gets no requests

Restore traffic to studio/edge. The app serves HTTP /health on port 8080. Check eligibility for traffic every 7 seconds with a 2 second timeout and 3 consecutive failures. Keep the image, command and Service.

Select **Check** after solving. For details run `verifyexam W24`. Read the prompt again with `cat ~/W24.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the Ready condition separately from phase. The last events identify which operation the kubelet attempted.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the probe result in Events before changing a timer. A 404 proves a server answered on that port. Readiness controls endpoint eligibility, so success means both Ready and a published backend.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **Configure probes**. Choose [Configure Liveness, Readiness and Startup Probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/), then use Ctrl+F for `periodSeconds`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Reproduce the symptom**

```bash
kubectl -n studio get pods
kubectl -n studio describe pods -l app=edge
kubectl -n studio get endpointslice -o yaml
kubectl -n studio exec deploy/edge -- wget -qO- http://127.0.0.1:8080/health
```{{copy}}

Running with 0/1 Ready plus HTTP 404 means the server answered the check. The working local request narrows the fault to the path used by the kubelet. A readiness failure removes eligibility for ordinary Service traffic.

**02   Edit the existing app container**

```bash
kubectl -n studio edit deploy edge
```{{copy}}

**Replace readinessProbe under the app container**

```yaml
readinessProbe:
  httpGet:
    path: /health
    port: 8080
  periodSeconds: 7
  timeoutSeconds: 2
  failureThreshold: 3
```{{copy}}

```bash
kubectl -n studio rollout status deploy/edge
kubectl -n studio get endpointslice -o yaml
```{{copy}}

Look for conditions.ready set to true on the replacement endpoint. The container can recover eligibility without a process restart.

</details>

Terminal help: `startexam help W24`
