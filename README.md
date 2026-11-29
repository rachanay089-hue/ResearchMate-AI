# ResearchMate AI
### A Multi-Agent AI Framework for Evidence-Based Academic Research

ResearchMate AI is an intelligent research assistant designed to simplify academic paper discovery, PDF analysis, semantic information retrieval, evidence verification, and research report generation.

The project combines Retrieval-Augmented Generation (RAG), vector search, multi-agent architecture, and workflow orchestration to support evidence-based academic research.

---

## Project Overview

Academic research often involves searching through multiple papers, extracting relevant information, comparing findings, and verifying claims. These activities can be time-consuming and difficult to organize.

ResearchMate AI aims to simplify this process through specialized AI agents that perform different research-related tasks.

## Key Features

- **Academic Paper Discovery:** Search for research papers using the arXiv API.
- **PDF Knowledge Extraction:** Extract text and page information from research papers.
- **Semantic Search:** Retrieve relevant research passages using Sentence Transformers and FAISS.
- **Evidence-Based Fact Checking:** Organize claim verification into supported, contradicted, unverified, and requires-review categories.
- **Critical Analysis Framework:** Prepare academic papers for comparison and analysis.
- **Automated Report Generation:** Generate structured research reports.
- **Interactive Web Interface:** Explore research papers and upload PDFs through Streamlit.
- **Workflow Orchestration:** Coordinate research and report generation using LangGraph.

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[LangGraph Workflow]
    C --> D[Research Agent]
    D --> E[arXiv API]
    E --> F[Research Papers]
    C --> G[Report Generation Agent]
    F --> G
    B --> H[Knowledge Agent]
    H --> I[PDF Extraction]
    I --> J[Text Chunking]
    J --> K[Sentence Transformers]
    K --> L[FAISS Vector Search]
    L --> M[Relevant Evidence]
    M --> N[Fact Checking Framework]
    F --> O[Critical Analysis Framework]
```

## AI Agents and Components

| Component | Responsibility |
|---|---|
| Research Agent | Discovers academic papers using arXiv |
| Knowledge Agent | Extracts PDF content, creates chunks, and retrieves relevant passages |
| Fact-Checking Agent | Organizes evidence-based claim verification |
| Critical Analysis Agent | Validates paper metadata and prepares paper comparisons |
| Report Generation Agent | Produces structured research reports |
| LangGraph Workflow | Coordinates research and report generation |
| Streamlit Application | Provides an interactive user interface |

## Technology Stack

**Programming Language**
- Python

**AI and Machine Learning**
- Sentence Transformers
- FAISS
- LangChain
- LangGraph
- Google Gemini integration (experimental)

**Libraries and Frameworks**
- Streamlit
- PyMuPDF
- NumPy
- Pydantic
- Requests
- Python-dotenv

**Research Data Source**
- arXiv API

## Project Structure

```text
ResearchMate-AI/
│
├── agents/
│   ├── research_agent.py
│   ├── fact_checker.py
│   ├── critical_analysis_agent.py
│   └── report_generation_agent.py
│
├── app/
│   └── streamlit_app.py
│
├── rag/
│   └── knowledge_agent.py
│
├── workflow/
│   └── research_workflow.py
│
├── tests/
│   ├── test_fact_checker.py
│   └── test_gemini.py
│
├── data/                 # Local research PDFs (not tracked)
│
├── .env.example
├── .gitignore
├── requirements.txt
├── LICENSE
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rachanay089-hue/ResearchMate-AI.git
```

### 2. Navigate to the Project

```bash
cd ResearchMate-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

**Windows CMD:**

```cmd
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure Environment Variables

Copy the example environment file:

```cmd
copy .env.example .env
```

Add your Google Gemini API key to `.env` if you want to experiment with the Gemini integration.

Never upload your actual `.env` file or API key to GitHub.

### 7. Run the Application

```bash
streamlit run app/streamlit_app.py
```

The application will be available at:

`http://localhost:8501`

## Running Individual Components

Run the research agent:

```bash
python -m agents.research_agent
```

Run the fact-checking agent:

```bash
python -m agents.fact_checker
```

Run the critical analysis framework:

```bash
python -m agents.critical_analysis_agent
```

Run the report generation agent:

```bash
python -m agents.report_generation_agent
```

Run the LangGraph workflow:

```bash
python -m workflow.research_workflow
```

Run the fact-checking tests:

```bash
python -m tests.test_fact_checker
```

## Current Implementation Status

| Feature | Status |
|---|---|
| arXiv paper discovery | Implemented |
| PDF text extraction | Implemented |
| Text chunking | Implemented |
| Semantic embeddings | Implemented |
| FAISS similarity search | Implemented |
| Streamlit interface | Implemented |
| Basic fact-checking framework | Implemented |
| Structured report generation | Implemented |
| LangGraph research-report workflow | Implemented |
| Evidence-based automatic verdict generation | Requires further integration |
| Semantic contradiction detection | Planned |
| Automated research-gap identification | Planned |
| Full multi-agent orchestration | In development |

**Important:** Similarity scores indicate semantic relevance, not proof that a claim is true. The current fact-checking framework avoids assigning supported or contradicted verdicts without an assessment. Critical analysis currently prepares paper metadata rather than independently establishing research gaps or contradictions.

## Sample Output

The following PDF contains sample outputs generated by ResearchMate AI.

📄 **[View ResearchMate AI Output Examples](Output.pdf)**

The examples demonstrate research paper discovery, PDF semantic search, and research analysis.

## Future Enhancements

- Integrate reliable LLM-based evidence assessment.
- Implement semantic contradiction detection across academic papers.
- Develop automated research-gap identification.
- Expand LangGraph orchestration to all specialized agents.
- Generate natural-language answers with source-linked citations.
- Improve research comparison and visualization.
- Add evaluation metrics for retrieval accuracy and factual reliability.

## Project Goals

ResearchMate AI aims to make academic research more efficient, organized, and evidence-oriented while reducing unsupported AI-generated conclusions.

## Author

**Rachana Y**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: [@rachanay089-hue](https://github.com/rachanay089-hue)

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
