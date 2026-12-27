<img src="wordmark.png" width="156" alt="H3 Revival">

# H3 Revival website

[English](https://h3revival.github.io/) · [Português](https://h3revival.github.io/pt-br/) · [Community](https://github.com/orgs/H3Revival/discussions)

This repository hosts the bilingual public site for H3 Revival. It covers the Allwinner H3 roadmap, the initial Q44 target and validation criteria. Firmware source and downloads are pending V1 hardware validation.

## Contribute

[Report a website issue](https://github.com/H3Revival/h3revival.github.io/issues/new/choose) or send a pull request. Changes to shared content should cover both `index.html` and `pt-br/index.html`. Keep the status of each board and release consistent with the [compatibility policy](https://github.com/H3Revival/.github/blob/main/HARDWARE_COMPATIBILITY.md).

## Preview and validate

Run from the repository root with Python 3.10 or newer.

```sh
python3 scripts/validate_site.py .
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [English](http://127.0.0.1:8000/) and [Português](http://127.0.0.1:8000/pt-br/). Check navigation, language switching and both color themes on narrow and wide screens.

Pull requests run static validation. The [Pages workflow](.github/workflows/pages.yml) publishes the staged files from `main`. Include new public assets in the staging step.

[Report a vulnerability privately](https://github.com/H3Revival/h3revival.github.io/security/advisories/new) · [Share hardware details](https://github.com/H3Revival/.github/issues/new?template=hardware_support.yml)
