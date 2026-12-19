## T14 · Understand a NOSPACE alarm

Native two-node lab. A dedicated etcd member on 127.0.0.1:16379 has a real quota alarm. Only scratch is disposable. Keep marker, recover writes and put write-test=ok. Stay off the Kubernetes datastore.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T14`. Read the prompt again with `cat ~/T14.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the alarm and current revision. Free data before disarming.

</details>

<details><summary>Solution and commands</summary>

```bash
etcdctl --endpoints=127.0.0.1:16379 alarm list
etcdctl --endpoints=127.0.0.1:16379 del scratch
etcdctl --endpoints=127.0.0.1:16379 endpoint status -w json
etcdctl --endpoints=127.0.0.1:16379 compact REVISION
etcdctl --endpoints=127.0.0.1:16379 defrag
etcdctl --endpoints=127.0.0.1:16379 alarm disarm
etcdctl --endpoints=127.0.0.1:16379 put write-test ok
```{{copy}}

Replace REVISION with the header revision after deletion. Defragmentation can block requests. Only the isolated training member is in scope.

</details>

Terminal help: `startexam help T14`
