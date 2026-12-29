
import ollama
import json
import uuid
from datetime import date
from langgraph.graph import StateGraph, START, END


MODEL = "llama3.2:3b"


def run_assessment(state):

    business_requirements = state["business_requirements"]

    prompt = f"""
        You are a Privacy Assessment Assistant.

        Analyse the business requirements and prepare a preliminary privacy assessment.

        BUSINESS REQUIREMENTS: {business_requirements}

        Return valid JSON using exactly this structure:

        {{
            "business_requirement_analysis": {{
                "business_activities": [
                    {{
                        "activity": "",
                        "evidence": ""
                    }}
                ],
                "data_processing_activities": [
                    {{
                        "activity": "",
                        "organisation": "",
                        "purpose": "",
                        "data_involved": "",
                        "evidence": ""
                    }}
                ]
            }},

            "personal_data_identification": [
                {{
                    "data_element": "",
                    "data_category": "",
                    "business_activity": "",
                    "organisation": "",
                    "evidence": ""
                }}
            ],

            "potential_privacy_risks": [
                {{
                    "risk": "",
                    "related_activity": "",
                    "risk_category": "",
                    "assessment_status": "",
                    "observation": "",
                    "missing_information": "",
                    "evidence": ""
                }}
            ],

            "clarification_questions": [
                {{
                    "related_risk": "",
                    "question": "",
                    "information_required": ""
                }}
            ]
        }}

        ASSESSMENT RULES:

        1. Use only information supported by the business requirements.
        2. Do not invent facts or assumptions.
        3. Identify all relevant business activities and data processing activities.
        4. Extract business activities only from the explicitly provided business requirements.
        5. Do not invent supporting documents, deployment activities, maintenance activities or processes that are not mentioned in the business requirements.
        6. Every identified business activity must have evidence traceable to the supplied business requirements.
        7. If an activity cannot be supported by the supplied requirements, do not include it.
        8. Identify all personal data elements explicitly mentioned or reasonably identifiable.
        9. Avoid duplicate personal data elements.
        10. Use exact source statements as evidence wherever possible.
        11. Identify relevant third-party organisations and their roles.

        RISK ASSESSMENT RULES:

        1. Every risk must relate to an identified business or data processing activity.
        2. Distinguish confirmed concerns, information gaps and potential concerns.
        3. Use only these assessment_status values:
            - Confirmed Concern
            - Information Gap
            - Potential Concern
        4. Do not assume a security control is absent merely because it is not mentioned.
        5. Do not claim that a data breach or unauthorised access exists without supporting evidence.
        6. Describe unspecified policies, safeguards and controls as information gaps.
        7. A Confirmed Concern must be supported by explicit  evidence of an existing privacy or data protection issue in the business requirements.
           Missing details about policies, agreements, safeguards, consent or controls must be classified as Information Gap.
           Do not classify the absence of documented information  as evidence that a control is inadequate or absent.
        8. Explain observations and missing information clearly.
        9. When data is described as aggregated, assess whether individuals could still be identified from the aggregated information. If this cannot be determined
           from the requirements, identify it as an information gap.
        10. Every identified privacy risk must contain evidence directly traceable to the supplied business requirements. Never leave the evidence field empty.

        CLARIFICATION QUESTION RULES:

        1. Review every identified privacy risk and its missing_information field.

        2. Generate a specific clarification question for EACH distinct missing information item.

        3. Do not combine multiple unrelated information gaps into one question.

        4. Ensure every identified information gap is addressed by at least one clarification question.

        5. Include questions about:
        - Personal data collected and processed
        - Purpose of processing
        - Third-party data sharing
        - Customer consent
        - Data-sharing agreements
        - Data retention
        - Data deletion
        - Security safeguards
        where relevant.

        6. Link every question to its corresponding privacy risk.

        7. Do not invent answers or assume that controls exist.

        8. Avoid duplicate questions.

        9. Questions must be specific enough for a business stakeholder to provide a meaningful response.

        10. The clarification question report must cover all identified information gaps, not just the most prominent ones.

        HUMAN REVIEW:

        The assessment must remain Pending Human Review.
        Do not approve or reject the business requirements.

        Return JSON only. Do not include explanations outside JSON.
    """

    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        format="json",
        options={"temperature": 0}
    )

    result = json.loads(response["message"]["content"])

    result["assessment_metadata"] = {
        "assessment_id": str(uuid.uuid4()),
        "assessment_date": date.today().isoformat(),
        "business_name": "Not specified",
        "assessment_status": "Pending Human Review"
    }

    state["result"] = result

    return state


# Build the assessment workflow

def build_workflow():
   
    workflow = StateGraph(dict)

    workflow.add_node("run_assessment", run_assessment)

    workflow.add_edge(START, "run_assessment")
    workflow.add_edge("run_assessment", END)

    return workflow.compile()


agent = build_workflow()


# Function called by the Streamlit application

def assess_requirements(
    business_requirements=None,
    thread_id="privacy_assessment_1",
    clarification_answers=None
):

    if not business_requirements:
        raise ValueError("Business requirements cannot be empty.")

    result = agent.invoke({
        "business_requirements": business_requirements
    })

    print("COMPLETE ASSESSMENT RESULT:", result)

    return result
