## L30b · Policy scope and leftover Flannel state

Network 18   /   A planned migration removed the Flannel DaemonSet. New sandbox errors still mention flannel.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the standard path containing old CNI config and the previous plugin name

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L30b.answer`

Select **Check** after solving. For details run `verifyexam L30b`. Read the prompt again with `cat ~/L30b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L30b.answer`

```plain
/etc/cni/net.d flannel
```{{copy}}

```bash
sudo ls -la /etc/cni/net.d
sudo journalctl -u containerd -n 60 --no-pager
k get ds -A
```{{copy}}

Check which configuration the runtime loaded. Compare installation records and the replacement agent on that node. During an authorized drained migration, preserve then move aside only the confirmed obsolete file. Follow the vendor cutover procedure. Test newly attached Pods.

An old attachment can keep working after the installer disappears. Test a newly created Pod before declaring migration complete.

</details>

Terminal help: `startexam help L30b`
