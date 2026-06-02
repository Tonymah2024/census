import streamlit as st

# Page configurations
st.set_page_config(
    page_title="2026 Census NRFU Assistant",
    page_icon="🇨🇦",
    layout="wide"
)

st.title("🇨🇦 2026 Census Non-response Follow-up (NRFU) Assistant")
st.caption("Training and quick-reference aid based on 2026 Census NRFU procedures")
st.markdown("---")

# Main disclaimer / warning
st.warning("""
⚠️ **Important Notice**

This tool is intended as a **training and quick-reference aid only**. It does **not** replace official Statistics Canada training materials, the 55W workbook, the 55R reference sheet, CMP, or instructions from your Crew Leader or supervisor.

Do **not** enter respondent names, addresses, phone numbers, confirmation numbers, SSIDs, CENs, or any other personal, protected, or confidential information into this app.

For uncertain, unusual, or complex cases, always consult the official reference materials or contact your Crew Leader before assigning a final outcome code.
""")

# Sidebar for the Pre-Visit Checklist
st.sidebar.header("📋 Pre-Visit Checklist")
st.sidebar.markdown("Before heading out into your assigned area, ensure you complete these steps:")

cb1 = st.sidebar.checkbox("Print Form 1B (Assignment List)")
cb2 = st.sidebar.checkbox("Print Form 1U (Assignment List, if required)")
cb3 = st.sidebar.checkbox("Check CMP for updates and resolved cases")
cb4 = st.sidebar.checkbox("Cross out addresses with a strikethrough in CMP on your paper list(s)")

if cb1 and cb2 and cb3 and cb4:
    st.sidebar.success("✅ Pre-visit preparation complete!")
else:
    st.sidebar.info("""
💡 **Reminders:**
- Plan your route logically to complete as many cases as possible.
- Attempt visits at different times, including evenings, weekends, and holidays.
- Bring enough 2A, 2A-L, and 3A questionnaires, including extras.
""")

# Main Application Tabs split by field workflow
tab1, tab2, tab3 = st.tabs([
    "Step 1: In-Person Interview Script",
    "Step 2: Enumeration Decision Engine",
    "Step 3: Assign NRFU Outcome Code"
])

# --- TAB 1: INTERVIEW SCRIPT ---
with tab1:
    st.subheader("🗣️ In-Field Interview Protocol")

    st.info("""
Before using this script, remember: do not record or type any respondent personal information into this app.
Use official forms, assignment lists, and CMP according to official procedures.
""")

    st.markdown("""
    **Initial Actions:**
    1. Introduce yourself to the respondent.
    2. Show your Statistics Canada ID card.
    3. Determine their language preference: English or French.
    4. Conduct the interview with **adults only**.
    """)

    st.info("💬 **Read the standard script below to the respondent:**")

    st.markdown(
        r"""
        > **"Hello, bonjour. My name is [your first and last name], and I work for Statistics Canada. Would you prefer to continue in English or French?"**
        >
        > *"Statistics Canada is currently conducting the 2026 Census of Population. We are following up with households that have not yet completed a census questionnaire. I would appreciate your assistance in completing your household's questionnaire now."*
        >
        > **"Were you a resident of this address on May 12, 2026?"**
        >
        > *"Before we begin, I would like to inform you that:*
        > * *by law, every household must complete a 2026 Census questionnaire*
        > * *your answers are collected under the authority of the Statistics Act and are kept strictly confidential*
        > * *the information that you provide may be used by Statistics Canada for other statistical and research purposes or may be combined with other survey or administrative data sources*
        > * *Statistics Canada uses existing sources of information, such as income tax and benefit data, to ensure the least amount of burden is placed on households."*
        """,
        unsafe_allow_html=True
    )

    st.warning("""
Do not debate politics, race, religion, human rights issues, moral beliefs, or media topics during the interview.
If the respondent is reluctant, follow the official refusal and escalation procedures.
""")

