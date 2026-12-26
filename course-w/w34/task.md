Recreate standalone Pod `banner` in namespace `studio`:
- Set environment variable `REGION` to `east` on container `app` so it prints `east` at startup.
- Keep image `busybox:1.36`, the existing shell command, and the `track` label.
- Ensure Pod `banner` stays `Running` and Ready.

Select **Check** when finished.

<details><summary>Tip</summary>

Find the owner first. Changing an unmanaged Pod and changing a controller template are different operations.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A standalone Pod has no controller to produce its replacement. Preserve its required labels and command when changing an immutable environment entry.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **define environment variables for a container**. Choose [Define Environment Variables for a Container](https://kubernetes.io/docs/tasks/inject-data-application/define-environment-variable-container/), then use Ctrl+F for `env`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Confirm the starting state**

```bash
kubectl -n studio logs banner
kubectl -n studio get pod banner \
  -o jsonpath='{.metadata.ownerReferences}'
kubectl -n studio get pod banner -o yaml
```{{copy}}

The original container expands REGION in its shell. Leave the variable reference intact. A short clean manifest avoids copying the original UID, node assignment or projected token.

**banner.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: banner
  namespace: studio
  labels: {track: live}
spec:
  containers:
    - name: app
      image: busybox:1.36
      command: [sh, -c, 'echo "$REGION"; sleep 3600']
      env:
        - {name: REGION, value: east}
```{{copy}}

```bash
kubectl -n studio delete pod banner
kubectl apply -f banner.yaml
kubectl -n studio wait pod/banner --for=condition=Ready --timeout=90s
kubectl -n studio logs banner
kubectl -n studio exec banner -- printenv REGION
```{{copy}}

Both results should read east. The sleep keeps the process available for the environment check.

</details>

Terminal help: startexam help W34
