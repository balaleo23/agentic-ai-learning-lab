
Below is a detailed, module‑wise note set for Andrew Ng’s Agentic AI course, capturing the most important points and vocabulary you can reuse while teaching.

***

## Module 1 – Introduction to Agentic Workflows

**Goal:** Understand what makes AI “agentic” and why multi‑step workflows beat single prompts.

- **What is Agentic AI?**
 - Systems where an AI **agent** can take actions over multiple steps, not just answer a single prompt.
 - Focus on workflows: perceive → decide → act → observe → iterate, often with external tools.

- **Degrees of autonomy**
 - Assistant style: single or few prompts; human drives every step.
 - Semi‑autonomous: AI proposes plans and actions; human approves key steps.
 - Highly autonomous: AI executes plans, calls tools, and self‑corrects with minimal supervision.

- **Benefits of agentic AI**
 - Handles long, complex tasks (research, customer support, analytics) better than one‑shot prompts.
 - More reliable: you can insert checks, evaluations, and human‑in‑the‑loop.

- **Agentic applications & task decomposition**
 - Decompose a business process into steps: gather data → analyze → synthesize → act → report.
 - Identify where LLMs are best (reasoning, summarizing) vs. where tools are best (search, databases, code, APIs).

- **Evaluation mindset from day one**
 - Always ask: how will this agent be evaluated and improved? (metrics, test cases, error analysis).
 - Evals become a core part of building and iterating on workflows.

***

## Module 2 – Reflection Design Pattern

**Goal:** Build agents that critique and improve their own outputs through iterative reflection.

- **Why reflection instead of “just one big prompt”?**
 - Direct generation often gives mediocre or brittle results on complex tasks.
 - Reflection lets the agent review its own output, find issues, and try again, improving quality.

- **Basic reflection loop**
 1. Generate an initial answer to a task.
 2. Use a **reflection prompt** (often a second call) to critique the answer.
 3. Produce an improved answer using the critique.
 4. Optionally repeat until quality thresholds are met.

- **Use cases shown in the course**
 - Chart generation workflow: generate chart spec → reflect on correctness and clarity → revise chart.
 - Document writing / reports: draft → self‑review (structure, completeness, correctness) → improved draft.
 - Database query tasks: generate a query → reflect on whether it answers the question and is safe → adjust.

- **Evaluating reflection**
 - Compare quality of outputs with and without reflection using small eval sets.
 - Incorporate external feedback (e.g., human ratings or automated checks) into the reflection step.

- **Key mental idea:** reflection turns the LLM into both **writer** and **editor**, reducing reliance on perfect prompts.

***

## Module 3 – Tool Use Design Pattern

**Goal:** Enable AI to interact with external systems—databases, APIs, web search, code execution—so it can act, not just talk.

- **What is a tool?**
 - Any external function the AI can call with parameters to do work: DB lookup, HTTP request, Python code, email sending, etc.
 - Tools bridge the gap between language and action.

- **Creating tools from functions**
 - Wrap Python functions with structured signatures (e.g., JSON schema or function calling spec).
 - Provide clear descriptions and types so the LLM knows when and how to call them.

- **Tool syntax and patterns**
 - Function calling: LLM outputs a function name and arguments instead of plain text when it decides a tool is needed.
 - Code execution: LLM writes code that is then executed in a sandbox to perform computations or data processing.
 - Model Context Protocol (MCP): standardized way to expose tools (APIs, systems) to LLMs in a consistent interface.

- **Typical labs & workflows**
 - Turning pure Python functions into tools the agent can call (e.g., calculator, database query, email sender).
 - Email assistant workflow: understand a request → choose tools (calendar, email, CRM) → call them → summarize actions back to user.

- **Key mental idea:** think “LLM as controller, tools as actuators and sensors.” The power comes from orchestrating tools, not from the model alone.

***

## Module 4 – Practical Tips for Building Agentic AI

**Goal:** Learn how to evaluate, debug, and optimize agentic systems for real‑world use.

- **Evaluations (evals)**
 - Build test sets: representative prompts + expected behavior or rubric.
 - Use evals to compare models, prompts, reflection variants, and tool strategies.
 - Treat evals as a development loop: design → measure → modify → re‑measure.

- **Error analysis**
 - Systematically inspect failures: categorize them (hallucination, tool misuse, wrong plan, formatting errors).
 - Prioritize issues that matter most to the application’s goals (e.g., correctness vs. style).
 - Use error patterns to decide next changes (better schemas, stronger guards, more reflection, different tools).

- **Component‑level evaluations**
 - Instead of only measuring end‑to‑end outputs, evaluate individual steps: planner, tool‑caller, summarizer, reflector.
 - This makes debugging easier and improvements more targeted.

- **Latency and cost optimization**
 - Reduce unnecessary model calls; combine steps where safe; cache intermediate results.
 - Balance small/cheap models vs. large/expensive models within the same workflow.

- **Development process summary**
 - Start simple, instrument everything, add complexity (reflection, more tools, more agents) only when needed.
 - Keep evaluation and logging in place from the beginning, not as an afterthought.

***

## Module 5 – Planning & Multi‑Agent Patterns

**Goal:** Build highly autonomous agents that can plan multi‑step workflows and coordinate multiple specialized agents.

### A. Planning workflows

- **Why planning?**
 - Complex tasks (research, market analysis, customer support) need multiple steps that may change based on intermediate results.
 - A planner agent uses the LLM to break a task into sub‑tasks and order them logically.

- **Creating and executing plans**
 - The planner generates a structured plan (e.g., list of steps with goals and tool hints).
 - An executor agent walks the plan: executes each step, calls tools, and feeds results back into the plan or next steps.
 - Planning with code execution: the agent can generate and run code at planning or execution time for more precise control.

- **Customer service agent lab**
 - Intake user request → plan actions (retrieve data, check policies, draft response) → call tools (CRM, ticketing) → finalize reply.

### B. Multi‑agent workflows

- **Why multiple agents?**
 - Mirror a team: different agents specialize (researcher, analyst, writer, reviewer, coordinator).
 - Specialization improves performance and makes systems easier to scale and reason about.

- **Agent roles and communication**
 - Coordinator agent: assigns tasks, routes information between agents.
 - Specialist agents: each focused on a narrow job with its own prompts, tools, and evaluation criteria.
 - Communication patterns: serial (A → B → C), parallel (A → B & C), and iterative loops (A ↔ B).

- **Market research team lab**
 - Agents for web research, data cleaning, analysis, and report writing collaborate to produce a comprehensive market report.
 - Coordinator ensures coverage of requirements and integrates partial outputs.

- **Key mental idea:** treat agents like **software services** or **team members** with clear APIs, roles, and contracts, not like one giant “do everything” LLM.

***

## Big-picture mental model (for yourself)

When revising or teaching, keep these **four design patterns** and their questions in mind:

- **Reflection:** How does the agent review and improve its own work?
- **Tool use:** What tools does it have, and how does it choose and call them?
- **Planning:** How does it break down and sequence complex tasks?
- **Multi‑agent:** Which specialized agents are needed, and how do they coordinate?

Everything in the 5 modules is essentially about learning to design, implement, and evaluate these four patterns in Python so they are robust enough for production.