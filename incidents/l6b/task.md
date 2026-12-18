## L6b · Two ways to lose policy connectivity

Repair 32   /   The Tigera operator is Ready. New Pods still fail to obtain addresses on w2.

Adapted lab. Offline Calico configuration case. Inspect ~/events.txt then fix node selection in ~/calico-node.yaml so the DaemonSet covers the listed worker. Validate locally. Do not install Calico.

Select **Check** after solving. For details run `verifyexam L6b`. Read the prompt again with `cat ~/L6b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare node labels with the selector.

</details>

<details><summary>Solution and commands</summary>

```bash
cat ~/events.txt
vi ~/calico-node.yaml
```{{copy}}

Remove pool: general under nodeSelector. Keep the Linux label. Leave the live CNI untouched.

</details>

Terminal help: `startexam help L6b`
