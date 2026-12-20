## P1 · Choose a Helm operation

The supplied chart directory is ./agent. Render it to /tmp/agent.yaml for namespace tools using values from lab.yaml. Then install the release scout in tools and confirm which settings are live.

Work from ~/cka-mock/release. Use the supplied chart and lab.yaml.

Select **Check** after solving. For details run `verifyexam P1`. Read the prompt again with `cat ~/P1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Defaults are overridden by values files, with the last conflicting file winning. Command-line overrides take precedence. Use --set-string for an identifier like 0012. Rendered manifests and computed values can contain Secrets.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect chart values, then the rendered Deployment. A client flag or chart version alone cannot prove the final replica count or image. Compare the release manifest with the running template. Use helm help for client-specific flags.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `replicas`. Confirm the Helm version and inspect the supplied chart values.

[helm list](https://helm.sh/docs/helm/helm_list/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/release
```{{copy}}

**Separate four things with similar names**

Term · Example and meaning  

Chart · ./agent is a directory containing Chart.yaml, templates and defaults. A repository reference can also identify a chart.  

Release · scout names one installation. The same chart may have many releases. Always specify the intended namespace.  

Chart version · --version selects a packaged chart from a repository. Its appVersion describes the application separately.  

Revision · Helm increments the release revision on changes. Use helm history to select a rollback target.  

**Render before writing to the cluster**

```bash
helm version
helm show chart ./agent
helm show values ./agent
helm lint ./agent -f lab.yaml
helm template scout ./agent -n tools -f lab.yaml > /tmp/agent.yaml
grep -E '^kind:|^  namespace:' /tmp/agent.yaml
```{{copy}}

If the task asks only for output, stop here. A template can render offline. The -n argument supplies the release namespace to the chart. Templates may still set another namespace explicitly or produce cluster-scoped objects.

**Install and inspect**

```bash
helm install scout ./agent -n tools --create-namespace -f lab.yaml
helm list -n tools
helm status scout -n tools
helm get values scout -n tools --all
kubectl -n tools get pods,svc
```{{copy}}

Defaults are overridden by values files, with the last conflicting file winning. Command-line overrides take precedence. Use --set-string for an identifier like 0012. Rendered manifests and computed values can contain Secrets.

**Compare the rendered Deployment with release history**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  replicas: 2
  template:
    spec:
      containers:
        - name: nginx
          image: nginx:1.28
```

</details>

Terminal help: `startexam help P1`
