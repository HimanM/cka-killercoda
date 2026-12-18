## B8 · Replace a broken Helm release

The disposable release courier in courier-lab was installed from the wrong chart. Uninstall it, then install the supplied agent chart under the same release name. Use lab.yaml and override image.tag to the string 1.29. Keep the namespace and verify that two replicas are available.

Use ~/cka-mock/release. Inspect the installed release before replacing it.

Select **Check** after solving. For details run `verifyexam B8`. Read the prompt again with `cat ~/B8.txt`. Verify runtime behavior separately.
