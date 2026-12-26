Configure dynamic local storage defaults for the cluster.

- Create StorageClass `local-wait` using provisioner `rancher.io/local-path` and volumeBindingMode `WaitForFirstConsumer`.
- Configure `local-wait` as the only default StorageClass in the cluster by removing the default annotation from any previously default StorageClass.

Select **Check** when finished.

<details><summary>Tip</summary>

Check both `storageclass.kubernetes.io/is-default-class` and `storageclass.beta.kubernetes.io/is-default-class` on all existing StorageClasses before declaring success.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Kubernetes evaluates both v1 and beta default StorageClass annotations when binding claims without an explicit storageClassName. Exactly one StorageClass should carry the true annotation to keep provisioning deterministic.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **change the default storageclass**. Choose [Change the default StorageClass](https://kubernetes.io/docs/tasks/administer-cluster/change-default-storage-class/), then use Ctrl+F for `is-default-class`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect existing default StorageClasses**

```bash
kubectl get sc
```{{copy}}

**02   Create local-wait as default and unset prior defaults**

**local-wait.yaml**

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: local-wait
  annotations:
    storageclass.kubernetes.io/is-default-class: "true"
provisioner: rancher.io/local-path
volumeBindingMode: WaitForFirstConsumer
```{{copy}}

```bash
kubectl apply -f local-wait.yaml
for sc in $(kubectl get sc -o jsonpath='{.items[*].metadata.name}'); do
  if [ "$sc" != "local-wait" ]; then
    kubectl patch sc "$sc" --type=merge -p '{"metadata":{"annotations":{"storageclass.kubernetes.io/is-default-class":"false","storageclass.beta.kubernetes.io/is-default-class":"false"}}}'
  fi
done
kubectl get sc
```{{copy}}

</details>

Terminal help: startexam help S18
