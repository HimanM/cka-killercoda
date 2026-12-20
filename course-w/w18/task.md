## W18 · Mount settings and select a single Secret key

### Supply a directory of public settings and expose only one Secret key to a consumer. The existing shop/app-config ConfigMap contains a key called mode. The existing db-secret holds DB_PASSWORD. Keep the credential out of logs.

Run Pod shop/settings with container app using busybox:1.36. Keep it running. Mount volume config read-only at /etc/app. Expose only DB_PASSWORD as an environment variable of the same name.

Select **Check** or run `verifyexam W18`.

<details><summary>Tip</summary>

Bulk import makes every suitable key available to that process. Use the individual reference above when the task restricts exposure.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace the exact key into the container’s environment or mounted path. Existing process environments do not refresh after a ConfigMap edit. Check the value in the replacement container.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configmaps**. Choose [Configure a Pod to Use a ConfigMap](https://kubernetes.io/docs/tasks/configure-pod-container/configure-pod-configmap/), then use Ctrl+F for `configMapKeyRef`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**settings.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: settings
  namespace: shop
spec:
  containers:
    - name: app
      image: busybox:1.36
      command: ["sleep", "3600"]
      env:
        - name: DB_PASSWORD
          valueFrom:
            secretKeyRef:
              name: db-secret
              key: DB_PASSWORD
      volumeMounts:
        - name: config
          mountPath: /etc/app
          readOnly: true
  volumes:
    - name: config
      configMap:
        name: app-config
```{{copy}}

```bash
alias k=kubectl
k apply --dry-run=server -f settings.yaml
k apply -f settings.yaml
k -n shop wait pod/settings --for=condition=Ready --timeout=90s
k -n shop describe pod settings
k -n shop exec settings -- cat /etc/app/mode
```{{copy}}

A successful dry run cannot prove the referenced key exists. Confirm readiness and use an application health signal to test the database. A mounted ConfigMap can refresh after a delay. The database password in the environment requires a new container to pick up a changed Secret.

**Alternative for an explicitly requested bulk import**

**under the target container**

```yaml
envFrom:
  - configMapRef:
      name: app-config
  - secretRef:
      name: db-secret
```{{copy}}

Bulk import makes every suitable key available to that process. Use the individual reference above when the task restricts exposure.

</details>

Terminal help: `startexam help W18`
