# HUGGINGFACE AGENT COURSE NOTEBOOK

This repository contains the code and resources that was used to complete the HuggingFace Agent Course.

It includes implementations of various agents, integration with different LLMs, and examples of how to use these agents for different tasks.

It used my own self-developed agent framework [OpenAgentKit](https://github.com/justkiet/openagentkit).

Feel free to explore the code, run the examples, and modify them to suit your needs! 

## Repository Structure

```
src/
├── core/                  # Core foundation of the agent framework
├── integrations/          # Integrations with different external frameworks and LLMs
├── functions/             # Custom functions for the agents to use
├── clients/               # Clients for data loading and submission
├── schemas/               # Data schemas for tasks and responses
├── main.py                # Main pipeline to run the agents
└── constants.py          # Constants used across the project
```

## Getting Started
To get started with the code, clone the repository and install the required dependencies. You can then run the `main.py` script to see the agents in action.

The project uses `uv` for for library management. Make sure to install the dependencies using:

```bash
uv sync
```

You can run the main pipeline using:

```bash
uv run src/main.py
```