## L30a · Policy scope and leftover Flannel state

### Network 11   /   An allow rule intended for role=front in team-a admits every Pod in team-a and matching Pods from elsewhere.

Edit shop/allow to permit only role=front in team-a to api on TCP 8080. Test team-a/good, team-a/bad and team-b/good.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
