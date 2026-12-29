# Privacy Assessment Agent – Version 1.1

## 1. Overview

RetailOne wants to create a customer loyalty application that will collect customer information, track purchase history and support personalised marketing campaigns.

As part of this initiative, customer purchasing information will be shared with an external marketing agency to identify potential target audiences for promotional campaigns.

The Privacy Team needs to review these business requirements to identify personal data, understand how customer information is collected, stored and shared, and highlight potential privacy risks and missing information.

Currently, this assessment is largely manual.

RetailOne wants to build an AI-assisted Privacy Assessment Agent that can analyse business requirements, identify personal data, flag potential privacy risks and generate clarification questions for business stakeholders.

## 2. User Personas

**1. Privacy Team**

Primary user of the application. Submits business requirements, reviews identified personal data and potential privacy risks, and validates the generated assessment.

**2. Business Team**

Provides business requirements and responds to clarification questions raised by the Privacy Team. The Business Team does not directly interact with the application in the MVP.

## 3. In Scope

The Privacy Assessment Agent will perform the following tasks:

1. Analyse submitted business requirements.
2. Identify personal data elements associated with the business requirements.
3. Flag potential privacy risks associated with the business requirements.
4. Generate clarification questions to address missing, incomplete or ambiguous information.

## 4. Out of Scope

1. The agent will not provide approval or rejection of the submitted business requirements.
2. The agent will not make final legal or regulatory compliance decisions.
3. The agent will not replace the Privacy Team's review and decision-making.
4. The application will not provide in-app editing functionality for generated reports.

## 5. Assumptions

1. The Privacy Analyst will provide business requirements by entering or pasting the requirements into the application.
2. In the initial RetailOne scenario, the marketing agency receives customer purchasing information but does not receive customer names, email addresses or mobile numbers.
3. The AI-generated assessment will be reviewed and validated by the Privacy Team.
4. The agent will provide preliminary findings and recommendations, not definitive legal or regulatory conclusions.
5. The generated report can be downloaded and edited externally by the Privacy Analyst if required.

## 6. User Journey

1. The Privacy Analyst navigates to the Privacy Assessment Agent application.
2. The analyst enters or pastes the business requirements into the provided text input area.
3. The analyst clicks the Analyse button to initiate the assessment.
4. The system analyses the submitted requirements and generates a structured privacy assessment report.
5. Once the report is ready, the analyst can choose to view or download it.
6. The Privacy Analyst reviews and validates the generated findings.

## 7. Functional Requirements

**FR-01: Business Requirements Submission**

The system shall provide a text input area to submit business requirements for privacy assessment.

**FR-02: Assessment Initiation**

The system shall provide an Analyse button to initiate the privacy assessment.

**FR-03: Personal Data Identification**

The system shall identify personal data elements mentioned in the submitted business requirements.

**FR-04: Privacy Risk Identification**

The system shall identify and flag potential privacy risks associated with the business activities and related data processing described in the submitted requirements.

**FR-05: Clarification Question Generation**

The system shall generate clarification questions when information is missing, incomplete or ambiguous in the submitted requirements.

**FR-06: Assessment Report Display**

The system shall display the assessment results in a structured report containing business requirement analysis, personal data identification, potential privacy risks and clarification questions.

**FR-07: Assessment Report Download**

The system shall allow the Privacy Analyst to download the generated assessment report in PDF format.

## 8. Expected Assessment Report Structure

The generated report shall contain the following sections:

1. Business Requirement Analysis
2. Personal Data Identification
3. Potential Privacy Risks
4. Clarification Questions

The report will be read-only within the application. The Privacy Analyst can download and edit the report externally if required.

**Human Review:** All AI-generated findings must be reviewed and validated by the Privacy Team. The agent will not independently approve or reject business requirements.