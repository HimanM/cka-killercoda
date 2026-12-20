## P20 · The failed release contains the right image

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

In the practice pack’s helm directory, agent is the working P13 chart. The bad copy changes the selector and matching template label to app=changed. Reproduce a failed upgrade and identify what actually changed. Use a fresh practice namespace.

**Question**

Which Deployment field cannot be changed by the broken upgrade? Give its path beginning with spec

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P20.answer`

Select **Check** after solving. For details run `verifyexam P20`. Read the prompt again with `cat ~/P20.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Save time with helm history before reading values. A plausible manifest from the latest revision tells you what Helm attempted. Compare it with the live template and the status of its Pods.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare Helm history, the manifest of the attempted revision and the live Deployment. A rejected update can appear in history while the previous workload keeps running. Verify the intended release status and live image separately.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `revision`. Confirm the Helm version and inspect the supplied chart values.

[helm get manifest](https://helm.sh/docs/helm/helm_get_manifest/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P20.answer`

```plain
spec.selector
```{{copy}}

**01   Establish revision one**

```bash
helm install pilot ./agent -n flight --create-namespace \
  -f lab.yaml --set-string image.tag=1.28
k -n flight get deploy pilot -o wide
helm upgrade pilot ./bad -n flight --reuse-values \
  --set-string image.tag=1.29 --dry-run=client
```{{copy}}

The preview renders two replicas and the requested image. Compare spec.selector.matchLabels to the live selector. A Deployment selector is immutable. In a real task stop here and fix the chart. The next command deliberately triggers the failure in this disposable exercise.

**02   Find evidence on both sides of the failed upgrade**

```bash
helm upgrade pilot ./bad -n flight --reuse-values \
  --set-string image.tag=1.29
helm history pilot -n flight
helm get manifest pilot -n flight --revision 2 | grep -E 'app:|image:'
k -n flight get deploy pilot -o wide
```{{copy}}

Observation · How to interpret it  

Revision 1 deployed · The original release requested two replicas with app=pilot and nginx:1.28.  

Revision 2 failed · Helm stored the rejected manifest. It contains app=changed and nginx:1.29.  

Deployment app=pilot · The live template still requests nginx:1.28. A chart containing more objects could leave a mix of old and new resources.  

Save time with helm history before reading values. A plausible manifest from the latest revision tells you what Helm attempted. Compare it with the live template and the status of its Pods.

</details>

Terminal help: `startexam help P20`
