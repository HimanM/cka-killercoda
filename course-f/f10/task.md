## F10 · Draft five resources under time pressure

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

In shop, web already exists and serves HTTP on 8080. Prepare five files without changing the cluster. Create a Service named front, a web HPA, a ConfigMap, a one-off Job and a standalone client Pod. Use a new directory to avoid overwriting prior answers.

**Question**

Give the five Kubernetes kinds in the order requested, using full names

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/F10.answer`

Select **Check** after solving. For details run `verifyexam F10`. Read the prompt again with `cat ~/F10.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run the directory check only with these five files present. A client dry run can still read the API. If a generator fails, check the file for empty output. A file-only task ends here.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Generate a minimal object locally and check the namespace, API version and nesting. A server dry run adds schema and admission checks. Inspect the result before removing the dry-run flag.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl quick reference**. Choose [kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/), then use Ctrl+F for `dry-run`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/F10.answer`

```plain
Service HorizontalPodAutoscaler ConfigMap Job Pod
```{{copy}}

**01   Confirm what the generators can look up**

```bash
type k
k config current-context
k -n shop get deploy web -o wide
k -n shop get hpa,svc
mkdir timed
cd timed
```{{copy}}

**02   Generate the lengthy fields first**

```bash
alias k=kubectl
k -n shop expose deploy web --name=front --port=80 --target-port=8080 \
  --dry-run=client -o yaml > front.yaml
k -n shop autoscale deploy web --min=2 --max=6 --cpu=60% \
  --dry-run=client -o yaml > scale.yaml
k -n shop create cm mode --from-literal=MODE=prod \
  --dry-run=client -o yaml > mode.yaml
k -n shop create job once --image=busybox:1.36 \
  --dry-run=client -o yaml -- echo done > once.yaml
k -n shop run probe --image=busybox:1.36 --restart=Never \
  --dry-run=client -o yaml --command -- sleep 3600 > probe.yaml
```{{copy}}

**03   Check the semantics in each file**

File · What should be true  

front.yaml · The selector matches web’s Pods. The Service listens on 80 and reaches the actual process on 8080.  

scale.yaml · The target is Deployment web. CPU is 60 percent with bounds 2 to 6. W3 shows where to add behavior.  

mode.yaml · The case-sensitive key MODE has value prod.  

once.yaml and probe.yaml · The Job prints done and exits. The standalone Pod runs sleep 3600 and uses restartPolicy Never.  

```bash
alias k=kubectl
k apply --dry-run=server --validate=strict -f .
```{{copy}}

Run the directory check only with these five files present. A client dry run can still read the API. If a generator fails, check the file for empty output. A file-only task ends here.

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

Terminal help: `startexam help F10`
