# Privacy Assessment Engine

### AI-Assisted Business Analysis | Privacy Assessment | LangGraph

An LLM-powered application designed to assist privacy teams in analysing business requirements, identifying personal data, highlighting potential privacy risks and generating stakeholder clarification questions.

Built as a practical MVP using Python, Streamlit, LangGraph and Ollama.

---

## 1. Business Problem

RetailOne, a fictional online retail company, plans to launch a customer loyalty application.

The application will collect customer information, track purchase history, provide personalised recommendations and share selected customer information with an external marketing agency.

The Privacy Team needs to review these business requirements to understand:

- What personal data is being collected and processed?
- What are the purposes of data processing?
- Is customer information shared with external organisations?
- What potential privacy risks could arise?
- What information is missing and requires stakeholder clarification?

Traditionally, this review involves manual analysis of business requirements and multiple stakeholder discussions.

The Privacy Assessment Engine explores how AI can assist in streamlining this preliminary assessment process.

## 2. Proposed Solution

The application uses an LLM-powered workflow to:

1. Analyse submitted business requirements.
2. Identify relevant business activities and data processing activities.
3. Identify personal data elements and their categories.
4. Highlight potential privacy risks and information gaps.
5. Generate stakeholder clarification questions.
6. Produce a structured preliminary privacy assessment report.

The generated report includes supporting evidence wherever available and remains subject to human review.

## 3. Assessment Workflow

The application uses LangGraph to orchestrate a focused assessment workflow.

```text
       Business Requirements
                |
                v
       Requirement Analysis
                |
                v
    Personal Data Identification
                |
                v
       Privacy Risk Assessment
                |
                v
    Clarification Question Generation
                |
                v
      Preliminary Assessment Report
                |
                v
          Human Review
```

The workflow analyses the submitted requirements and generates all identified clarification questions within the assessment report.

A human reviewer evaluates the findings, validates the identified risks and decides whether additional information or changes are required.

The application does not automatically approve or reject business requirements.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | User interface |
| Ollama | Local LLM execution |
| Llama 3.2 (3B) | Language model |
| LangGraph | Workflow orchestration |

## 5. Assessment Output

The application generates a structured JSON assessment report containing:

- **Business Requirement Analysis:** Identified business activities and data processing activities.
- **Personal Data Identification:** Data elements, categories, associated activities and evidence.
- **Potential Privacy Risks:** Risk descriptions, assessment status, observations, missing information and evidence.
- **Clarification Questions:** Stakeholder questions linked to identified privacy risks.
- **Assessment Metadata:** Assessment ID, date and review status.

The assessment status is set to **Pending Human Review**.

## 6. Human-in-the-Loop

The application follows a human-in-the-loop approach.

AI assists with analysing requirements and preparing preliminary findings. However, the human reviewer remains responsible for:

- Validating identified personal data.
- Reviewing potential privacy risks.
- Assessing the completeness of the generated questions.
- Requesting additional information where necessary.
- Making the final assessment decision.

The engine supports privacy assessment preparation; it does not replace professional privacy expertise.

## 7. Project Limitations

This is an experimental MVP and not a production-ready privacy assessment platform.

Known limitations include:

- LLM-generated findings may contain omissions or inaccuracies.
- Risk classification may require human correction.
- Clarification questions may be incomplete or repetitive.
- Assessment quality depends on the information provided.
- Evidence traceability requires reviewer validation.

The application does not provide legal advice, regulatory certification or automated privacy approval.

## 8. Running the Application

### Prerequisites

- Python installed locally.
- Ollama installed locally.
- Llama 3.2 (3B) model downloaded.

### Setup

Clone the repository:

```bash
git clone <repository-url>
cd privacy-assessment-engine
```

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the model:

```bash
ollama pull llama3.2:3b
```

Start the Ollama service if it is not already running.

Launch the Streamlit application:

```bash
streamlit run app.py
```

The application will be available locally through the Streamlit interface.

---

## 9. Project Objective

This project demonstrates how Large Language Models and workflow orchestration can support business analysis and preliminary privacy assessment activities.

The objective is to explore how AI can reduce manual analysis effort, improve the identification of information gaps and help privacy teams prepare for stakeholder discussions.

**AI-assisted analysis. Evidence-led assessment. Human review.**