## P6 · Install an operator and prove it works

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Written case for set 35. A namespaced Book CRD and a controller running as a Deployment are planned. Identify how to confirm API registration and which workload runs the controller. No operator files are provided in this review.

**Question**

Condition required for a CRD to finish registration, then the controller workload kind used by this lab

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P6.answer`

Select **Check** after solving. For details run `verifyexam P6`. Read the prompt again with `cat ~/P6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A registered API type and a running controller are separate checks.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

The Established condition confirms API registration. The Book becomes Ready only after the controller creates its child Deployment and the replica becomes available. Check the child owner UID and the observed generation to exclude stale results.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operator pattern**. Choose [Operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/), then use Ctrl+F for `controller`.

[helm install](https://helm.sh/docs/helm/helm_install/) · [Custom resources](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save the following line in `~/P6.answer` for the written review.

```plain
Established Deployment
```{{copy}}

Established confirms that the API server registered the new type. The Deployment runs the controller. For the hands-on installation and the files under /opt/books, launch standalone P6 in a fresh session.

</details>

Terminal help: `startexam help P6`
