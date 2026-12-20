## P12 · Install a node component with Kustomize

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The platform team supplies the W11 node-agent DaemonSet. Deploy it in ops with a lab-specific environment variable and a CPU request of 25m. Use Kustomize without editing the supplied component.

**Question**

Which kubectl apply flag reads a Kustomization directory? Give its short form

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P12.answer`

Select **Check** after solving. For details run `verifyexam P12`. Read the prompt again with `cat ~/P12.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Verify the same container retained its image and command while gaining the variable and request. Confirm the expected number of eligible nodes before interpreting a zero desired count as success.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Render from the overlay directory and inspect final namespace, names and image. A valid base can still be referenced from the wrong relative path. Compare the base afterward to ensure it remains reusable.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `Bases and Overlays`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P12.answer`

```plain
-k
```{{copy}}

**Prepare the component directory**

Create a directory named component and save the W11 manifest as node-agent.yaml inside it. Add the two files below and ensure namespace ops exists.

**component/kustomization.yaml**

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
  - node-agent.yaml
patches:
  - path: agent-patch.yaml
```{{copy}}

**component/agent-patch.yaml**

```yaml
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: node-agent
  namespace: ops
spec:
  template:
    spec:
      containers:
        - name: agent
          env:
            - name: ENVIRONMENT
              value: lab
          resources:
            requests:
              cpu: 25m
```{{copy}}

**Render, check and install**

```bash
kubectl kustomize component > /tmp/node-agent.yaml
kubectl apply --dry-run=server -k component
kubectl apply -k component
kubectl -n ops rollout status daemonset/node-agent
kubectl -n ops get daemonset node-agent -o yaml
```{{copy}}

Verify the same container retained its image and command while gaining the variable and request. Confirm the expected number of eligible nodes before interpreting a zero desired count as success.

</details>

Terminal help: `startexam help P12`