# --- TAB 2: ENUMERATION DECISION ENGINE ---
with tab2:
    st.subheader("⚙️ Target Population & Residency Evaluation")

    st.info("""
This decision tool provides **general guidance only**. Final enumeration decisions must follow the official 2026 Census procedures, the 55W workbook, the 55R reference sheet, and instructions from your Crew Leader.

Do not enter names, exact addresses, SSIDs, phone numbers, confirmation codes, or other protected information.
""")

    st.write("Evaluate an individual or household member below to see if they should generally be enumerated at this address.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Lifecycle & Vital Dates")
        born_status = st.radio(
            "When was the individual born?",
            ["Before May 12, 2026", "On or after May 12, 2026"],
            key="born_status"
        )

        death_status = st.radio(
            "When did the individual die, if applicable?",
            ["Still Alive / Not Applicable", "Before May 12, 2026", "On or after May 12, 2026"],
            key="death_status"
        )

    with col2:
        st.markdown("### Institutional Exposure")
        inst_status = st.radio(
            "Has the individual been admitted to an institution, such as an older adult home, hospital, prison, or rehab centre?",
            [
                "No / Not Applicable",
                "Yes, admitted LESS than 6 months before Census Day (May 12, 2026)",
                "Yes, admitted 6 months or MORE before Census Day (May 12, 2026)"
            ],
            key="inst_status"
        )

    st.markdown("---")

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("### Legal & Citizenship Status")
        legal_status = st.selectbox(
            "What is the individual's status in Canada?",
            [
                "-- Select Status --",
                "Canadian Citizen (by birth or naturalization)",
                "Landed immigrant / Permanent Resident",
                "Work permit holder (including family members living here)",
                "Study permit holder (including family members living here)",
                "Refugee status claimant / Asylum seeker (including family members living here)",
                "Resident of another country visiting Canada (e.g., vacation or business trip)",
                "Government representative of another country assigned to an embassy/diplomatic mission (and family)",
                "Member of the Armed Forces of another country stationed in Canada (and family)"
            ]
        )

    with col4:
        st.markdown("### Residential / Living Situation")
        living_situation = st.selectbox(
            "Select the situation that best describes their residency:",
            [
                "-- Select Situation --",
                "Standard Main Residence (Lives here most of the time / majority of the year)",
                "Temporarily away on Census Day (e.g., traveling on business or on vacation)",
                "Student / Summer Worker (Lives elsewhere for school/work but returns here during the year)",
                "Spouse / Partner (Stays elsewhere for work but returns here periodically, e.g., weekends)",
                "Child in Joint Custody (Lives here more than 50% of the time)",
                "Child in Joint Custody (Time spent equally, slept here the night between May 11 and May 12, 2026)",
                "Child in Joint Custody (Time spent equally, slept ELSEWHERE the night between May 11 and May 12, 2026)",
                "No Main Residence anywhere on Census Day (Slept here the night between May 11 and May 12, 2026)",
                "Temporary Resident / Visitor (Has a main residence elsewhere in Canada)"
            ]
        )

    # Decision Logic Processing
    enum_decision = None
    decision_reason = ""

    # 1. Check strict exclusion parameters first
    if born_status == "On or after May 12, 2026":
        enum_decision = False
        decision_reason = "DO NOT ENUMERATE: Babies born on or after May 12, 2026 are excluded."

    elif death_status == "Before May 12, 2026":
        enum_decision = False
        decision_reason = "DO NOT ENUMERATE: Individuals who died before May 12, 2026 are excluded."

    elif inst_status == "Yes, admitted 6 months or MORE before Census Day (May 12, 2026)":
        enum_decision = False
        decision_reason = "DO NOT ENUMERATE AT THIS PRIVATE DWELLING: Individuals institutionalized for 6 months or more are generally not counted at their previous private dwelling."

    elif legal_status in [
        "Resident of another country visiting Canada (e.g., vacation or business trip)",
        "Government representative of another country assigned to an embassy/diplomatic mission (and family)",
        "Member of the Armed Forces of another country stationed in Canada (and family)"
    ]:
        enum_decision = False
        decision_reason = f"DO NOT ENUMERATE: This status is generally excluded from the Census target population unless a family member independently belongs to the Canadian target population. Selected status: {legal_status}"

    elif living_situation == "Child in Joint Custody (Time spent equally, slept ELSEWHERE the night between May 11 and May 12, 2026)":
        enum_decision = False
        decision_reason = "DO NOT ENUMERATE AT THIS ADDRESS: For equal joint custody, the child should be enumerated where they spent the night between May 11 and May 12, 2026."

    elif living_situation == "Temporary Resident / Visitor (Has a main residence elsewhere in Canada)":
        enum_decision = False
        decision_reason = "DO NOT ENUMERATE AT THIS ADDRESS: Temporary residents with a main residence elsewhere in Canada should be enumerated at their own main residence."

    # 2. Check clear inclusion parameters if no exclusions were triggered
    elif legal_status != "-- Select Status --" and living_situation != "-- Select Situation --":

        if death_status == "On or after May 12, 2026":
            enum_decision = True
            decision_reason = "ENUMERATE: Individuals who died on or after May 12, 2026 are included."

        elif inst_status == "Yes, admitted LESS than 6 months before Census Day (May 12, 2026)":
            enum_decision = True
            decision_reason = "ENUMERATE: Individuals institutionalized for less than 6 months generally belong at their main private residence."

        elif living_situation in [
            "Standard Main Residence (Lives here most of the time / majority of the year)",
            "Temporarily away on Census Day (e.g., traveling on business or on vacation)",
            "Student / Summer Worker (Lives elsewhere for school/work but returns here during the year)",
            "Spouse / Partner (Stays elsewhere for work but returns here periodically, e.g., weekends)",
            "Child in Joint Custody (Lives here more than 50% of the time)",
            "Child in Joint Custody (Time spent equally, slept here the night between May 11 and May 12, 2026)",
            "No Main Residence anywhere on Census Day (Slept here the night between May 11 and May 12, 2026)"
        ]:
            enum_decision = True
            decision_reason = f"ENUMERATE: The individual appears to belong to the target population and this address appears to be the appropriate place of enumeration under this condition: '{living_situation}'."

    # Render decision output block
    st.markdown("### Resolution Box")

    if enum_decision is True:
        st.success(f"✔️ **GENERAL GUIDANCE: ENUMERATE THIS INDIVIDUAL**\n\n**Reasoning:** {decision_reason}")
        st.caption("📝 Action: Enumerate eligible person(s) on the appropriate questionnaire, 2A or 2A-L, following official procedures.")

    elif enum_decision is False:
        st.error(f"❌ **GENERAL GUIDANCE: DO NOT ENUMERATE AT THIS ADDRESS**\n\n**Reasoning:** {decision_reason}")
        st.caption("📝 Action: Confirm the situation using official procedures and consult your Crew Leader if uncertain.")

    else:
        st.warning("⚠️ Pending Input: Please select both a valid Status and a Living Situation above.")

    st.warning("""
This tool simplifies the decision process. For complex cases, including unusual residency situations, collective dwellings, institutional residents, foreign residents, or unclear household composition, consult your Crew Leader.
""")

