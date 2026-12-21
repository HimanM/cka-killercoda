#### Deployment studio/report cannot start. Restore its existing app container using the existing ConfigMap settings and Secret login. DB_HOST must use address and DB_PASS must use password. Preserve TZ, both source objects and the Deployment.

Select **Check** or run `verifyexam W27`.

<details><summary>Tip</summary>

Kubelet may report only the first missing dependency. Check every environment reference in the same template.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A reference has two independent names, the source object and the key within its data. An application can fail before it produces a log stream.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configmaps**. Choose [ConfigMaps](https://kubernetes.io/docs/concepts/configuration/configmap/), then use Ctrl+F for `configMapKeyRef`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect events and source keys**

```bash
kubectl -n studio get pods
kubectl -n studio describe pods -l app=report
kubectl -n studio get cm settings -o yaml
kubectl -n studio describe secret login
kubectl -n studio edit deployment report
```{{copy}}

Describe shows Secret key names and sizes without printing the credentials. In the existing app environment replace the two broken entries. Keep TZ unchanged.

**Corrected entries under env**

```yaml
- name: DB_HOST
  valueFrom:
    configMapKeyRef: {name: settings, key: address}
- name: DB_PASS
  valueFrom:
    secretKeyRef: {name: login, key: password}
```{{copy}}

**02   Check the replacement**

```bash
kubectl -n studio rollout status deployment/report
kubectl -n studio exec deploy/report -- printenv DB_HOST
kubectl -n studio exec deploy/report -- sh -c 'test -n "$DB_PASS"'
```{{copy}}

Expect db.studio and a successful nonempty password test. Avoid dumping the full environment. Changing a controller template creates a new Pod with the correct references.

</details>

Terminal help: `startexam help W27`
