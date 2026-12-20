## q18 · Release handoff

Save the manifest from beacon revision 2 as drill/base/app.yaml using helm get manifest. Add a kustomization.yaml referencing only app.yaml. Preserve original content, apart from whitespace and comments.

Work from ~/cka-mock/release. Use the starter chart there. Use a fresh lab for a new attempt.

`cd ~/cka-mock/release`

Select **Check** after solving. For details run `verifyexam q18`. Read the prompt again with `cat ~/q18.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 4. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Capture the requested release revision before layering changes. Keep the exported resource unchanged in the base and compare the render before adding an overlay.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `resources`.

**Worked solution**

03   Reuse the released manifest

```bash
mkdir -p drill/base drill/audit
helm get manifest beacon -n release-lab --revision 2 > drill/base/app.yaml
vi drill/base/kustomization.yaml
```{{copy}}

**drill/base/kustomization.yaml**

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
  - app.yaml
```{{copy}}

```bash
alias k=kubectl
k kustomize drill/base | grep -E 'namespace:|replicas:|image:'
```{{copy}}

> **Tip** Give one point per target and one per check. D1 requires the recorded initial values. D2 needs the correct revision and image. D3 must render the unmodified base. On a worker cluster verify the rollout separately.


# K16 · Answers D4 and D5  /  files only

</details>

Terminal help: `startexam help q18`
