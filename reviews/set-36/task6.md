## P19 · A harmless label breaks an upgrade

Install the P18 overlay on a disposable cluster. Change COLOR to green. A second edit sets includeSelectors to true and the Deployment update fails. Keep the original Deployment UID and preserve team=orders on its Pods.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which field makes the existing Deployment reject a new selector? Give its path beginning with spec

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P19.answer`

Select **Check** after solving. For details run `verifyexam P19`. Read the prompt again with `cat ~/P19.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A multi-object apply can partially succeed. Check the Service selector as well as the Deployment. Keep earlier generated ConfigMaps until no required revision still depends on them.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the resource identity and the patch target. A successful build can match zero objects. Compare the rendered container, selector and replicas, then check immutable fields before applying.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `patches`.

**Worked solution**

Save this line in `~/P19.answer`

```plain
spec.selector
```{{copy}}

**01   Capture the baseline and change only the color**

```bash
alias k=kubectl
k apply -k west
k -n dev get deploy west-web -o jsonpath='{.metadata.uid}{"\n"}'
vi west/kustomization.yaml
k kustomize west > /tmp/green.yaml
diff -u /tmp/blue.yaml /tmp/green.yaml
k apply --dry-run=server -k west
k apply -k west
k -n dev get cm
```{{copy}}

For the tested build, COLOR changed from blue to green. Both the generated name and the Pod template reference changed from west-flags-9cf89bh562 to west-flags-gbdkhf58f7. Plain apply retained both ConfigMaps.

**02   Diagnose the rejected selector**

In a working copy, set includeSelectors to true and run only a server dry run. The existing Deployment selected app=web. The proposed selector added team=orders.

```bash
alias k=kubectl
k apply --dry-run=server -k west
k -n dev get deploy west-web -o jsonpath='{.spec.selector}{"\n"}'
k -n dev get svc west-web -o jsonpath='{.spec.selector}{"\n"}'
```{{copy}}

The API rejected the Deployment because spec.selector is immutable. Restore includeSelectors to false and keep includeTemplates true. Verify the output before applying again.

```bash
alias k=kubectl
k apply --dry-run=server -k west
k apply -k west
k -n dev get deploy west-web -o jsonpath='{.metadata.uid}{"\n"}'
k -n dev get pods -l app=web --show-labels
```{{copy}}

A multi-object apply can partially succeed. Check the Service selector as well as the Deployment. Keep earlier generated ConfigMaps until no required revision still depends on them.

</details>

Terminal help: `startexam help P19`
