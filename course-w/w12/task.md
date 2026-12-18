## W12 · A native sidecar that lets a Job finish

Run a short task that writes a report. Start a log reader first and let the Job complete after the main task exits. Use a native sidecar and a shared emptyDir.

Name the Job audit-run with init container reader and main task. Share reports at /out.

Select **Check** after solving. For details run `verifyexam W12`. Read the prompt again with `cat ~/W12.txt`. Verify runtime behavior separately.
