## F6 · Six shortcuts worth rehearsing

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Create drafts for six independent tasks. Use a public IngressClass, NodePort 30080, an app=web selector, a non-preempting priority of 8999, a namespace quota and an hourly UTC date command.

**Question**

Non-preempting policy value, priority and five-field hourly cron expression

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/F6.answer`

Select **Check** after solving. For details run `verifyexam F6`. Read the prompt again with `cat ~/F6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Quote wildcard rules and cron expressions. The date command prints UTC. To control the schedule’s own time zone, set spec.timeZone to Etc/UTC. Each generated object is an independent example.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Use command completion to check the resource and flags available in this client. Inspect the generated object for default names or selectors before saving time with an imperative change.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl quick reference**. Choose [kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/), then use Ctrl+F for `autocomplete`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/F6.answer`

```plain
Never 8999 0 * * * *
```{{copy}}

**01 and 02   Traffic**

```bash
alias k=kubectl
k -n shop create ingress store --class=public \
  --rule='store.lab/api*=api:80,tls=store-tls' \
  --dry-run=client -o yaml > store.yaml
k -n shop create service nodeport web --tcp=80:8080 \
  --node-port=30080 --dry-run=client -o yaml > web-np.yaml
```{{copy}}

Inspect pathType, the TLS host and the backend Service port. The star produces Prefix. The NodePort generator assumes app=web. If your labels differ, edit the selector. Check the configured port range and collisions.

**03 and 04   Availability**

```bash
alias k=kubectl
k -n shop create pdb web --selector=app=web --min-available=1 \
  --dry-run=client -o yaml > pdb.yaml
k create priorityclass index-high --value=8999 \
  --preemption-policy=Never --dry-run=client -o yaml > high.yaml
```{{copy}}

PriorityClass is cluster-scoped. The budget counts matching Pods in shop. A budget of one can block a drain when only one matching Pod is healthy.

**05 and 06   Capacity and jobs**

```bash
alias k=kubectl
k -n shop create quota budget --hard=pods=12,requests.cpu=2 \
  --dry-run=client -o yaml > quota.yaml
k -n shop create cronjob hourly --image=busybox:1.36 \
  --schedule='15 * * * *' --dry-run=client -o yaml \
  -- date -u > hourly.yaml
k apply --dry-run=server -f pdb.yaml -f high.yaml -f quota.yaml \
  -f hourly.yaml -f store.yaml -f web-np.yaml
```{{copy}}

Quote wildcard rules and cron expressions. The date command prints UTC. To control the schedule’s own time zone, set spec.timeZone to Etc/UTC. Each generated object is an independent example.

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

Terminal help: `startexam help F6`
