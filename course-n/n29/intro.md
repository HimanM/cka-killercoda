In namespace `studio`, restore access to the existing Pod `front` through Service `front` without editing Service `front` or replacing either object:
- Preserve label `track=live` on Pod `front`.
- Forward `localhost:18080` to Service `front` port `80` and save the exact HTTP response body to `~/front.txt`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
