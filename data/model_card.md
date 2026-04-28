Name: Jakine Luxama

# Model Card: PawPal+ (RAG-Enhanced Pet Care Planner)

## Model Overview

PawPal+ is a rule-based scheduling system enhanced with a Retrieval-Augmented Generation (RAG) component.  
The system retrieves pet-care knowledge and uses it to improve scheduling decisions and explain its reasoning.

---

## Intended Use

This system is designed to help pet owners:
- Plan daily pet care tasks (feeding, walking, medication, grooming, enrichment)
- Prioritize tasks based on time and importance
- Understand why certain tasks are scheduled

This is a **decision-support tool**, not a replacement for professional veterinary advice.

---

## Model Type

- Rule-based scheduling system
- Retrieval-Augmented Generation (RAG)
- Keyword-based retrieval (no external ML model or API)

---

## Inputs

- Pet information (name, species)
- Tasks (title, duration, priority)
- Available time (minutes)
- Scenario context (used for retrieval)

---

## Outputs

- A daily schedule of tasks
- A reasoning explanation based on retrieved knowledge
- Logged retrieval results for transparency

---

## How It Works

1. The system collects all tasks for a user’s pets.
2. A query is generated based on task names and context.
3. The RAG system retrieves relevant pet-care guidance from a knowledge base.
4. The scheduler adjusts:
   - Task priority
   - Task timing
   - Task selection
5. The system outputs both:
   - A schedule
   - An explanation of decisions

---

## Evaluation

### Methods Used:
- Automated tests using `pytest`
- Logging to track retrieval behavior
- Manual inspection of outputs

### Observations:
- The system successfully retrieves relevant knowledge when keywords match
- Retrieved knowledge influences scheduling decisions
- Output explanations reflect the retrieved guidance

---

## Limitations

- Uses simple keyword matching (not semantic search)
- May fail if query wording does not match knowledge base
- Knowledge base is small and not comprehensive
- Does not handle complex real-world constraints (e.g., medical conditions)

---

## Risks and Biases

- Recommendations depend on the knowledge base content
- Missing or incomplete knowledge may lead to suboptimal plans
- May not generalize to all pet types or situations

---

## Future Improvements

- Replace keyword matching with embedding-based retrieval
- Expand the pet-care knowledge base
- Add personalization based on pet type and owner preferences
- Integrate with Streamlit UI for real-time interaction

---

## Ethical Considerations

This system is intended for general pet-care assistance only.  
It does not replace professional veterinary advice and should not be used for medical decision-making.
