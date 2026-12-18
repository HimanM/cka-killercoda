## m12 · Timed case 12

The kubelet cannot contact the configured containerd endpoint after boot. The service is disabled. Restore the intended service and verify node readiness from the administration host.

Evidence exercise only. Write your plan on this playground. Do not run host or storage changes here.
Offline evidence or prepared w2 only. The host uses containerd and the kubelet points to unix:///run/containerd/containerd.sock. The socket is missing. The service is inactive and disabled, with no current configuration error. An administrator can query the Node and Lease separately. Do not stop a working runtime.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the systemctl command to start the runtime now and at future boots

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/m12.answer`

Select **Check** after solving. For details run `verifyexam m12`. Read the prompt again with `cat ~/m12.txt`. Verify runtime behavior separately.
