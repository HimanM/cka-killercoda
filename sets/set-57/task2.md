## B8 · Replace a broken Helm release

The disposable release courier in courier-lab was installed from the wrong chart. Uninstall it, then install the supplied agent chart under the same release name. Use lab.yaml and override image.tag to the string 1.29. Keep the namespace and verify that two replicas are available.

Use ~/cka-mock/release. Inspect the installed release before replacing it.

Select **Check** after solving. For details run `verifyexam B8`. Read the prompt again with `cat ~/B8.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the standard Kubernetes playground. Skip startexam in an automatic scenario. An uninstall is appropriate here because the assignment explicitly requires it and the original chart contains only disposable configuration.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare Helm history, the manifest of the attempted revision and the live Deployment. A rejected update can appear in history while the previous workload keeps running. Verify the intended release status and live image separately.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `revision`. Confirm the Helm version and inspect the supplied chart values.

[helm rollback](https://helm.sh/docs/helm/helm_rollback/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Check ownership and impact**

```bash
startexam B8
cd ~/cka-mock/release
helm list -n courier-lab
helm get manifest courier -n courier-lab
helm history courier -n courier-lab
k -n courier-lab get deploy,svc,pvc
```{{copy}}

The starter release is a disposable chart with a single ConfigMap. Record its name before removal. No persistent storage is part of this exercise. Check that the intended scope is courier-lab.

**02   Preview the replacement**

```bash
helm lint ./agent -f lab.yaml
helm template courier ./agent -n courier-lab -f lab.yaml \
  --set-string image.tag=1.29
```{{copy}}

Confirm the name, target namespace, image and replica count in the rendered Deployment. The task explicitly requires replacement. Using upgrade would preserve release history and fail the fresh-install requirement.

**03   Replace and verify**

```bash
helm uninstall courier -n courier-lab
helm install courier ./agent -n courier-lab -f lab.yaml \
  --set-string image.tag=1.29
helm history courier -n courier-lab
k -n courier-lab rollout status deploy/courier --timeout=180s
k -n courier-lab get cm,deploy
verifyexam B8
```{{copy}}

Expect the old ConfigMap to be gone and the new release to be at revision one. Confirm two available replicas. Chart metadata may still show a different application version from the effective image.

Use the standard Kubernetes playground. Skip startexam in an automatic scenario. An uninstall is appropriate here because the assignment explicitly requires it and the original chart contains only disposable configuration.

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

Terminal help: `startexam help B8`
