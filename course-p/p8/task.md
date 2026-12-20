## P8 · Rehearse a Helm upgrade locally

Use the agent chart in P13 to create release scout in tools. Change its image tag to 1.28 and roll back to the original release. Prove the final image and revision.

Work from ~/cka-mock/release and preserve Helm history.

Select **Check** after solving. For details run `verifyexam P8`. Read the prompt again with `cat ~/P8.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

In the workerless test, Helm reported deployed and the Deployment had zero ready replicas. This exercise verifies release history. On a full cluster, wait for both replicas and verify application behavior.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect chart values, then the rendered Deployment. A client flag or chart version alone cannot prove the final replica count or image. Compare the release manifest with the running template. Use helm help for client-specific flags.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `replicas`. Confirm the Helm version and inspect the supplied chart values.

[helm upgrade](https://helm.sh/docs/helm/helm_upgrade/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/release
```{{copy}}

**Read the chart in three places**

Chart.yaml holds the package version 0.1.0 and informational appVersion 1.27. values.yaml sets one replica and image nginx:1.27. The templates directory consumes those values. The supplied lab.yaml overrides the replica count to two.

```bash
helm lint ./agent -f lab.yaml
helm template scout ./agent -n tools -f lab.yaml
helm install scout ./agent -n tools --create-namespace -f lab.yaml
helm upgrade scout ./agent -n tools -f lab.yaml \
  --set-string image.tag=1.28
helm get manifest scout -n tools --revision 2 | grep 'image:'
helm rollback scout 1 -n tools
helm history scout -n tools
kubectl -n tools get deploy scout \
  -o jsonpath='{.spec.template.spec.containers[0].image}{"\n"}'
```{{copy}}

**Actual release history in the lab**

Revision · Result after all three operations  

1   Install · Superseded. Two replicas from the file override. Image nginx:1.27.  

2   Upgrade · Superseded. The image tag became 1.28. The package version stayed 0.1.0.  

3   Rollback · Deployed. The Deployment template returned to nginx:1.27. History recorded a rollback to 1.  

**Check workload status separately**

```bash
kubectl -n tools get deploy,rs,pods
kubectl -n tools rollout status deploy/scout --timeout=60s
```{{copy}}

In the workerless test, Helm reported deployed and the Deployment had zero ready replicas. This exercise verifies release history. On a full cluster, wait for both replicas and verify application behavior.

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

Terminal help: `startexam help P8`
