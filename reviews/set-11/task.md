## D17 · The tainted zone still counts

Two workers in east and one in west match pool=general. The west worker is reserved for data jobs. A second ledger replica cannot use west and cannot fit in east. Keep the reservation and distribute only across usable zones.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the topology spread field and value that exclude untolerated taints

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D17.answer`

Select **Check** after solving. For details run `verifyexam D17`. Read the prompt again with `cat ~/D17.txt`. Verify runtime behavior separately.
