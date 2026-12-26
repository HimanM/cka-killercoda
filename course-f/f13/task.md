In namespace `studio`, save the `application` label value of Pod `shop` to `~/app.txt` and the first `targetPort` of Service `shop` to `~/port.txt` using JSONPath. Write only the values and leave both objects intact.

Select **Check** when finished.

<details><summary>Tip</summary>

A Service port is the client-facing number. A targetPort belongs to the selected backend.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the object first. Labels form a map and ports form an array. Select a key in the former and an index in the latter.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **jsonpath support**. Choose [JSONPath Support](https://kubernetes.io/docs/reference/kubectl/jsonpath/), then use Ctrl+F for `range`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect the paths**

```bash
kubectl -n studio get pod shop --show-labels
kubectl -n studio get svc shop -o yaml
kubectl explain service.spec.ports.targetPort
```{{copy}}

Look for application under metadata.labels. The Service exposes a list even if it has one entry. The exercise asks for targetPort on its first element. The Pod label app is a different key.

**02   Save plain scalar values**

```bash
kubectl -n studio get pod shop \
  -o jsonpath='{.metadata.labels.application}{"\n"}' > ~/app.txt
kubectl -n studio get svc shop \
  -o jsonpath='{.spec.ports[0].targetPort}{"\n"}' > ~/port.txt
cat ~/app.txt ~/port.txt
```{{copy}}

Single quotes protect the JSONPath template from shell expansion. Missing fields can yield empty output. Check both files before submitting. The grader compares the stored values with this session’s resources.

**Port order**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  ports:
    - port: 80
      targetPort: 8080
```

</details>

Terminal help: startexam help F13
