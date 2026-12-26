**Written checkpoint.** No cluster resources are provisioned.

A namespaced `Book` CRD and a controller running as a `Deployment` are planned for a custom operator. Identify the condition that confirms CRD API registration and the workload kind that runs the controller.

### Question

Condition required for a CRD to finish registration, then the controller workload kind used by this lab

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/P6.answer`.

Select **Check** when finished.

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

Save the following line in `~/P6.answer`.

```plain
Established Deployment
```{{copy}}

`Established` confirms that the API server registered the new type, and the `Deployment` runs the controller.

</details>

Terminal help: startexam help P6
