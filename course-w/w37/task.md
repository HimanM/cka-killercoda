Create Pod `portal` in namespace `init-lab` with a shared `emptyDir` volume named `web-content`:

- Add init container `prepare` using image `busybox:1.36` that writes `<h1>Ready</h1>` to `index.html` inside volume `web-content`.
- Add main container `web` using image `nginx:1.27` exposing container port `80` and mounting volume `web-content` at `/usr/share/nginx/html`.
- Verify that Pod `portal` is `Ready` and serves `<h1>Ready</h1>` from `/usr/share/nginx/html/index.html`.

Select **Check** when finished.

<details><summary>Tip</summary>

An init container must write the file and exit 0 before the main nginx container starts serving from the same emptyDir volume.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Use initContainers with a shared emptyDir volume to prepare content on disk before the main application container starts, ensuring the main container mounts the same volume at its expected serving path.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **init containers**. Choose [Init Containers](https://kubernetes.io/docs/concepts/workloads/pods/init-containers/), then use Ctrl+F for `initContainers`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Create Pod portal with an init container and shared emptyDir**

**portal.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: portal
  namespace: init-lab
spec:
  volumes:
    - name: web-content
      emptyDir: {}
  initContainers:
    - name: prepare
      image: busybox:1.36
      command: [sh, -c, 'echo "<h1>Ready</h1>" > /work/index.html']
      volumeMounts:
        - name: web-content
          mountPath: /work
  containers:
    - name: web
      image: nginx:1.27
      ports:
        - containerPort: 80
      volumeMounts:
        - name: web-content
          mountPath: /usr/share/nginx/html
```{{copy}}

```bash
kubectl apply -f portal.yaml
kubectl -n init-lab wait pod/portal --for=condition=Ready --timeout=120s
kubectl -n init-lab exec portal -c web -- cat /usr/share/nginx/html/index.html
```{{copy}}

</details>

Terminal help: startexam help W37
