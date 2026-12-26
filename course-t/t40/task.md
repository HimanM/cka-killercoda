Deployment `queue-worker` in namespace `worker-lab` keeps restarting in `CrashLoopBackOff`.

- Diagnose why the container exits and fix the configuration so both replicas run `Ready`.
- Do not change the container command or image (`busybox:1.36`).

Select **Check** when finished.

<details><summary>Tip</summary>

Read container logs from queue-worker and compare the ConfigMap keys against the expected file path.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

CrashLoopBackOff indicates the container process starts and exits with a non-zero code. Always check container logs and compare the expected file path against the mounted ConfigMap keys before modifying commands.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configure a pod to use a configmap**. Choose [Configure a Pod to Use a ConfigMap](https://kubernetes.io/docs/tasks/configure-pod-container/configure-pod-configmap/), then use Ctrl+F for `items`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect container logs and the ConfigMap mount**

```bash
kubectl -n worker-lab get pods
kubectl -n worker-lab logs deploy/queue-worker --previous
kubectl -n worker-lab get cm worker-cfg -o yaml
kubectl -n worker-lab get deploy queue-worker -o yaml
```{{copy}}

Logs report `ERROR: missing /etc/worker/app.conf`, while ConfigMap `worker-cfg` defines key `settings.conf`.

**Option A: map the key to app.conf in the Deployment volume (or rename key in ConfigMap)**

```yaml
volumes:
  - name: cfg
    configMap:
      name: worker-cfg
      items:
        - key: settings.conf
          path: app.conf
```{{copy}}

**02   Apply the fix and confirm both replicas stabilize**

```bash
kubectl -n worker-lab patch deploy queue-worker --type=merge -p '{"spec":{"template":{"spec":{"volumes":[{"name":"cfg","configMap":{"name":"worker-cfg","items":[{"key":"settings.conf","path":"app.conf"}]}}]}}}}'
kubectl -n worker-lab rollout status deploy/queue-worker
kubectl -n worker-lab get pods
```{{copy}}

</details>

Terminal help: startexam help T40
