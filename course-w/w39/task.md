In namespace `limits-lab`, configure namespace defaults and immutable configuration:

- Create LimitRange `container-limits` for type `Container` with `defaultRequest` of `100m` CPU and `128Mi` memory, `default` limits of `250m` CPU and `256Mi` memory, and `max` limits of `500m` CPU and `512Mi` memory.
- Create immutable ConfigMap `app-config-v1` with `immutable` set to `true` and key `MODE` set to `prod`.
- Create Pod `worker` using image `busybox:1.36` running `sleep 3600` without an explicit `resources` block, mounting `app-config-v1` at `/etc/config`.
- Verify that Pod `worker` is `Ready`, receives the defaulted requests and limits, and reads `prod` from `/etc/config/MODE`.

Select **Check** when finished.

<details><summary>Tip</summary>

Create the LimitRange before creating Pod worker because default requests and limits are injected at admission time.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Understand that LimitRange admission applies default requests and limits only when a Pod is created without explicit resources, and pair it with an immutable ConfigMap mounted cleanly inside the container.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **limit ranges**. Choose [Limit Ranges](https://kubernetes.io/docs/concepts/policy/limit-range/), then use Ctrl+F for `defaultRequest`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Create the LimitRange and immutable ConfigMap first**

**limits-and-config.yaml**

```yaml
apiVersion: v1
kind: LimitRange
metadata:
  name: container-limits
  namespace: limits-lab
spec:
  limits:
    - type: Container
      defaultRequest:
        cpu: 100m
        memory: 128Mi
      default:
        cpu: 250m
        memory: 256Mi
      max:
        cpu: 500m
        memory: 512Mi
---
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config-v1
  namespace: limits-lab
immutable: true
data:
  MODE: prod
```{{copy}}

```bash
kubectl apply -f limits-and-config.yaml
```{{copy}}

**02   Create Pod worker without explicit resources**

**worker.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: worker
  namespace: limits-lab
spec:
  volumes:
    - name: cfg
      configMap:
        name: app-config-v1
  containers:
    - name: worker
      image: busybox:1.36
      command: [sh, -c, sleep 3600]
      volumeMounts:
        - name: cfg
          mountPath: /etc/config
```{{copy}}

```bash
kubectl apply -f worker.yaml
kubectl -n limits-lab wait pod/worker --for=condition=Ready --timeout=120s
kubectl -n limits-lab get pod worker -o jsonpath='{.spec.containers[0].resources}'
kubectl -n limits-lab exec worker -- cat /etc/config/MODE
```{{copy}}

</details>

Terminal help: startexam help W39
