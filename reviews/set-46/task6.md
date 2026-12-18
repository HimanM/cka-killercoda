## X7a · Prepare the right runtime socket

A   A Debian worker has Docker Engine and a supplied cri-dockerd package. Docker works. The CRI probe fails. Enable the intended adapter and prove that kubelet can use its socket.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the cri-dockerd socket unit name and the crictl command word to check runtime status

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X7a.answer`

Select **Check** after solving. For details run `verifyexam X7a`. Read the prompt again with `cat ~/X7a.txt`. Verify runtime behavior separately.
