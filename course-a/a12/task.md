## A12 · Choose the narrowest kubeadm phase

A host still has its original CA, etcd data and confirmed configuration. Only kube-controller-manager.yaml is absent. Restore that manifest and explain which other phases could be dangerous here.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

After kubeadm init phase, which two words regenerate only the controller manager?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A12.answer`

Select **Check** after solving. For details run `verifyexam A12`. Read the prompt again with `cat ~/A12.txt`. Verify runtime behavior separately.
