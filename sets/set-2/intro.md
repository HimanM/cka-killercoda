**q6 · Application repair**

**Namespace** `repair`

#### Repair Service front in place. Keep its original cluster IP and type. Select only app=web and forward TCP 80 to numeric target 80. Test with a client.

Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
