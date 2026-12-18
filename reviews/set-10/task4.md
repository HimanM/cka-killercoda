## D14 · The matching host is tainted

A standalone Pod named api-near requires a Pod with app=batch on the same hostname. The matching batch Pod runs on three, which has team=etl:NoSchedule. Add only the approved exception. Leave the other pending Pod untouched.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the one taint to tolerate and the precise toleration operator

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D14.answer`

Select **Check** after solving. For details run `verifyexam D14`. Read the prompt again with `cat ~/D14.txt`. Verify runtime behavior separately.
