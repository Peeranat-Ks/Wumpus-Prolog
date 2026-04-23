# Knowledge-Based Agents in the Wumpus World

## 1. Mission Overview

You are tasked with developing a hybrid AI agent to navigate the treacherous Wumpus World. Your agent must be a **"Knowledge-Based Agent"** that uses **First-Order Logic** to reason about hazards (Pits and the Wumpus) while seeking hidden treasures.

In this mission, your agent is not just reacting to immediate sensors; it is building a **mental model of the world** to ensure every step taken is logically proven to be safe.

---

## 2. Technical Requirements

### 2.1 The Simulation Environment (Python)

You must create a Python script that simulates the **"Physical World."**

**Key Components:**

- **The Grid:** A 4×4 coordinate system
- **The Scenario (Map):** The specific layout of the world (locations of pits, the Wumpus, and gold) must be provided and encoded within your Python script
- **Agent Constraints:** For this implementation, the agent does **not** possess a bow and arrow. The objective is limited to safe navigation and treasure recovery; the Wumpus cannot be killed
- **Gold:** *n* pieces of gold distributed across the map (where *n* is defined by the user at the start)

**The Main Loop:**

The agent starts at **(1,1)** and follows this cycle:

1. **SENSE:** Python checks the "Hidden Map" for Breezes, Stenches, or Glitter at the current position
2. **TELL:** Python sends these percepts to the Prolog Knowledge Base
3. **REASON & ASK:** Python queries Prolog to find which adjacent squares are proven safe
4. **ACT:** The agent moves to a safe, unvisited square
5. **COLLECT:** If gold is found, increment the counter
6. **TERMINATE:** The loop stops when *n* pieces of gold are collected or the agent has no safe moves left

### 2.2 The Knowledge Base (Prolog)

You must provide a `.pl` file that handles the **"Brain"** of the agent.

**Key Mechanisms:**

- **`dynamic/1`:** You must use this predicate to declare which facts (like `visited/2` or `percept_breeze/2`) can be modified during program execution
- **`assert/1`:** Your Python script must use this mechanism (typically via pyswip) to perform the TELL operation, adding new percepts and visited status to the KB

**Dynamic Facts:**

Track the following facts:
- `visited(X,Y)`
- `percept_breeze(X,Y)`
- `percept_stench(X,Y)`

**Inferential Rules:**

Define rules for:
- When a square is **not a pit** (e.g., an adjacent square was visited and had no breeze)
- When a square is **not a wumpus**
- **`is_safe(X,Y)`:** A square is safe if it is proven to contain neither a pit nor the wumpus

### 2.3 The Post-Mission Report

Once the simulation ends, your Python script must display a **visual report:**

- A **4×4 grid** using symbols:
  - `P` = Possible pit
  - `W` = Possible Wumpus
  - `G` = Gold found
  - `V` = Visited
- A **summary list** of coordinates where each piece of gold was recovered

---

## 3. Collaboration & Submission

### Team Structure

- **Work in Pairs:** Leverage your Multiple Intelligences (MQ) to coordinate the development of the solution
- **Author Identification:** Both files must include the **Student IDs and Names** of both authors as comments at the very beginning

### Files to Upload

| File | Purpose |
|------|---------|
| `wumpus_sim.py` | The Python environment and main loop |
| `wumpus_kb.pl` | The Prolog rules and knowledge base |

---

## 4. Assessment Rubric (100 Marks Total)

### 4.1 Technical Implementation (70 Marks)

| Criterion | Exemplary (100%) | Satisfactory (75%) | Needs Improvement (50%) | Max Score |
|-----------|------------------|-------------------|-------------------------|-----------|
| **Prolog Logic (KB)** | Sound logic; full use of `dynamic/1` | Mostly correct; minor edge cases | Static KB or significant errors | **25** |
| **Python Simulation** | Flawless percepts; encoded map; handles *n* goal | Functional with minor bugs | Incorrect physics or environment logic | **25** |
| **Integration (Bridge)** | Seamless pyswip connection; clear TELL/ASK | Working connection; fragile implementation | Bridge failure or inability to query | **20** |

### 4.2 Engagement & Contribution (30 Marks)

| Criterion | Exemplary (100%) | Satisfactory (75%) | Needs Improvement (50%) | Max Score |
|-----------|------------------|-------------------|-------------------------|-----------|
| **Participant 1: Technical Contribution** | Core logic and integration development | Contributed to several modules | Minimal code/logic contribution | **7.5** |
| **Participant 1: Team Reliability** | Consistently available; timely task completion | Mostly reliable; minor reminders | Frequently unavailable; delayed progress | **7.5** |
| **Participant 2: Technical Contribution** | Core logic and integration development | Contributed to several modules | Minimal code/logic contribution | **7.5** |
| **Participant 2: Team Reliability** | Consistently available; timely task completion | Mostly reliable; minor reminders | Frequently unavailable; delayed progress | **7.5** |