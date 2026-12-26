Update Deployment `api-server` in namespace `hardened` in place:

- Set `automountServiceAccountToken` to `false` and `terminationGracePeriodSeconds` to `45`.
- Set `runAsNonRoot` to `true`, `runAsUser` to `1000`, `readOnlyRootFilesystem` to `true`, `allowPrivilegeEscalation` to `false`, and drop `ALL` Linux capabilities.
- Mount an `emptyDir` volume at `/tmp`.
- Add a `preStop` exec lifecycle hook that sleeps for `5` seconds.
- Verify that Deployment `api-server` rolls out `Ready` and runs with user ID `1000`.

Select **Check** when finished.

<details><summary>Tip</summary>

A read-only root filesystem blocks writes to /tmp unless an emptyDir volume is mounted there; keep the existing container command so httpd serves /tmp/www.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Combine non-root execution, capability dropping, privilege escalation blocking, and a read-only root filesystem with an emptyDir mount for writable scratch paths plus a preStop hook for graceful termination.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **security context**. Choose [Configure a Security Context for a Pod or Container](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/), then use Ctrl+F for `readOnlyRootFilesystem`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect the existing Deployment and patch security, volume, and lifecycle settings**

```bash
kubectl -n hardened get deployment api-server -o yaml
```{{copy}}

**hardening-patch.yaml**

```yaml
spec:
  template:
    spec:
      automountServiceAccountToken: false
      terminationGracePeriodSeconds: 45
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
      volumes:
        - name: tmp-dir
          emptyDir: {}
      containers:
        - name: api-server
          securityContext:
            readOnlyRootFilesystem: true
            allowPrivilegeEscalation: false
            capabilities:
              drop: [ALL]
          volumeMounts:
            - name: tmp-dir
              mountPath: /tmp
          lifecycle:
            preStop:
              exec:
                command: [sleep, "5"]
```{{copy}}

```bash
kubectl -n hardened patch deployment api-server --patch-file hardening-patch.yaml
kubectl -n hardened rollout status deployment/api-server
kubectl -n hardened exec deploy/api-server -- id -u
```{{copy}}

</details>

Terminal help: startexam help W40
