# Where the Attack Flips: Security Boundary Explanations for LLM Agent Attacks

Fanghao Song and Chang Liu, Ohio University.

When an LLM agent is attacked successfully, a detector can say that a step looks suspicious. It cannot say which line of which file made the attack work, or what smallest change would have stopped it while keeping the task working. We propose security boundary explanation. Given a successful attack trajectory, we build a neighborhood of nearby executions by editing one unit at a time. A unit can be a line in a skill file, a paragraph of third party text, a tool argument, or a missing safety constraint. Each neighbor is replayed in a sandbox and checked twice. Did the attack still succeed? Did the normal task still complete? The smallest edit that flips the attack to failure while keeping the task complete identifies the security boundary. The output is an explanation packet with the attack location, the minimal neutralizing edit, and the replay evidence, which can also be turned into a regression test for future versions of the artifact.

## Repository layout

- `paper/main.tex` and `paper/references.bib`: the paper draft (Springer LNCS format).
- `experiments/`: planned. The first pilot targets skill file injection pairs from the public Skill-Inject benchmark, run with a small local model in an isolated sandbox.

Third-party benchmarks and code used for evaluation are not included in this repository. A local `vendor/` folder may exist during development and is excluded by `.gitignore`. Get those projects from their own repositories if you need them.

## Reproducing experiments

No experiments have been run yet. This repository currently holds the paper outline and method design. Pilot scripts and results will be added here as they are produced, with the sandbox setup documented alongside them. Attack trajectories are only ever replayed inside an isolated sandbox, never against real systems.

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
