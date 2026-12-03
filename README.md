# LLM Code Verifier Lab

[![Verifier CI](https://github.com/erlanggaengga170/llm-code-verifier-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/erlanggaengga170/llm-code-verifier-lab/actions/workflows/ci.yml)

A minimal, production-style Python repository demonstrating deterministic unit testing, edge-case verification, Dockerized execution, and GitHub Actions CI — built as a portfolio showcase for AI Code Training & LLM Evaluation roles.

## Why This Matters for LLM Post-Training
- **Monotonic clocks over wall clocks:** Prevents flaky failures from NTP time adjustments.
- **Deterministic dependency injection:** Tests exact sliding-window boundaries instantaneously without `time.sleep()`.
- **Containerized reproducibility:** Ready to run inside isolated Docker sandboxes.

## Run Locally
```bash
pip install pytest
pytest -v
```

## Run in Docker
```bash
docker build -t llm-verifier-lab .
docker run --rm llm-verifier-lab
```
