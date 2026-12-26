In namespace `shop`, clients cannot reach Deployment `web` through Service `front`. Repair Service `front` in place so it routes TCP port `80` to container port `80` on the `web` Pods without replacing the Service.

Deployment `web` and Pod `probe` are already running in namespace `shop`; keep both intact.

Select **Check** when finished.

<details><summary>Tip</summary>

Make one correction at a time. A surviving fault teaches you which observation confirmed the first repair.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Verify the context and starting objects before counting an attempt. Reusing an old session can leave successful objects behind or trigger AlreadyExists. Course controls are explained in K20. The kubectl reference covers the terminal checks.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl quick reference**. Choose [kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/), then use Ctrl+F for `context`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Inspect the existing Service and its backends**

```bash
kubectl -n shop get svc front -o yaml
kubectl -n shop get pods --show-labels -o wide
kubectl -n shop get endpointslice -l kubernetes.io/service-name=front
```{{copy}}

Edit the Service selector from app=front to app=web. Check EndpointSlices. The address appears, but the request still fails. Edit targetPort from 8081 to 80, retaining port 80. Expect the nginx page.

```bash
alias k=kubectl
k -n shop edit svc front
k -n shop get endpointslice -l kubernetes.io/service-name=front
k -n shop edit svc front
k -n shop get svc front -o yaml
k -n shop exec probe -- wget -T 3 -O- http://front/
```{{copy}}

Make one correction at a time. A surviving fault teaches you which observation confirmed the first repair.

**Read object identity before editing a draft**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web
  namespace: shop
spec:
  containers:
    - name: web
      image: nginx:1.27
```

</details>

Terminal help: startexam help F3
