Pod `invoice` in one of namespaces `ops-blue` or `ops-green` cannot start:
- Record `<namespace> <pod> <reason>` for its `Warning` event as a single space-separated line in `~/mount.txt`.
- Restore the missing configuration source so the affected Pod reads `prod` from `/etc/billing/mode`.

Keep both Pod UIDs and the healthy namespace unchanged.

Select **Check** when finished.

<details><summary>Tip</summary>

A container that has never started may have no useful logs. Look for events from the component preparing the Pod on its assigned node.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the source named by the kubelet event. A namespaced input must exist beside the consumer. Compare the healthy environment’s structure while keeping the required value distinct.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug pods**. Choose [Debug Pods](https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/), then use Ctrl+F for `Events`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Locate the failed dependency**

```bash
kubectl get pods -A --field-selector metadata.name=invoice -o wide
kubectl -n ops-green events --for pod/invoice --types=Warning
kubectl -n ops-green describe pod invoice
kubectl -n ops-blue get configmap billing -o yaml
kubectl -n ops-green get configmap billing
```{{copy}}

The scheduler assigned a node. The kubelet reports FailedMount for ConfigMap billing. The blue copy lives in a different namespace and its mode is test. The volume reference supplies the name, while the task supplies the required value.

**02   Fix the source and allow a retry**

```bash
echo 'ops-green invoice FailedMount' > ~/mount.txt
kubectl -n ops-green create configmap billing --from-literal=mode=prod
kubectl -n ops-green wait pod/invoice --for=condition=Ready --timeout=180s
kubectl -n ops-green exec invoice -- cat /etc/billing/mode
kubectl -n ops-blue exec invoice -- cat /etc/billing/mode
```{{copy}}

Expect prod in green and test in blue. Kubelet retries the mount on the same Pod. An older FailedMount warning can remain visible after recovery.

**Read the source of a mounted volume**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  volumes:
    - name: settings
      configMap:
        name: billing
```

</details>

Terminal help: startexam help T33
