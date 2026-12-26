In namespace `trace-one`, Service `track` must forward to Pod `store` on its named container port `http` (`80`). Currently, Pod `store` has label `app=catalog`, while Service `track` selects `app=track` and targets port `8080`.
- Repair Service `track` in place and verify its EndpointSlice and connectivity from Pod `probe`.

Keep Pod `store` and Pod `probe` in namespace `trace-one` intact, and preserve Service port `80` on `track`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
