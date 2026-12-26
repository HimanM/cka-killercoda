Move the literal `DB_HOST` and `DB_PASS` environment variables from container `app` in Deployment `report` in namespace `studio` into `Secret` `login` in namespace `studio`:
- Store both values under keys `DB_HOST` and `DB_PASS` in `Secret` `login`, and reference them via individual `secretKeyRef` entries in Deployment `report`.
- Preserve `TZ` and the original lab values.
- Save the exact decoded `DB_PASS` value to `~/password.txt` with no trailing newline.

Select **Check** when finished.

<details><summary>Tip</summary>

A base64 value is an encoding. Avoid printing it or exposing the password in command history.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate migration from verification. A reference proves where a value comes from. Check the replacement process and compare raw bytes without displaying them.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **distribute credentials securely using secrets**. Choose [Distribute Credentials Securely Using Secrets](https://kubernetes.io/docs/tasks/inject-data-application/distribute-credentials-secure/), then use Ctrl+F for `secretKeyRef`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Extract the two lab values into private files**

```bash
umask 077
kubectl -n studio get deploy report \
  -o jsonpath='{.spec.template.spec.containers[0].env[0].value}' > host
kubectl -n studio get deploy report \
  -o jsonpath='{.spec.template.spec.containers[0].env[1].value}' > pass
kubectl -n studio get deploy report \
  -o jsonpath='{.spec.template.spec.containers[0].env[*].name}'
```{{copy}}

Confirm the order DB_HOST DB_PASS TZ before using these files. If the order differs, correct the array indices and extract again.

```bash
kubectl -n studio create secret generic login \
  --from-file=DB_HOST=host --from-file=DB_PASS=pass
kubectl -n studio edit deployment report
```{{copy}}

Remove value from each of the first two entries before adding valueFrom. Keep TZ as it was.

**Replacement entries under env**

```yaml
- name: DB_HOST
  valueFrom:
    secretKeyRef: {name: login, key: DB_HOST}
- name: DB_PASS
  valueFrom:
    secretKeyRef: {name: login, key: DB_PASS}
```{{copy}}

**02   Confirm the replacement and decode just one key**

```bash
kubectl -n studio rollout status deployment/report
kubectl -n studio describe secret login
kubectl -n studio get secret login \
  -o jsonpath='{.data.DB_PASS}' | base64 -d > ~/password.txt
cmp pass ~/password.txt
kubectl -n studio exec deploy/report -- sh -c 'test -n "$DB_PASS"'
```{{copy}}

A successful cmp produces no output. The decoder writes exactly the original bytes. Adding echo around the result can introduce a trailing newline. Keep the requested answer file private.

**03   Inspect the reference without disclosing values**

```bash
kubectl -n studio get deploy report \
  -o jsonpath='{.spec.template.spec.containers[0].env[*].valueFrom}'
kubectl -n studio get rs
```{{copy}}

The two entries must reference login and their own keys. Environment variables are set when the container starts. Updating a Secret alone does not refresh an existing process. Check that the Deployment has finished replacing its old Pod.

This exercise uses disposable data. Old ReplicaSets can still retain earlier literals. In real incident response, rotate exposed credentials and follow the approved history and audit retention procedure.

</details>

Terminal help: startexam help W31
