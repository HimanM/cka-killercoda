## P14 · Check Helm syntax in twenty seconds

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A command copied from an older lab returns unknown flag: --all. Locate release pilot4 in any namespace, inspect its history and show both user-set values and effective chart values.

**Question**

Give the short Helm flag for searching all namespaces and the command word used for revision records

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P14.answer`

Select **Check** after solving. For details run `verifyexam P14`. Read the prompt again with `cat ~/P14.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the installed client instead of memorizing a version assumption. A flag can exist on one subcommand and fail on another. Keep values and rendered Secret data private.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect chart values, then the rendered Deployment. A client flag or chart version alone cannot prove the final replica count or image. Compare the release manifest with the running template. Use helm help for client-specific flags.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `replicas`. Confirm the Helm version and inspect the supplied chart values.

[helm list](https://helm.sh/docs/helm/helm_list/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P14.answer`

```plain
-A history
```{{copy}}

**First check the exact command’s help**

```bash
helm version --short
helm list --help
helm list -A --filter '^pilot4$'
helm history pilot4 -n ops
helm get values pilot4 -n ops
helm get values pilot4 -n ops --all
```{{copy}}

The final three commands assume the list located pilot4 in ops. A release name is unique within its namespace. If the release is deployed, the list command above works on both tested versions.

**Two clients, same cluster**

Operation · Observed or documented behavior  

Helm 3.19.0 list · The default status selection includes deployed and failed releases. To include other states, helm list -A --all worked in the lab.  

Helm 4.0.5 list · All states are included by default. helm list -A --all returned unknown flag. Remove --all for this subcommand.  

helm get values --all · Both clients support this flag on get values. It includes chart defaults in the computed values.  

Upgrade preview · Both clients accept --dry-run=client. The tested v4 release warned on a bare --dry-run.  

**Second case   No matching rows**

```bash
helm list -A --failed
helm list -A --pending
helm list -n ops --filter '^pilot4$'
```{{copy}}

An empty list can return success. Check the context, namespace, release spelling, status filters and read permissions. A chart name is not necessarily the installed release name.

Check the installed client instead of memorizing a version assumption. A flag can exist on one subcommand and fail on another. Keep values and rendered Secret data private.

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

Terminal help: `startexam help P14`
