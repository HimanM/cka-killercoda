Create a local Helm chart named `agent` under `~/cka-mock/release/agent` along with a values override file `~/cka-mock/release/lab.yaml`:
- Configure `agent` as version `0.1.0` (`appVersion` `1.27`) with a `Deployment` template whose metadata name and `app` label use the release name.
- Default to `1` replica, container `app`, image `nginx:1.27`, and container port `80`.
- In `~/cka-mock/release/lab.yaml`, set `replicas` to `2`.

Work from `~/cka-mock/release` and create `agent/Chart.yaml`, `agent/values.yaml`, `agent/templates/deploy.yaml`, and `lab.yaml`.

Select **Check** when finished.

<details><summary>Tip</summary>

Save the final block as agent/templates/deploy.yaml. From the parent directory, run helm lint ./agent -f lab.yaml and helm template scout ./agent -n tools -f lab.yaml. Expect two replicas of nginx:1.27.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect chart values, then the rendered Deployment. A client flag or chart version alone cannot prove the final replica count or image. Compare the release manifest with the running template. Use helm help for client-specific flags.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `replicas`. Confirm the Helm version and inspect the supplied chart values.

[helm template](https://helm.sh/docs/helm/helm_template/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/release
```{{copy}}

```bash
mkdir -p agent/templates
vi agent/Chart.yaml
```{{copy}}

**agent/Chart.yaml**

```yaml
apiVersion: v2
name: agent
version: 0.1.0
appVersion: "1.27"
```{{copy}}

**agent/values.yaml**

```yaml
replicas: 1
image:
  repository: nginx
  tag: "1.27"
```{{copy}}

**lab.yaml**

```yaml
replicas: 2
```{{copy}}

```bash
vi agent/templates/deploy.yaml
```{{copy}}

**agent/templates/deploy.yaml**

```bash
apiVersion: apps/v1
kind: Deployment
metadata:
  name: {{ .Release.Name }}
  namespace: {{ .Release.Namespace }}
spec:
  replicas: {{ .Values.replicas }}
  selector:
    matchLabels:
      app: {{ .Release.Name }}
  template:
    metadata:
      labels:
        app: {{ .Release.Name }}
    spec:
      containers:
        - name: app
          image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"
          ports:
            - containerPort: 80
```{{copy}}

Save the final block as agent/templates/deploy.yaml. From the parent directory, run helm lint ./agent -f lab.yaml and helm template scout ./agent -n tools -f lab.yaml. Expect two replicas of nginx:1.27.

</details>

Terminal help: startexam help P13
