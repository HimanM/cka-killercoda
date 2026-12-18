## m2 · Timed case 02

Create a verified live snapshot at /var/backups/cka/before.db using the configured client credentials. Save a checksum alongside it. Do not interrupt the API or restart etcd.

Evidence exercise only. Write your plan on this playground. Do not run host or storage changes here.
On a prepared single-member kubeadm lab, check the snapshot path is unused. The local client listens on https://127.0.0.1:2379. The manifest mounts /etc/kubernetes/pki/etcd, including ca.crt, healthcheck-client.crt and healthcheck-client.key. The backup destination allows root access. Offline, record the commands and required successful checks without inventing output.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the three-word live save command followed by the offline status command for etcd 3.6

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/m2.answer`

Select **Check** after solving. For details run `verifyexam m2`. Read the prompt again with `cat ~/m2.txt`. Verify runtime behavior separately.
