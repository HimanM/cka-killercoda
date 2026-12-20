## q16 · Release handoff

Install ./agent as beacon using lab.yaml in release-lab. Override image.tag as the string 1.28. Confirm two replicas and nginx:1.28. Do not uninstall between questions.

Work from ~/cka-mock/release. Use the starter chart there. Use a fresh lab for a new attempt.

`cd ~/cka-mock/release`

Select **Check** after solving. For details run `verifyexam q16`. Read the prompt again with `cat ~/q16.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 4. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect chart values, then the rendered Deployment. A client flag or chart version alone cannot prove the final replica count or image. Compare the release manifest with the running template. Use helm help for client-specific flags.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `replicas`. Confirm the Helm version and inspect the supplied chart values.

[helm get values](https://helm.sh/docs/helm/helm_get_values/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

01   Install and read what Helm stored

```bash
helm install beacon ./agent -n release-lab -f lab.yaml \
  --set-string image.tag=1.28
helm get values beacon -n release-lab
helm get manifest beacon -n release-lab | grep -E 'replicas:|image:'
```{{copy}}

The values should include two replicas and the string tag 1.28. Check that the manifest actually uses both. A successful installation message alone cannot prove the chart consumed your values.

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

Terminal help: `startexam help q16`
