
import streamlit as st
import json
from assessment import assess_requirements


# --------------------------------------------------
# 1. Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Privacy Assessment Agent",
    page_icon="🔐",
    layout="wide"
)


# --------------------------------------------------
# 2. Session State
# --------------------------------------------------

if "assessment_result" not in st.session_state:
    st.session_state.assessment_result = None

if "selected_section" not in st.session_state:
    st.session_state.selected_section = "Business Requirement Analysis"

if "workflow_status" not in st.session_state:
    st.session_state.workflow_status = "idle"


# --------------------------------------------------
# 3. Application Header
# --------------------------------------------------

st.title("Privacy Assessment Agent")
st.write("AI-assisted preliminary privacy assessment")


# --------------------------------------------------
# 4. Business Requirements Input
# --------------------------------------------------

requirements = st.text_area(
    "Enter Business Requirements",
    height=250,
    placeholder="Paste your business requirements here..."
)


# --------------------------------------------------
# 5. Start Assessment
# --------------------------------------------------

if st.button("Analyse Requirements", type="primary"):

    if not requirements.strip():

        st.warning("Please enter business requirements.")

    else:

        st.session_state.assessment_result = None
        st.session_state.workflow_status = "running"
        st.session_state.selected_section = "Business Requirement Analysis"

        with st.spinner("Generating privacy assessment..."):

            try:

                result = assess_requirements(
                    business_requirements=requirements
                )

                st.session_state.assessment_result = result.get("result")
                st.session_state.workflow_status = "completed"

            except Exception as e:

                st.session_state.workflow_status = "error"
                st.error(f"Assessment failed: {e}")


# --------------------------------------------------
# 6. Assessment Report Section
# --------------------------------------------------

st.divider()

col1, col2 = st.columns([5, 1])

with col1:
    st.subheader("Assessment Report")

with col2:

    report = st.session_state.assessment_result

    st.download_button(
        label="Download Report",
        data=json.dumps(report, indent=4, ensure_ascii=False)
        if report else "",
        file_name="privacy_assessment_report.json",
        mime="application/json",
        disabled=report is None,
        width="stretch"
    )


# --------------------------------------------------
# 7. Display Assessment Metadata
# --------------------------------------------------

if report is not None:

    metadata = report.get("assessment_metadata", {})

    with st.expander("Assessment Information"):

        st.write(
            f"**Assessment ID:** "
            f"{metadata.get('assessment_id', 'Not specified')}"
        )

        st.write(
            f"**Assessment Date:** "
            f"{metadata.get('assessment_date', 'Not specified')}"
        )

        st.write(
            f"**Business Name:** "
            f"{metadata.get('business_name', 'Not specified')}"
        )

        st.write(
            f"**Status:** "
            f"{metadata.get('assessment_status', 'Not specified')}"
        )


    # --------------------------------------------------
    # 8. Section Navigation
    # --------------------------------------------------

    sections = [
        "Business Requirement Analysis",
        "Personal Data Identification",
        "Potential Privacy Risks",
        "Clarification Questions"
    ]

    st.radio(
        "Select Assessment Section",
        sections,
        key="selected_section",
        horizontal=True,
        label_visibility="collapsed"
    )

    st.divider()

    section = st.session_state.selected_section


    # --------------------------------------------------
    # 9. Business Requirement Analysis
    # --------------------------------------------------

    if section == "Business Requirement Analysis":

        st.subheader("Business Requirement Analysis")

        analysis = report.get("business_requirement_analysis", {})

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("#### Business Activities")

            activities = analysis.get("business_activities", [])

            if activities:

                for item in activities:

                    st.markdown(
                        f"**{item.get('activity', 'Not specified')}**"
                    )

                    st.caption(
                        f"Evidence: {item.get('evidence', 'Not provided')}"
                    )

                    st.divider()

            else:

                st.info("No business activities identified.")


        with col2:

            st.markdown("#### Data Processing Activities")

            processing_activities = analysis.get(
                "data_processing_activities", []
            )

            if processing_activities:

                for item in processing_activities:

                    st.markdown(
                        f"**{item.get('activity', 'Not specified')}**"
                    )

                    st.write(
                        f"**Organisation:** "
                        f"{item.get('organisation', 'Not specified')}"
                    )

                    st.write(
                        f"**Purpose:** "
                        f"{item.get('purpose', 'Not specified')}"
                    )

                    st.write(
                        f"**Data involved:** "
                        f"{item.get('data_involved', 'Not specified')}"
                    )

                    st.caption(
                        f"Evidence: {item.get('evidence', 'Not provided')}"
                    )

                    st.divider()

            else:

                st.info("No data processing activities identified.")


    # --------------------------------------------------
    # 10. Personal Data Identification
    # --------------------------------------------------

    elif section == "Personal Data Identification":

        st.subheader("Personal Data Identification")

        personal_data = report.get("personal_data_identification", [])

        if personal_data:

            st.dataframe(
                personal_data,
                width="stretch",
                hide_index=True
            )

        else:

            st.info("No personal data identified.")


    # --------------------------------------------------
    # 11. Potential Privacy Risks
    # --------------------------------------------------

    elif section == "Potential Privacy Risks":

        st.subheader("Potential Privacy Risks")

        privacy_risks = report.get("potential_privacy_risks", [])

        if privacy_risks:

            st.dataframe(
                privacy_risks,
                width="stretch",
                hide_index=True
            )

        else:

            st.info("No potential privacy risks identified.")


    # --------------------------------------------------
    # 12. Clarification Questions
    # --------------------------------------------------

    elif section == "Clarification Questions":

        st.subheader("Clarification Questions")

        st.info(
            "The following questions have been generated by the "
            "assessment engine for human reviewer consideration."
        )

        clarification_questions = report.get(
            "clarification_questions", []
        )

        if clarification_questions:

            st.dataframe(
                clarification_questions,
                width="stretch",
                hide_index=True
            )

        else:

            st.info("No clarification questions generated.")


# --------------------------------------------------
# 13. Workflow Status
# --------------------------------------------------

elif st.session_state.workflow_status == "completed":

    st.success("Privacy assessment completed!")

elif st.session_state.workflow_status == "idle":

    st.info("Submit business requirements to begin the assessment.")
