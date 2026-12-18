## D15 · The other Pod can block placement

A report Pod is Pending in away. It has no affinity block. Its selector matches host one, which has enough CPU. The event mentions existing Pods’ anti-affinity. Keep the existing guard and find a permitted host for the report.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Name the resident Pod, its namespace and a permitted hostname for the report when the guard is on one and the other host is two

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D15.answer`

Select **Check** after solving. For details run `verifyexam D15`. Read the prompt again with `cat ~/D15.txt`. Verify runtime behavior separately.
