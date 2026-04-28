```mermaid
graph TD
    %% Input Layer
    A[👤 Owner] --> B[🐕/🐱 Pets]
    B --> C[📋 Tasks<br/>Morning Walk, Feeding,<br/>Grooming, Medication,<br/>Indoor Enrichment]

    %% Core Components
    C --> D[🧠 Scheduler Agent]
    D --> E[🔍 RAG Retriever]
    E --> F[📚 Knowledge Base<br/>petcare_knowledge.txt]

    %% Processing Flow
    F --> G[🧠 Context Analysis]
    G --> H[⚡ Task Prioritization<br/>Medication → High Priority<br/>Feeding → Early Schedule<br/>Grooming → Lower Priority]
    H --> I[📅 Schedule Generation<br/>Time-based sorting<br/>Conflict detection]

    %% Output Layer
    I --> J[📋 Final Schedule<br/>Optimized task order]
    J --> K[📝 Reasoning Report<br/>Why this plan was chosen]

    %% Human/Testing Involvement
    J --> L[🧪 Unit Tests<br/>test_pawpal.py<br/>Validate scheduling logic]
    K --> M[👥 Human Review<br/>Check AI recommendations<br/>Override if needed]

    %% Styling
    classDef input fill:#e1f5fe
    classDef process fill:#fff3e0
    classDef output fill:#e8f5e8
    classDef human fill:#fce4ec

    class A,B,C input
    class D,E,G,H,I process
    class J,K output
    class L,M human
```</content>
<parameter name="filePath">c:\Users\Luxor\.vscode\applied-ai-system-project\system_diagram.md