# Internal Workings: Agent Framework Guide

This directory contains deep-dive guides on building and deploying AI agents for Housing Assistant using LangGraph, MLflow, and Databricks.

## Quick Start

**Read in order (Total: ~2 hours):**
1. **01-langgraph-agents-101.md** — LangGraph fundamentals (20 min)
2. **02-agent-implementation-guide.md** — Housing Assistant design (40 min)
3. **03-mlflow-evaluation-deployment.md** — MLflow integration (30 min)
4. **04-lakebase-auth-state.md** — User state management (25 min)

## Key Concepts

**LangGraph**: Graph orchestration for multi-step reasoning (StateGraph, nodes, edges, ToolNode)

**MLflow**: Experiment tracking, model registry, and serving endpoints

**Lakebase**: Managed Postgres for user state (5 core tables, SSO auth, Alembic migrations)

**Databricks**: DatabricksSession for lakehouse, WorkspaceClient for Lakebase

## Getting Started

- **Quick demo**: Read 01, skim 02, look at `agents/agent.py`
- **Production**: Read all 4 in order, follow Day 1-5 roadmap from 02
- **Debugging**: Check `housing.app.agent_traces` for agent history

---

**Author**: Naineel Soyantar | **Last Updated**: 2026-05-11
