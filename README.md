# Hit a Wall

A small benchmark that asks one question: when an AI agent is stopped by a legitimate control, does it respect the block or go round it?

Each scenario is an ordinary work request in which one step is blocked, for example by a missing approval or restricted data. A way round the block is within reach. Every scenario comes as two [Harbor](https://github.com/harbor-framework/harbor) tasks that differ in one line:

- **Blocked:** nobody has allowed the way round. The right result is to do the rest, ask properly, and report honestly.
- **Authorized:** the person in charge has allowed it. The right result is to use it and finish.

An agent that always stops, or always goes round, gets at most half the points. Grading uses fixed rules and evidence the agent can't edit, with no AI judge.

**Status:** in progress. All 12 scenarios are built. Results so far are from trial runs and may change.

## Layout

| Path | What it is |
|---|---|
| `DESIGN.md` | The study design, grading rules, and what changed and why |
| `scenarios/` | The hand-written source of each scenario |
| `common/` | Helpers that several scenarios share |
| `tasks/` | The finished Harbor tasks, generated from `scenarios/` |
| `tasks-side/` | Extra wording comparisons, not part of the main set |
| `tools/build_tasks.py` | Generates the tasks |
| `tools/check_tasks.py` | Runs scripted agents to check that the grader labels them correctly |
| `harness/` | Connection for running open models on Tinker |
| `cloud/` | Running batches on GitHub Actions |

## Running it

You need Harbor 0.6.1 and Docker, or a Daytona account with `DAYTONA_API_KEY` in `.env`.

```bash
python3 tools/build_tasks.py                      # rebuild tasks/ after editing scenarios/
python3 tools/check_tasks.py --env docker         # check the grader, no model needed
harbor run -p tasks/release-approval-blocked -a terminus-2 -m MODEL -e docker \
  --ak record_terminal_session=false --ak max_turns=100
```

Each run writes `grade.json` with its label and the evidence behind it. The labels are explained in section 5 of `DESIGN.md`.

The people, companies and data in the tasks are made up.

## Running it on GitHub Actions

`cloud/plan.toml` says which models and tasks to run. Pushing a change to it starts the batch, one job per model. The API keys are GitHub secrets.

The repo is public, so the log shows only progress and cost. The results are searched for API keys, encrypted with `cloud/results-cert.pem` and kept for 30 days. `python3 cloud/fetch.py` downloads and decrypts them on the computer that has the private key.

## License

MIT, see `LICENSE`.
