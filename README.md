# Project Takeback

Human control. AI capability. Neither at the expense of the other.

Project Takeback is an open, model-independent methodology for assessing and improving human operability in AI-assisted engineering. The public site is intended for https://takeback.alexpitcher.co.uk. This repository is its source of truth.

- [Principles](docs/principles.md)
- [Assessment method](docs/method.md)
- [Recovery and takeover](docs/takeover.md)
- [Research and evidence](docs/research.md)
- [Practical toolkit](docs/toolkit.md)
- [Portable agent skill](skill/SKILL.md)
- [Assessment worksheet](templates/assessment.md)

## Build and preview

Python 3.10+; no API keys or external services are required at runtime.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python scripts/build.py
python scripts/check.py
python -m http.server 8000 --directory dist
```

Open http://localhost:8000. Edit Markdown in `docs/` and rebuild. The site deliberately uses no client-side framework or remote fonts. Contributions should preserve actual user control, cite evidence and distinguish proposals from demonstrated results.

## Publishing

Netlify reads `netlify.toml` (build command and `dist` output). Create a separate Netlify project connected to this repository and its `main` branch; add `takeback.alexpitcher.co.uk` as a custom domain, then configure the CNAME to the exact assigned Netlify hostname in the domain's authoritative DNS. Verify HTTPS and all public pages after deployment. Do not alter the parent website or assume DNS is configured from the presence of this file. Hosting remains replaceable: any static host can serve `dist/`.

Use local build and link checks before publishing. See [Netlify configuration](https://docs.netlify.com/build/configure-builds/file-based-configuration/) and [custom domains](https://docs.netlify.com/manage/domains/get-started-with-domains/).

MIT licensed.
