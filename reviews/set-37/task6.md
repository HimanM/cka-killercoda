## S2 · Bind an existing volume and mount it

An Available PV named archive has 10Gi, ReadWriteOnce, Filesystem and no storage class. Bind it to shop/history without provisioning a new disk. Mount it at /history in a reader Pod.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which PVC spec key explicitly selects the PV and what is its value here?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/S2.answer`

Select **Check** after solving. For details run `verifyexam S2`. Read the prompt again with `cat ~/S2.txt`. Verify runtime behavior separately.
