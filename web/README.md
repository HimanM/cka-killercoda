# CKA Practice site

The static site shares its exercise IDs, prompts, answers and links with the Killercoda course. Use Python 3.10 or later. No package installation, runtime server or external fonts are required.

## Preview locally

Run these commands from the repository root. The builder requires an empty output directory to avoid publishing unrelated files.

```sh
python3 engine/build_scenarios.py
site=$(mktemp -d)
python3 web/build.py --output "$site"
python3 -m http.server 8080 --bind 127.0.0.1 --directory "$site"
```

Open <http://127.0.0.1:8080/>. Press `/` to search. Enter an exact exercise ID and press Enter to open it. Bookmarks are local to the browser and site origin. Code copying uses the browser clipboard on localhost or HTTPS.

## Content and tests

- Edit the course source under `engine/`. The site reads the generated Killercoda steps and checks them against the enriched question bank. Written review sets use the original prompt and review-specific answers where available.
- `engine/answers/help.json` supplies hints and worked answers. `engine/answers/navigation.json` supplies the explanation, search terms and official documentation. Keep exam documentation links within the published allowlist.
- `engine/answers/guide.json` identifies the matching PDF under `docs/`, page numbers and inspection-only YAML excerpts. The build publishes this edition as `guide.pdf`.
- Update the course, guide, mappings and generated scenarios together. Commit the sources and generated Killercoda files. Do not commit the static build directory.

The Pages workflow checks generated files, runs the engine regression tests, checks JavaScript syntax and validates the site before deployment. The static build checks local links, fragment targets, allowed outbound links, page metadata and sitemap entries.

## Publishing

Set **Settings → Pages → Source** to **GitHub Actions**. Push to `main` or run **CKA practice site** manually on `main`. Pull requests run validation only.

For this project the default address is `https://himanm.github.io/cka-killercoda/`. In [Pages settings](https://github.com/HimanM/cka-killercoda/settings/pages) enter `cka.himanm.com` as the custom domain and save. Create the DNS record below, with no protocol or repository path. Enable **Enforce HTTPS** once GitHub issues the certificate.

| Type | Host | Target |
| --- | --- | --- |
| CNAME | cka | himanm.github.io |

The workflow reads the current URL from GitHub Pages. After changing DNS and the custom domain in Pages settings, rerun the workflow to refresh canonical URLs, social previews and the sitemap. Repository variable `CKA_SITE_URL` optionally overrides discovery. Local builds default to `https://cka.himanm.com/` and accept `--base-url` with a full HTTPS project URL.

Navigation and assets use relative links. Search engines read `robots.txt` at the domain root. When serving from a GitHub project path, submit the generated project sitemap directly.

## Assets

The supplied astronaut cat artwork is used for the social thumbnail, header, favicon and touch icon. Open Sans is served locally under the [Apache 2.0 license](assets/OpenSans-LICENSE.txt).
