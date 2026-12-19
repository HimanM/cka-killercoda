## P20 · The failed release contains the right image

In the practice pack’s helm directory, agent is the working P13 chart. The bad copy changes the selector and matching template label to app=changed. Reproduce a failed upgrade and identify what actually changed. Use a fresh practice namespace.

The working release is already installed in flight. Use ~/cka-mock/release. Trigger the failed upgrade to 1.29 using bad. Keep the live Deployment on 1.28. Leave the failed revision for inspection.

Select **Check** after solving. For details run `verifyexam P20`. Read the prompt again with `cat ~/P20.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The client preview cannot test whether a live selector is immutable.

</details>

<details><summary>Solution and commands</summary>

```bash
cd ~/cka-mock/release
diff -u agent/templates/deploy.yaml bad/templates/deploy.yaml
helm upgrade pilot ./bad -n flight --reuse-values --set-string image.tag=1.29
helm history pilot -n flight
helm get manifest pilot -n flight --revision 2 | grep image
kubectl -n flight get deploy pilot -o wide
```{{copy}}

The upgrade should fail on spec.selector. Revision 2 records the attempted image. The live Deployment still requests 1.28. Stop here for this exercise.

</details>

Terminal help: `startexam help P20`
