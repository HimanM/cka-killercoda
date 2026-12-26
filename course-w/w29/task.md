Repair `~/health.yaml` and create Pod `health` in namespace `studio`:
- Preserve container `app`, image `nginx:1.27`, and both existing `periodSeconds` settings.
- Configure `readinessProbe` (`exec`) to check `/etc/nginx/nginx.conf` using command `test`, `-f`, `/etc/nginx/nginx.conf`.
- Configure `livenessProbe` (`tcpSocket`) on port `80`.
- Leave the corrected `~/health.yaml` file in place.

Select **Check** when finished.

<details><summary>Tip</summary>

A strict decoding error concerns the structure of the submitted object. Container logs are useful only after creation.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Look up the handler beneath each probe. An exec handler receives an argument array and a TCP socket takes the port directly.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configure liveness, readiness and startup probes**. Choose [Configure Liveness, Readiness and Startup Probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/), then use Ctrl+F for `tcpSocket`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Find the invalid fields**

```bash
kubectl apply --dry-run=server --validate=strict -f ~/health.yaml
kubectl explain pod.spec.containers.readinessProbe.exec
kubectl explain pod.spec.containers.livenessProbe.tcpSocket
vi ~/health.yaml
```{{copy}}

Replace cmd with command. Remove the extra socket level under tcpSocket. Preserve the existing periodSeconds fields at the probe level.

**Corrected container fields**

```yaml
readinessProbe:
  exec:
    command: [test, -f, /etc/nginx/nginx.conf]
  periodSeconds: 4
livenessProbe:
  tcpSocket:
    port: 80
  periodSeconds: 8
```{{copy}}

**02   Verify schema and behavior**

```bash
kubectl apply --dry-run=server --validate=strict -f ~/health.yaml
kubectl apply -f ~/health.yaml
kubectl -n studio wait pod/health --for=condition=Ready --timeout=90s
kubectl -n studio describe pod health
```{{copy}}

A successful dry run validates the fields. A Ready Pod demonstrates that the readiness command succeeds inside this image. Check restart count again after two liveness intervals.

</details>

Terminal help: startexam help W29
