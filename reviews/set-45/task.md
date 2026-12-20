## W21 · Find the CPU added at admission

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A 950m Pod cannot use an idle one-core worker. In another namespace a request for 600m is rejected before a Pod exists. Determine which component changed each resource calculation.

**Question**

The admitted Pod has overhead and the rejected one inherited a limit. Name the two configuration kinds in order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W21.answer`

Select **Check** after solving. For details run `verifyexam W21`. Read the prompt again with `cat ~/W21.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A client dry run cannot show admission defaults. If the object exists, read its admitted YAML. For a rejected create, use the server error and inspect the namespace policy.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the stored Pod resources with the controller template. A LimitRange can inject defaults before quota checks. Compute effective requests from the admitted Pod rather than the file alone.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **limit ranges**. Choose [Limit Ranges](https://kubernetes.io/docs/concepts/policy/limit-range/), then use Ctrl+F for `default`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/W21.answer`

```plain
RuntimeClass LimitRange
```{{copy}}

**01   Inspect the admitted Pod**

```bash
alias k=kubectl
k -n pressure describe pod too-large
k -n pressure get pod too-large -o yaml
k get runtimeclass sealed -o yaml
k get nodes -L pool
k describe node isolated
```{{copy}}

The sealed RuntimeClass injects a selector for pool=sandbox and a fixed runtime cost. In this exercise the eligible worker has 1000m available. The admitted Pod includes the following fields.

**Admitted Pod spec excerpt**

```yaml
runtimeClassName: sealed
nodeSelector:
  pool: sandbox
overhead:
  cpu: 100m
  memory: 64Mi
```{{copy}}

950m plus 100m needs 1050m. With an approved request of 900m the replacement fits exactly. The lab confirmed assignment. A working runtime handler is still needed to start the container.

**02   Inspect a rejected request**

```bash
alias k=kubectl
k -n limit get limitrange sizing -o yaml
k -n limit create --dry-run=server -f only-request.yaml
k -n limit get pod defaulted -o yaml
```{{copy}}

The LimitRange supplies a CPU limit of 500m and a default request of 120m. A submitted 600m request already exists, so only the missing limit defaults. Validation rejects a request above its limit. No Pending Pod or scheduler event is expected.

Requested outcome · Repair  

Keep 600m reserved · Set an explicit CPU limit of at least 600m within policy and quota. Validate the revised file on the server.  

Use the namespace defaults · If the task permits, omit both fields. The admitted defaulted Pod showed 120m requested and 500m limited.  

A client dry run cannot show admission defaults. If the object exists, read its admitted YAML. For a rejected create, use the server error and inspect the namespace policy.

</details>

Terminal help: `startexam help W21`
