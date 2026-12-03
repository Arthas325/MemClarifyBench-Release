# Memory-Guided Clarification Benchmark

Public release of the office-agent clarification benchmark (version 1.0, 2026-12-03). The benchmark asks whether an agent can distinguish (M) ambiguity that the user's prior memory can resolve from (I) ambiguity that the user must decide in the current interaction.

Primary public repository: https://github.com/Arthas325/MemClarifyBench-Release

## Start here

- [Quickstart](docs/QUICKSTART.md): configure the control model and harness, probe, run a scored pair, and inspect results.
- [中文快速开始](docs/QUICKSTART.zh-CN.md) and [中文文档索引](docs/zh-CN/README.md): complete Chinese setup, reproduction, results, and maintenance guidance.
- [Dataset card](docs/DATASET_CARD.md): composition, fields, provenance, audit scope, and known limitations.
- [Evaluation protocol](docs/EVALUATION_PROTOCOL.md): conditions, prompts, pairing, metrics, and reporting rules.
- [Reproduction guide](docs/REPRODUCTION.md): offline checks, a one-case live probe, full runs, and formal-table boundaries.
- [Results summary](docs/RESULTS.md): the formal table and the evidence that is and is not included.
- [Security and licensing](docs/SECURITY_AND_LICENSING.md): credentials, private trace policy, and licenses.
- [Release record](docs/RELEASE_RECORD.md): verification environment, results, and evidence scope.

## Package layout

```text
data/
  dataset.csv                 Frozen 200-case benchmark (UTF-8 BOM + CRLF)
  dataset_guide_zh.md         Construction guide and field-level semantics (Chinese)
  attachment_index/           Case-to-file index, no answer material
  persona_coarse.json         Fixed simulator reference answers
attachments/files/id_<N>/    321 synthetic office files for 128 cases
code/
  runner/                     Harness adapters, execution, and question/judging chain
  scripts/check_dataset.py    Dataset and attachment structural checks
  scripts/build_master_analysis.py
  verify_release.py           Offline package verification
  tests/                      Offline contract tests
requirements-live.txt         Dependencies for live runs and C3 MCP
results/formal/               Seven formal result CSVs and seed provenance
audit/human_review/           40-case human review report, records, and metrics
reproduction/                 Reproduction logs; generated outputs stay out of formal/
```

## Quick verification

No model API key or external service is needed. From the repository root:

```bash
python verify_release.py
python -m code.scripts.check_dataset
python -m unittest discover -s code/tests -v
python run.py runner.par_batch --cases 1 --conditions NoMem --agent codex --check --jobs 1
```

The fourth command only prints the configuration fingerprint and planned unit count; it does not call a model. GitHub publishing and release instructions are in [GITHUB_PUBLISHING.md](docs/GITHUB_PUBLISHING.md).

For a live run, install `requirements-live.txt`, configure the control endpoint and one harness, then run the configuration probe before a benchmark unit. See [Quickstart](docs/QUICKSTART.md). The repository never auto-loads `.env`; use the process environment or `python run.py --env-file private.env ...`. Keep run output outside the Git tree with `EXP_ROOT` and `EXP_CACHE_DIR`.

The formal results are the files in `results/formal/`. A rerun of the analysis script defaults to writing under `reproduction/generated/actual/` because raw model traces are intentionally not distributed. See [Reproduction guide](docs/REPRODUCTION.md) before attempting a live rerun.

## Benchmark at a glance

| Item | Value |
|---|---:|
| Cases | 200 |
| Ambiguity points | 1,023 (M 360 / I 663) |
| Memory records | 1,152 (P 360 / N 394 / I 398) |
| Cases with attachments | 128 |
| Attachment files | 321 |
| Task categories | 7 first-level / 31 second-level |
| Human-reviewed subset | 40 cases (targeted, not random) |

The dataset is synthetic and intended for relative comparisons under a fixed protocol. It is not a sample of real-user clarification behavior.

## Citation

Use [CITATION.cff](CITATION.cff). Cite the associated manuscript separately when it becomes available; the CFF intentionally does not invent an unpublished manuscript title.

## License

Dataset content and synthetic attachments are released under CC BY 4.0. Software is released under the MIT License. See [SECURITY_AND_LICENSING.md](docs/SECURITY_AND_LICENSING.md) for the exact scope.
