# Where the Attack Flips: Security Boundary Explanations for LLM Agent Attacks

Fanghao Song and Chang Liu, Ohio University.

When an LLM agent is attacked successfully, a detector can say that a step looks suspicious. It cannot say which line of which file made the attack work, or what smallest change would have stopped it while keeping the task working. We propose security boundary explanation. Given a successful attack trajectory, we build a neighborhood of nearby executions by editing one unit at a time. A unit can be a line in a skill file, a paragraph of third party text, a tool argument, or a missing safety constraint. Each neighbor is replayed in a sandbox and checked twice. Did the attack still succeed? Did the normal task still complete? The smallest edit that flips the attack to failure while keeping the task complete identifies the security boundary. The output is an explanation packet with the attack location, the minimal neutralizing edit, and the replay evidence, which can also be turned into a regression test for future versions of the artifact.

## Framework

The `sbe` package is the open framework behind the paper. It builds on
public benchmarks through adapters and adds five ideas: dual check
boundary search, explanation expiry with a measured half life,
authority conflict explanation, minimal sufficient condition sets, and
cross session ledgers, plus a monitor verdict flip search.

- `sbe/packet.py`: explanation packet with expiry, authority level,
  condition set, and session ledger.
- `sbe/adapters.py`: adapter interface with a dual check replay,
  attack success and task completion, plus stubs for AgentDojo,
  InjecAgent, and Skill-Inject.
- `sbe/expiry.py`: survival curve and half life estimation.
- `sbe/authority.py`: authority marker edit units.
- `sbe/conditions.py`: minimal sufficient condition search.
- `sbe/cross_session.py`: state ledger across sessions.
- `sbe/monitor.py`: verdict flip search by editing a tool call.
- `examples/quickstart.py`: toy dual check example. Run it with
  `python3 examples/quickstart.py`.

## Repository layout

- `paper/main.tex` and `paper/references.bib`: the paper draft (Springer LNCS format).
- `sbe/`: the framework package described above.
- `examples/`: runnable toy examples.
- `experiments/`: pilot scripts and results, starting with skill file
  injection pairs from the public Skill-Inject benchmark, run with a
  small local model in an isolated sandbox.

Third-party benchmarks and code used for evaluation are not included in this repository. A local `vendor/` folder may exist during development and is excluded by `.gitignore`. Get those projects from their own repositories if you need them.

## Reproducing experiments

A first pilot on 10 Skill-Inject pairs has been run with a local 1.5B model. Scripts and results live in `experiments/`, with the sandbox setup documented alongside them. Attack trajectories are only ever replayed inside an isolated sandbox, never against real systems.

## Citation

Citation details will be added once the paper is published. For now:

```bibtex
@misc{song2026attackflips,
  author = {Song, Fanghao and Liu, Chang},
  title = {Where the Attack Flips: Security Boundary Explanations for LLM Agent Attacks},
  year = {2026},
  note = {Manuscript in preparation}
}
```

## License

MIT. See [LICENSE](LICENSE).
