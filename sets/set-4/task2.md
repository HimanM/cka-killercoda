## q17 · Release handoff

Upgrade beacon to nginx:1.29 using ./agent. Retain two replicas without passing lab.yaml again. Confirm that release revision two is deployed.

Work from ~/cka-mock/release. Use the starter chart there. Use a fresh lab for a new attempt.

`cd ~/cka-mock/release`

Select **Check** after solving. For details run `verifyexam q17`. Read the prompt again with `cat ~/q17.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 4. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

02   Reuse the earlier override

```bash
helm upgrade beacon ./agent -n release-lab --reuse-values \
  --set-string image.tag=1.29 --dry-run=client | grep -E 'replicas:|image:'
helm upgrade beacon ./agent -n release-lab --reuse-values \
  --set-string image.tag=1.29
helm history beacon -n release-lab
k -n release-lab get deploy beacon -o wide
```{{copy}}

Stop if the preview omits either target. The isolated lab recorded revision one as superseded and revision two as deployed. Both history rows showed APP VERSION 1.27. The live Deployment specified nginx:1.29 with two replicas.

</details>

Terminal help: `startexam help q17`
