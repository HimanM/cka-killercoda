In namespace `shop`, Deployment `worker` is failing after its memory limit was lowered. Diagnose the termination event, update Deployment `worker` to a `64Mi` memory limit while keeping its command, image, and `4Mi` memory request unchanged, and verify a healthy replacement Pod.

Do not modify the container command or memory request on Deployment `worker` in namespace `shop`.

Select **Check** when finished.

<details><summary>Tip</summary>

Read the last terminated state.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the previous termination reason and the configured limit. CPU requests influence placement, while a memory limit can cause termination. Check the replacement container under the same command and workload.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `memory`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop describe pod -l app=worker
kubectl -n shop set resources deploy/worker -c app --limits=memory=64Mi
```{{copy}}

**Compare requests and limits in the same container**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
resources:
  requests:
    cpu: 200m
    memory: 64Mi
  limits:
    memory: 256Mi
```

</details>

Terminal help: startexam help L14a
