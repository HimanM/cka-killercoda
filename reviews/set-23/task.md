## L19a · Drain blocked and high priority waiting

Repair 27   /   A drain reports a disruption budget violation. Two of three desired replicas are Ready and minAvailable is two.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

How many disruptions are allowed and how many Ready replicas allow one eviction?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L19a.answer`

Select **Check** after solving. For details run `verifyexam L19a`. Read the prompt again with `cat ~/L19a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L19a.answer`

```plain
0 3
```{{copy}}

```bash
alias k=kubectl
k -n shop get pdb
k -n shop describe pdb web
k -n shop get pods -o wide
```{{copy}}

Two healthy minus two required leaves zero voluntary disruptions. Recover the third replica on an eligible node and check ALLOWED DISRUPTIONS. Retry the authorized drain when the budget permits. Restore scheduling after maintenance.

</details>

Terminal help: `startexam help L19a`
