# Publishing on GitHub

The folder may be created as a repository only after the public Git tree has been reviewed. The internal source audit file, generated ZIPs, credentials, caches, and raw traces are excluded by `.gitignore` and must not be uploaded.

## 1. Repository

The target repository is [Arthas325/MemClarifyBench](https://github.com/Arthas325/MemClarifyBench). At preparation time it was reachable and had no `main` branch, so the first push will establish `main`. Do not add a README, `.gitignore`, or license through the GitHub form: this folder already has them.

This release targets `https://github.com/Arthas325/MemClarifyBench.git`, uses `main` as the branch, and attributes the release to Xinyan Hu. The verified HTTPS remote is configured under the name `public`.

## 2. Review the Git tree locally

The local repository is already initialized and staged. Check it before committing:

```powershell
git status --short
git status --short --ignored
```

Before committing, confirm that the output has no `release/`, `reproduction/source_snapshot/`, `.env`, `__pycache__`, raw traces, or experiment ZIP. The expected command-line entry points are:

```powershell
python verify_release.py
python -m code.scripts.check_dataset
python -m unittest discover -s code/tests -v
python run.py runner.par_batch --cases 1 --conditions NoMem --agent codex --check --jobs 1
```

Run all four. The final command is only a configuration preview and does not call a model.

## 3. Commit and push

After reviewing the staged tree, run:

```powershell
git commit -m "Release MemClarifyBench v1.0"
git push -u public main
```

The machine's global Git author currently differs from the publication attribution in `CITATION.cff`. For this commit only, record the public author as:

```powershell
git -c user.name="Xinyan Hu" -c user.email="<PUBLIC_GITHUB_EMAIL>" commit -m "Release MemClarifyBench v1.0"
```

Use the GitHub account's verified or noreply email. Do not expose a private corporate address in public commit metadata unless that is deliberate.

GitHub authenticates HTTPS with a browser sign-in or a fine-grained personal access token. A normal password is not accepted. The push requires the account to have write access to `Arthas325/MemClarifyBench`.

Do not use `git add .` until the first `git status` has been inspected. If Git asks for authentication, use the GitHub browser sign-in or a fine-grained personal access token; never paste a token into a file, commit, issue, or command recorded in the repository. SSH is also supported if the account already has a key.

## 4. Repository object format and future updates

`Arthas325/MemClarifyBench` uses the SHA-256 Git object format. The repository must therefore be cloned with a Git build that supports SHA-256 repositories; do not initialize a fresh SHA-1 repository and try to merge it later. Use the GitHub web editor for a one-file documentation fix, or use WSL's `git 2.53` (already available on this machine) for multi-file changes. Confirm from the new workspace before editing:

```bash
git rev-parse --show-object-format
```

It must print `sha256`.

The initial publication used a clean, verified snapshot. Do not rewrite `main` casually: GitHub Actions and links refer to the current commit. Make later changes as normal new commits and push them, preserving the existing branch history.

`release/`, `reproduction/source_snapshot/`, raw traces, credentials, and scratch caches remain local and ignored.

## 5. Git LFS

The ZIP is about 7 MB, but the unpacked Git tree is about 8 MB. GitHub's per-file limit is far above the largest attachment, so LFS is unnecessary for this release. Do not commit the outer ZIP as a second copy of the dataset. Publish it as a GitHub **Release** asset instead if a downloadable archive is desired.

GitHub Release workflow after the commit is pushed:

1. Open **Releases**, select **Draft a new release**.
2. Tag the release `v1.0.0`; target `main`.
3. Title it `Memory-Guided Clarification Benchmark v1.0`.
4. Add a short changelog and cite the dataset card, reproduction guide, and release record.
5. Attach `release/Memory-Guided-Clarification-Benchmark-v1.0.zip` and its `ARTIFACT_SHA256.json` if an additional archive is needed.

## 6. Repository settings

- Enable branch protection on `main` after the initial push.
- The GitHub Actions workflow runs the verifier and tests on Python 3.12 and 3.13 without secrets or network model calls.
- Add topics such as `benchmark`, `clarification`, `agent-memory`, `office-agents`, and `reproducible-research`.
- In the repository sidebar, confirm the license label is shown. The mixed dataset/code licensing is explained in [SECURITY_AND_LICENSING.md](SECURITY_AND_LICENSING.md); GitHub may choose a single detected license label, so the README and license files are authoritative.
- The release already attributes version 1.0 to Xinyan Hu. Add the manuscript citation and repository URL when the public DOI or paper version is available.

## 7. Privacy check

The public Git history must not contain a credential. If a secret is accidentally committed and pushed, rotate it first, then remove it from Git history and purge cached GitHub references. Merely deleting the file in a later commit is insufficient. Never include the private `reproduction/source_snapshot/SOURCE_SNAPSHOT.json`, raw model traces, or private deployment configuration.

## 8. Archive the exact release

After pushing and verifying the release page, archive the repository through Zenodo or an equivalent DOI service. Cite the resulting repository, dataset DOI, version, and manuscript separately. The benchmark's public evidence boundary is described in [RESULTS.md](RESULTS.md): raw traces are private, so public users verify package integrity and curated evidence, not a full trace-governed rebuild.
