## F7 · Type less without hiding the command

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

On the assigned host, find all Running Pods on w2 that have app=web and a tier of frontend or api. Save the names in shop one per line. Preserve the original context.

**Question**

Two field selector terms in order, node then phase, separated by a comma

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/F7.answer`

Select **Check** after solving. For details run `verifyexam F7`. Read the prompt again with `cat ~/F7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Shell history can replay a destructive command. Recall the line into the editor and inspect it first.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Use command completion to check the resource and flags available in this client. Inspect the generated object for default names or selectors before saving time with an imperative change.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl quick reference**. Choose [kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/), then use Ctrl+F for `autocomplete`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/F7.answer`

```plain
spec.nodeName=w2,status.phase=Running
```{{copy}}

**01   Check the terminal**

```bash
hostname
type k
kubectl config current-context
k get ns shop
```{{copy}}

Designated exam hosts normally provide the k alias and completion. If absent, type kubectl or enter alias k=kubectl once in that terminal. SSH sessions have their own configuration. Read the actual instructions about hosts, tools and permitted references.

**02   Filter before formatting**

```bash
alias k=kubectl
k -n shop get pods -l 'app=web,tier in (frontend,api)' \
  --field-selector spec.nodeName=w2,status.phase=Running -o wide
k -n shop get pods -l 'app=web,tier in (frontend,api)' \
  --field-selector spec.nodeName=w2,status.phase=Running \
  -o custom-columns=NAME:.metadata.name --no-headers > /tmp/names
cat /tmp/names
```{{copy}}

The comma between label requirements means both must match. The set inside parentheses permits either tier. Running is a phase. A running Pod can still fail readiness. Query PVCs, Secrets and NetworkPolicies explicitly because get all omits them.

**03   Keep your hands on the keyboard**

Keys · What to do  

Up or Ctrl+R · Recall a command or search history. Check the namespace and destination path before pressing Enter.  

Ctrl+A, Ctrl+E · Jump to the start or end. Ctrl+U and Ctrl+K cut the text before or after the cursor.  

Vim navigation · Use gg and G for first and last lines. Use /selector then n for the next match. Use :set nu for line numbers.  

Vim changes · i inserts, a appends, Esc returns to normal mode. yy copies, p pastes, dd deletes and u undoes.  

Write or abandon · Use :w to save, :wq to save and exit, or :q! to leave the file unchanged.  

Shell history can replay a destructive command. Recall the line into the editor and inspect it first.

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

Terminal help: `startexam help F7`