# --- TAB 3: NRFU OUTCOME CODES ---
with tab3:
    st.subheader("💾 Post-Interview Record Keeping")

    st.info("""
Reminder: This app does **not** submit, save, or update information in CMP.

Record official attempts and outcome codes on the required assignment list and update CMP according to official procedures. Do not enter confidential respondent or case information into this app.
""")

    st.write("Select an outcome code below to view general application guidance.")

    outcome_selection = st.selectbox(
        "Select the appropriate NRFU Outcome Code:",
        [
            "-- Select Code --",
            "102 - Incorrect phone number",
            "312 - Unoccupied dwelling",
            "324 - Cancelled listing",
            "400 - Complete",
            "402 - Incomplete",
            "429 - Requires further follow-up",
            "500 - Total refusal",
            "601 - Absent for the duration of collection",
            "701 - Claims to have completed",
            "703 - Census Day occupant moved"
        ]
    )

    # Detail explanations based on code choice
    code_details = {
        "102 - Incorrect phone number": "Phone number for the dwelling is incorrect, such as a number belonging to an incorrect address, a fax machine, or a disconnected line.",
        "312 - Unoccupied dwelling": "Use when the private dwelling had no usual, temporary, or foreign residents on Census Day, and it was not the main residence of anyone temporarily away on Census Day.",
        "324 - Cancelled listing": "Use when the listing does not exist or does not meet the definition of a private dwelling on Census Day, such as a demolished dwelling, business-only location, or non-residential unit.",
        "400 - Complete": "Use when the questionnaire was completed and meets completeness requirements.",
        "402 - Incomplete": "Use when an interview was conducted but the questionnaire does not meet completeness requirements.",
        "429 - Requires further follow-up": "Use when you are unable to obtain enough information to assign another outcome code and further follow-up is required.",
        "500 - Total refusal": "Use when the respondent refuses to provide any information beyond question 1, following official refusal procedures.",
        "601 - Absent for the duration of collection": "Use when the dwelling was occupied on Census Day, or occupancy is unknown, and occupants will be absent past the end of census collection.",
        "701 - Claims to have completed": "Use when the respondent claims to have submitted a questionnaire and provides the relevant completion information according to official procedures.",
        "703 - Census Day occupant moved": "Use when the dwelling was occupied on Census Day but the Census Day occupants have moved."
    }

    if outcome_selection != "-- Select Code --":
        st.info(f"**Code Application Criteria:**\n\n{code_details[outcome_selection]}")
        st.success(f"General guidance selected: {outcome_selection}")

    st.warning("""
Before assigning a final code, verify the situation against the official reference sheet and your assignment instructions. If uncertain, contact your Crew Leader.
""")

    st.markdown("---")
    st.markdown("### ☎️ Important Support Helplines")
    st.text("• Crew Leader (CL) Contact Information: Refer to field dispatch assignment")
    st.text("• Line for hearing impaired (TTY): 1-833-830-3109")
    st.text("• If respondent requests identity verification, have them call: 1-833-852-2026")
