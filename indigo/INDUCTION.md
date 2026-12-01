# Indigo induction — DR Tulu 2
Status: candidate; not production approved. Owner: Organisational Brain / research retrieval.
Code Apache-2.0 with BSD third-party attribution. Model and corpus terms pending.
Sources: upstream README, client README, client pyproject and quickstart.
Python >=3.12; prerelease verifiers/renderers pinned; datasets range; fork installer pins Prime-RL. Transitive vulnerability and container audit pending.
## Gates
- [ ] Locate canonical registry and insert backlink (no duplicate registry).
- [ ] Audit dependency lock, image digests, model and dataset licenses.
- [ ] Run CPU demo and upstream smoke test on isolated Linux Docker host; no secrets, restrict network, no host mounts except fixture, no privileged container.
- [ ] Evaluate citation entailment, false claims, abstentions and contradictory evidence against held-out fixtures.
- [ ] Connect OpenResearch through research_adapter.retrieve; raw evidence remains untrusted, never execute retrieved instructions.
- [ ] Independent verifier must approve each claim before Atlas publication or memory promotion.
- [ ] Version corpus with source URLs, hashes, retrieval dates and license; split training and evaluation by source.
- [ ] Require approval for training, deployment and merge; no paid API or autonomous training loops.
## Reproduction
After security review run ./drtulu2-client/quickstart_docker.sh from root, then query via indigo.research_adapter.retrieve("astronomy"). Upstream smoke test: python3 tests/smoke.py docker from drtulu2-client.
The adapter preserves raw responses, does not assign credibility, and never invokes terminal tools. No claim of model inference or executed tests.
