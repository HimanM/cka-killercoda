## F4 · Extract exact answers without a header

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Write only the CRD names in API group cert-manager.io to /tmp/types. Sort them alphabetically, one per line. Exclude the separate acme.cert-manager.io group, even though it ends in the same text.

**Question**

Give the exact CRD spec field used for equality filtering and the requested group

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/F4.answer`

Select **Check** after solving. For details run `verifyexam F4`. Read the prompt again with `cat ~/F4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read whether the task asks for metadata.name, kind, resource type or a whole manifest. The same resource can legitimately yield four different files.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read one object as YAML to choose the exact field, then iterate over items. Inspect the saved file for unwanted headers, quotes, empty fields and missing line breaks.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **jsonpath**. Choose [JSONPath Support](https://kubernetes.io/docs/reference/kubectl/jsonpath/), then use Ctrl+F for `range`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/F4.answer`

```plain
spec.group cert-manager.io
```{{copy}}

**Filter by API group**

```bash
alias k=kubectl
k get crd -o custom-columns=GROUP:.spec.group,NAME:.metadata.name |\
  grep '^cert-manager[.]io '
```{{copy}}

For an exact field match and a file containing just names, use the following pipeline. It ignores the header and sorts the second column.

```bash
kubectl get crd --no-headers \
  -o custom-columns=GROUP:.spec.group,NAME:.metadata.name |
  awk '$1=="cert-manager.io" {print $2}' | sort > /tmp/types
wc -l /tmp/types
```{{copy}}

**Actual result with the v1.22.0 chart**

```bash
certificaterequests.cert-manager.io
certificates.cert-manager.io
clusterissuers.cert-manager.io
issuers.cert-manager.io
```{{copy}}

The two excluded objects were orders.acme.cert-manager.io and challenges.acme.cert-manager.io. In P6 a broad suffix search intentionally finds both groups. Here, matching the same suffix would produce two extra lines.

**Check a field definition**

```bash
kubectl explain certificate.spec.issuerRef --api-version=cert-manager.io/v1
kubectl get crd certificates.cert-manager.io \
  -o jsonpath='{range .spec.versions[*]}{.name}{" "}{.served}{"\n"}{end}'
```{{copy}}

Read whether the task asks for metadata.name, kind, resource type or a whole manifest. The same resource can legitimately yield four different files.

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

Terminal help: `startexam help F4`
