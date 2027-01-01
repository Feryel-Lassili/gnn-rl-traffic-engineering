# GNN + RL for Traffic Engineering

![CI](https://github.com/Feryel-Lassili/gnn-rl-traffic-engineering/actions/workflows/ci.yml/badge.svg)

A reinforcement learning agent that learns to spread traffic across a network to avoid congested links. A graph neural network (GNN) reads the network, and the agent sets link weights so that traffic is routed through less loaded paths.

> **Status:** work in progress. The simulator is being built step by step.

## Problem

In a network, some links get saturated while others stay almost empty. Default shortest-path routing ignores link load. The goal is to lower the **maximum link utilization** (traffic on a link divided by its capacity) compared to standard routing.

## Approach

1. **Simulator:** a Gymnasium environment with a network topology, traffic demands and shortest-path routing.
2. **Baselines:** hop-count shortest path (OSPF-like) and ECMP.
3. **Agent:** a GNN encoder over the topology and a PPO policy that adjusts link weights.
4. **Evaluation:** unseen topologies and link failures, with honest comparison against the baselines.

## Roadmap

- [x] Project structure, tests and CI
- [x] NSFNET topology (14 nodes, 21 links)
- [ ] Traffic matrix generator
- [ ] Routing and link utilization
- [ ] Baselines
- [ ] Gymnasium environment
- [ ] GNN + PPO agent
- [ ] Evaluation on unseen topologies (GEANT2)
- [ ] Docker, MLflow tracking, API demo

## Repository structure

```
src/te_env/     simulator code (topology, traffic, routing)
tests/          unit tests
configs/        experiment settings
notebooks/      exploration and figures
.github/        CI workflow
```

## Getting started

```bash
git clone git@github.com:Feryel-Lassili/gnn-rl-traffic-engineering.git
cd gnn-rl-traffic-engineering
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
pip install pytest
pytest
```

## Use of AI

I use an AI assistant (Claude, by Anthropic) for explanations, code review and some code drafts.

## License

To be decided.