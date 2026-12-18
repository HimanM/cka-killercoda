## A5 · Prepare Linux and the runtime

Prepare a fresh Debian lab node for a supplied containerd installation. The lab CNI requires IPv4 forwarding and the kubelet uses systemd cgroups. Verify the CRI before joining.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

IPv4 forwarding sysctl and containerd cgroup option for systemd

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A5.answer`

Select **Check** after solving. For details run `verifyexam A5`. Read the prompt again with `cat ~/A5.txt`. Verify runtime behavior separately.
