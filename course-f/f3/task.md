## F3 · A practice lab you can rebuild

On a fresh practice cluster, create a two-replica app, introduce two faults in the Service and repair them. Use a new shop namespace.

The two faults are already in Service front. Restore access to web on TCP 80 without replacing front.

Select **Check** after solving. For details run `verifyexam F3`. Read the prompt again with `cat ~/F3.txt`. Verify runtime behavior separately.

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

**Build the lab from the terminal**

Run one command at a time. Stop if the namespace already exists. The Service generator sets app=front. Change it to app=weeb to reproduce the selector typo.

```bash
alias k=kubectl
k config current-context
k get nodes -o wide
k create ns shop
k -n shop create deploy web --image=nginx:1.27 --port=80 --replicas=2
k -n shop rollout status deploy/web
k -n shop create service clusterip front --tcp=80:8081
k -n shop edit svc front
k -n shop get endpointslice -l kubernetes.io/service-name=front
```{{copy}}

**Find two independent defects**

Create a client in shop if one is absent. This exercise needs a worker that can pull the images, working CNI and DNS. Try the request before and after correcting each fault.

```bash
kubectl -n shop run probe --image=busybox:1.36 --restart=Never \
  --command -- sleep 3600
kubectl -n shop wait pod/probe --for=condition=Ready --timeout=90s
kubectl -n shop exec probe -- wget -T 3 -qO- http://front/
```{{copy}}

**Answer and evidence**

Edit the Service selector from app=weeb to app=web. Check EndpointSlices. The address appears, but the request still fails. Edit targetPort from 8081 to 80, retaining port 80. Expect the nginx page.

```bash
alias k=kubectl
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

Terminal help: `startexam help F3`
