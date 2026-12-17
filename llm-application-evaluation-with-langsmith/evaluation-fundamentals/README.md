# Evaluation Fundamentals

## AI Application Evaluation

- Evaluation systematically assesses how well AI applications perform against a representative set of inputs with known expected outputs.
- It is essential because traditional testing fails due to model output variability and the existence of multiple valid responses for the same input.
- Comprehensive evaluation examines three dimensions:
  - **Task performance** (accuracy)
  - **Cost** (financial resources)
  - **Latency** (response time)
- Evaluation-driven development emphasizes defining success criteria upfront across all dimensions, focusing development efforts on achieving specific, measurable goals before writing a single line of code.

## Evaluation Dataset

- Each evaluation example consists of:
  - **Inputs**: data provided to the application
  - **Reference outputs**: expected results
  - **Metadata**: for filtering/grouping
- A complete evaluation dataset is a collection of well-chosen examples that represent the range of scenarios the application will encounter.
- It is a critical foundation of AI development that forces clarity about requirements and helps domain experts communicate expectations effectively.
- Quality depends on both **coverage** (representing the range of inputs) and **accuracy** (providing clear reference outputs).
- It can be curated through manual creation by domain experts, collection of real-world examples, algorithmic generation, or hybrid approaches.

## Evaluation Methodologies

| Method | Description | When to use |
| --- | --- | --- |
| **Algorithmic Evaluation** | Programmatic comparison using custom functions. Examples include exact matching, similarity metrics, and domain-specific calculations. | Reference outputs are available and objective criteria can be defined as code. |
| **AI as Judge** | Using AI to evaluate AI outputs. | Variation is allowed, with either reference outputs or clear criteria. |
| **Human Evaluation** | Expert reviewers or crowd-sourced evaluation. | Variation is allowed, with no reference outputs or clear criteria. |

## LangSmith

- A purpose-built evaluation platform that integrates with AI development workflows, offering visualization capabilities, metrics dashboards, and efficient dataset management.
- Setup requires creating an account, generating an API key, and configuring environment variables for tracing and project identification.
- Organizes data hierarchically:
  - **Projects**: collections of traces
  - **Traces**: sequences of application steps
  - **Runs**: individual steps with detailed metrics
- Supports creating and managing evaluation datasets with version history tracking and collaboration features.
- Provides three main experiment views:
  - **Experiments Page**: comparison charts, key metrics
  - **Experiment Detail**: individual examples with performance indicators
  - **Example Detail**: specific inputs, outputs, and reference outputs
