## U3 · Build a direct command from the task

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The question asks you to save a Service manifest, change a live Deployment and record its first error. Decide which verbs are safe for each part before entering commands.

**Question**

Flag for local output only, verb for changing an existing resource in an editor, verb for reading output

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/U3.answer`

Select **Check** after solving. For details run `verifyexam U3`. Read the prompt again with `cat ~/U3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If the instruction says “first error”, avoid tailing before filtering. Select the correct instance and capture the log once. Repeated log requests can return different data.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Generate a minimal object locally and check the namespace, API version and nesting. A server dry run adds schema and admission checks. Inspect the result before removing the dry-run flag.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl quick reference**. Choose [kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/), then use Ctrl+F for `dry-run`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/U3.answer`

```plain
--dry-run=client edit logs
```{{copy}}

**Read the deliverable first**

Task verb · Command shape and stopping point  

Generate or save · Write a client dry run or rendered manifest to the exact path. Confirm content. Stop before a live apply.  

Modify or repair · Inspect the live object. Choose a narrow set, edit or patch operation. Verify the changed field and the actual behavior.  

Report or extract · Select the requested object and field, omit extra headers and read back the output file.  

Back up · Verify the endpoint, save to a new protected path, check status and checksum. A restore is a separate operation.  

**Three examples   /   shop namespace**

```bash
alias k=kubectl
k -n shop expose deploy web --name=front --port=80 --target-port=8080 \
  --dry-run=client -o yaml > /tmp/front.yaml
k apply --dry-run=server -f /tmp/front.yaml
```{{copy}}

The server dry run checks the file without persisting it. Generating from a named Deployment still requires a lookup. Read the selector and both ports in the file.

```bash
alias k=kubectl
k -n shop set image deploy/web nginx=nginx:1.28
k -n shop rollout status deploy/web --timeout=60s
k -n shop get pods -l app=web
```{{copy}}

If a container restarted, read its previous output before another restart. Substitute the actual Pod name.

```bash
alias k=kubectl
k -n shop logs web-abcde -c nginx --previous > /tmp/prior.log
grep -m 1 -F 'ERROR' /tmp/prior.log > /tmp/first-error
cat /tmp/first-error
```{{copy}}

If the instruction says “first error”, avoid tailing before filtering. Select the correct instance and capture the log once. Repeated log requests can return different data.

**Read object identity before editing a draft**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web
  namespace: shop
spec:
  containers:
    - name: web
      image: nginx:1.27
```

</details>

Terminal help: `startexam help U3`
