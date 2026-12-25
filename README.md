# envdiff

A lightweight, zero-dependency CLI tool that compares `.env` against `.env.example` to catch missing or undocumented environment variables before they break your app—without ever reading or printing secret values.

## What It Does

* **Finds missing keys:** Flags variables present in `.env.example` that are missing from `.env`.
* **Flags extra keys:** Highlights variables in `.env` that haven't been documented in `.env.example`.
* **Safe by design:** Only parses variable names (`KEY`), never touching or displaying values.
* **CI & hook friendly:** Uses standard exit codes and supports JSON output for automation.

## Installation

Requires **Python 3.9+** and no external packages.

```sh
curl -O https://raw.githubusercontent.com/<your-username>/envdiff/main/envdiff
chmod +x envdiff
mv envdiff ~/.local/bin/
```

Or run it directly from a cloned repository:

```sh
git clone https://github.com/<your-username>/envdiff.git
cd envdiff
./envdiff
```

## Usage

Compare `.env` against `.env.example` in the current directory:

```sh
envdiff
```

Compare custom file paths:

```sh
envdiff .env.production .env.template
```

Fail on both missing **and** extra keys (strict mode):

```sh
envdiff --strict
# or
envdiff -s
```

Output results as JSON:

```sh
envdiff --json
# or
envdiff -j
```

## Exit Codes & Environment

* `0` — All keys match (or only extra keys exist without `-s`).
* `1` — Target/template file not found, missing keys detected, or extra keys found in `--strict` mode.
* Set `NO_COLOR=1` to disable ANSI terminal colors.
