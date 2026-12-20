## L18a · Argo CD packaging decisions

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 26   /   Release cd is deployed but the requested number of server replicas is missing. The team used an unrecognized values key.

**Question**

Which three-word Helm command shows the deployed manifests?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L18a.answer`

Select **Check** after solving. For details run `verifyexam L18a`. Read the prompt again with `cat ~/L18a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare Helm history, the manifest of the attempted revision and the live Deployment. A rejected update can appear in history while the previous workload keeps running. Verify the intended release status and live image separately.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `revision`. Confirm the Helm version and inspect the supplied chart values.

[helm history](https://helm.sh/docs/helm/helm_history/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L18a.answer`

```plain
helm get manifest
```{{copy}}

```bash
helm get values cd -n argocd -a | less
helm get manifest cd -n argocd | less
helm history cd -n argocd
```{{copy}}

Compare the stored values with helm show values for the exact chart version. Locate the owning workload and correct key. Render the adjusted release, inspect replicas and any autoscaler, then upgrade only when requested. Check revision and live rollout.

</details>

Terminal help: `startexam help L18a`
