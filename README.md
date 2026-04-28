# PawPal+ (AI-Enhanced Pet Care Planner)

## Original Project (Module 2: PawPal)

This project builds on my earlier work, **PawPal+**, developed in Module 2.  
The original system modeled pets, owners, and tasks, and generated a daily schedule based on priority and time constraints. It focused on organizing pet care activities but relied entirely on predefined rules without external knowledge.

---

## Project Summary

PawPal+ is an AI-enhanced pet care planning system that helps pet owners manage daily tasks such as feeding, walking, medication, grooming, and enrichment.

This version improves the original system by integrating **Retrieval-Augmented Generation (RAG)**. The system retrieves relevant pet-care guidance and uses it to influence scheduling decisions and explain why tasks are prioritized.

This makes the system more intelligent, explainable, and adaptable to real-world scenarios.

---

## Architecture Overview

The system consists of three main components:

### 1. Core Scheduling System (`pawpal_system.py`)
- Models pets, tasks, and owners
- Generates a daily plan based on time constraints and priorities
- Applies AI-driven adjustments using retrieved knowledge

### 2. RAG System (`rag_system.py`)
- Loads pet-care knowledge from a local file
- Retrieves relevant guidance based on the current situation
- Uses keyword matching for lightweight retrieval

### 3. Application Runner (`main.py`)
- Simulates a user scenario
- Runs the scheduler
- Displays:
  - Retrieved knowledge
  - Final schedule
  - Explanation of decisions

### System Flow:
User Scenario → RAG retrieves knowledge → Scheduler adjusts plan → Output + Explanation

---

## Setup Instructions

1. Clone the repository:

```bash
git clone <your-repo-url>
cd applied-ai-system-project

## Reliability and Evaluation

PawPal+ includes several reliability checks to show that the AI feature works correctly.

### Reliability Methods Used

1. **Automated Tests**
   - The project uses 'pytest' to test important scheduling behavior.
   - Tests check task completion, adding tasks to pets, chronological ordering, recurring tasks, and conflict detection.

2. **Logging and Error Handling**
   - 'rag_system.py' logs when the knowledge base is loaded.
   - It logs the RAG query and retrieved context.
   - It handles missing files, empty queries, and missing matches safely.

3. **Human Evaluation**
   - I reviewed the generated plans to confirm that retrieved guidance actually influenced scheduling.
   - Example: when the system retrieved indoor enrichment guidance, it changed “Morning Walk” into “Indoor Enrichment (instead of walk).”

### Testing Summary

The system successfully ran end-to-end using 'py main.py'.

The RAG system retrieved pet-care guidance, the scheduler used that guidance to change the plan, and the output showed both the final schedule and explanation.

Current result:
- Core system runs successfully
- RAG retrieves knowledge from `data/petcare_knowledge.txt`
- Retrieved knowledge influences the final schedule
- Logging confirms the retrieval process
- Main limitation: keyword-based retrieval may miss useful guidance if the wording does not match

### Full Workflow Demo

Run:

```bash
py main.py