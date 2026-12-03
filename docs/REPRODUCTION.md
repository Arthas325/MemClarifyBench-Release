# Reproduction Guide

## 1. What can be verified without external services

Use Python 3.12 or newer. The offline checks require only the standard library:

```bash
python verify_release.py
python -m code.scripts.check_dataset
python -m unittest discover -s code/tests -v
python run.py runner.par_batch --cases 1 --conditions NoMem --agent codex --check --jobs 1
```

Run from the repository root. The last command is a read-only preview, not a model call. `check_dataset.py` is run as a module so its relative `data/` and `attachments/` paths resolve consistently. Expected results:

- `check_dataset.py`: all checks pass, 200 cases, 1,023 points, 1,152 memories, and 128 case/attachment matches.
- `verify_release.py`: dataset SHA-256 `624a9464...ab9e0`, 321 indexed attachments, all three human-review counts, seven table shapes, 33 seed-provenance rows, and every packaged file hash pass.
- Contract tests: six tests pass and stage only case 1's attachment into a temporary package-local work directory. Remove any test artifact under `reproduction/work/` afterward.

These checks do not call a model, harness, or memory service. They verify package integrity, not the behavior described by a new benchmark run.

## 2. Rebuilding formal outputs

The formal CSVs were built from private archived traces. The public release includes the resulting tables and `results/formal/provenance.json`, with raw-case selections removed.

To rebuild the formal tables on an authorized machine, place the archive checkout where `code/scripts/build_master_analysis.py` expects it, install the analysis dependencies, and explicitly opt in:

```bash
python -m pip install -r requirements-analysis.txt
export PAPER_HISTORY_RUNS=/absolute/path/to/private/historical/runs
export EXP_ALLOW_FORMAL_OVERWRITE=1
python code/run.py scripts.build_master_analysis
```

On PowerShell, use `$env:PAPER_HISTORY_RUNS="..."` and `$env:EXP_ALLOW_FORMAL_OVERWRITE="1"`. The script refuses to write formal results without that opt-in. It fails on any case point-set mismatch before writing tables.

Do **not** publish those raw traces merely to make the formal tables independently regenerable. They can contain unrelated model output and private endpoint details. To publish an independently reproducible trace subset in a future version, ingest, redact, and review it as a separate artifact with explicit hashes.

## 3. Live model runs

Live runs need substantially more than the four Python packages used by the formal analysis:

1. An installed harness executable matching the adapter: Codex CLI, Claude Code, OpenCode, OpenClaw, or a Tac WebSocket server.
2. An OpenAI-compatible endpoint for the agent and control-plane calls.
3. An OpenAI-compatible endpoint and key for the simulator, supplied through `EXP_SIM_BASE_URL`, `EXP_SIM_MODEL`, and `EXP_SIM_API_KEY`.
4. A matching model identifier in the relevant `EXP_*_MODEL` variable.
5. For C3, `TAC_MEMORY_BASE` and `TAC_MEMORY_TOKEN`, plus the route-B MCP configuration.

No credentials or private service URL is embedded in this release. Use a secret manager or an untracked environment file; do not write a key into `code/`, `config`, or a trace. The sample values in `.env.example` are placeholders.

Optional variables:

| Variable | Use |
|---|---|
| `EXP_DATA_CSV` | Point to another immutable dataset snapshot |
| `EXP_ROOT` | Redirect runs, work directories, and caches |
| `EXP_CACHE_DIR` | Keep parser/router/judge caches outside the package |
| `PAPER_HISTORY_RUNS` | Private historical trace root for full-table rebuilding |
| `EXP_SIM_BASE_URL`, `EXP_SIM_MODEL`, `EXP_SIM_API_KEY` | Simulator, parser, and judge endpoint |
| `TAC_MEMORY_BASE`, `TAC_MEMORY_TOKEN` | C3 memory service |
| `EXP_CODEX_JS`, `EXP_CLAUDE_EXE`, `EXP_OPENCODE_EXE`, `EXP_OPENCLAW_MJS` | Harness executable discovery |
| `EXP_CODEX_MODEL`, `EXP_OPENCODE_MODEL`, `EXP_OPENCLAW_MODEL`, `EXP_TAC_MODEL` | Harness-specific model IDs |

The formal run used a fixed virtual date of 2026-10-23. Do not change it without treating the result as a new protocol.

## 4. Required run sequence

Start with a one-case preview and a one-case live probe. A batch without a successful probe is not a valid reproduction.

```bash
# Read-only preview: configuration fingerprint and unit count; no model call.
python code/run.py runner.par_batch --cases 1 --conditions NoMem --agent codex --check --jobs 1

# Live probe: requires Codex and the simulator environment. It must produce a plan.
python code/run.py runner.par_batch --cases 1 --conditions NoMem --agent codex --jobs 1 --tag probe
```

Check the probe trace under the redirected or default `reproduction/work/` tree. Then run a limited case set before considering a full batch:

```bash
python code/run.py runner.par_batch --cases 1-3 --conditions NoMem,Oracle-P,AllMem --agent codex --injection prompt --jobs 2 --tag smoke_prompt
```

It is a new protocol if the prompt text, parser, matcher, simulator, turn budget, virtual date, point set, or 200-case input changes. Record the resulting `config_fp`; never merge rows with different fingerprints into a single formal table.

## 5. Harness-specific boundaries

The original study did not have a uniform environment for all rows. Preserve and report these differences:

- Codex required a wider sandbox to use MCP (`danger-full-access`); other rows use different permission modes.
- Claude runs used isolated `CLAUDE_CONFIG_DIR` and strict MCP configuration. Do not assume the adapter's default launcher exists on your machine; set `EXP_CLAUDE_EXE`.
- OpenCode needs a provider/model ID in `provider/model` form and an isolated `OPENCODE_CONFIG`. Its early NoMem and native runs are also less complete than later C3 rows.
- OpenClaw requires serialized Gateway use for C3, native human tools disabled, and clean bootstrap files. Its adapter is deliberately verbose about these requirements.
- Tac C3 is route-B prefetch with top-k 5, not free agent-initiated retrieval. It has no native C2 row in the formal design.

The code is an experiment harness, not a hardened production service. Some adapters intentionally use broad permissions to read files. Review the exact command line and sandbox switch before running any new harness.

## 6. Analysis dependencies

`code/requirements-analysis.txt` pins the supported lower bounds used by the table builder. If an exact environment lock is required for a new paper revision, freeze a platform-specific lock from a tested environment and publish both the lock and the Python patch version. The released tables were not generated in a fresh venv, so this file is an analysis requirement, not a claim of byte-for-byte environment identity for the historical runs.

## 7. Expected output mapping

| Script | Output |
|---|---|
| `code/scripts/check_dataset.py` | Console structural checks |
| `code/verify_release.py` | Console integrity checks |
| `code/run.py scripts.build_master_analysis` | Safety default: `reproduction/generated/actual/` |
| `code/run.py runner.par_batch` | Per-run traces and bundles under `reproduction/work/` |

Never edit `results/formal/*.csv` by hand. Regenerate, compare, and document any difference in a new release version.
