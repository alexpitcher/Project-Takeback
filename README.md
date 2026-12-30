# Project Takeback

Check you can still run what your AI built. Pick one job you normally leave to AI, do it yourself using only the written instructions, and fix whatever stops you.

Takeback is a guide, a worksheet and a set of instructions you can give an agent. It works with any AI model, or none. The public site is intended for https://takeback.alexpitcher.co.uk. This repository is its source of truth.

- [A small app, step by step](docs/example.md), with [the code](examples/plant-log)
- [A real project: PeerForum](docs/peerforum.md)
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

Netlify reads `netlify.toml` (build command and `dist` output). The deployment project is [`alexpitcher-takeback`](https://app.netlify.com/projects/alexpitcher-takeback), in the same Netlify team as the parent website. Its Netlify hostname is `alexpitcher-takeback.netlify.app`.

For continuous delivery, ensure the Netlify project's Continuous deployment settings link this repository and the production branch is `main`. In Domain management, add `takeback.alexpitcher.co.uk` as a custom domain and configure its CNAME to `alexpitcher-takeback.netlify.app` in the domain's authoritative DNS (unless Netlify DNS manages the record automatically). Verify HTTPS and all public pages after deployment. The initial upload alone does not establish Git continuous deployment or custom-domain routing. Do not alter the parent website or assume DNS is configured from the presence of this file. Hosting remains replaceable: any static host can serve `dist/`.

Use local build and link checks before publishing. See [Netlify configuration](https://docs.netlify.com/build/configure-builds/file-based-configuration/) and [custom domains](https://docs.netlify.com/manage/domains/get-started-with-domains/).

MIT licensed.
