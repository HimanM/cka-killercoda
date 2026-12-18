## P16 · When chart metadata looks stale

The P15 release shows APP VERSION 1.27, yet the task required nginx:1.29. Determine whether the upgrade failed. Save only the effective image string to /tmp/pilot-image.

The pilot release is prepared at revision 2. Inspect it from this host.

Select **Check** after solving. For details run `verifyexam P16`. Read the prompt again with `cat ~/P16.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The metadata mismatch alone does not call for a rollback. In this example rollback restores nginx:1.28 as a new release revision. Inspect the application afterward.

</details>

<details><summary>Solution and commands</summary>

**Read each layer once**

```bash
helm history pilot -n ops
helm show chart ./agent
helm get values pilot -n ops --all
helm get manifest pilot -n ops --revision 2 | grep 'image:'
k -n ops get deploy pilot -o wide
k -n ops get pods -l app=pilot -o wide
```{{copy}}

Evidence · Meaning in this lab  

agent-0.1.0 · The chart package has not changed.  

APP VERSION 1.27 · Chart.yaml still declares that informational value. The chart reads the image from values.yaml.  

nginx:1.29 in the manifest · The revision’s rendered Pod template requests the desired tag.  

nginx:1.29 in the Deployment · The live controller template agrees. Check actual Pods and imageID if the task concerns running images.  

**Write the exact answer**

The question asks for the effective template image of container app. Select by name in a multi-container workload. Here P13 creates one container, verified as app, so index zero is sufficient.

```bash
alias k=kubectl
k -n ops get deploy pilot \
  -o jsonpath='{.spec.template.spec.containers[0].image}{"\n"}' \
  > /tmp/pilot-image
cat -A /tmp/pilot-image
```{{copy}}

**Alternative task   Explicit rollback**

If the task instead requests revision one, inspect that revision and use the actual rollback command.

```bash
helm get manifest pilot -n ops --revision 1 | grep 'image:'
helm rollback pilot 1 -n ops
helm history pilot -n ops
```{{copy}}

The metadata mismatch alone does not call for a rollback. In this example rollback restores nginx:1.28 as a new release revision. Inspect the application afterward.

</details>

Terminal help: `startexam help P16`
