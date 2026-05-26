import streamlit as st

# Page configurations
st.set_page_config(page_title="2026 Census NRFU Assistant", page_icon="🇨🇦", layout="wide")

st.title("🇨🇦 2026 Census Non-response Follow-up (NRFU) Assistant")
st.caption("Fully compliant with reference document: 2026-55R-ENG.pdf")
st.markdown("---")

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
    st.sidebar.info("💡 Reminders:\n* Plan your route logically to complete as many cases as possible.\n* Attempt visits at different times (evenings, weekends, holidays).\n* Bring enough 2A, 2A-L, and 3A questionnaires (including extras).")

# Main Application Tabs split by field workflow
tab1, tab2, tab3 = st.tabs(["Step 1: In-Person Interview Script", "Step 2: Enumeration Decision Engine", "Step 3: Assign NRFU Outcome Code"])

# --- TAB 1: INTERVIEW SCRIPT ---
with tab1:
    st.subheader("🗣️ In-Field Interview Protocol")
    st.markdown("""
    **Initial Actions:**
    1. Introduce yourself to the respondent.
    2. Show your Statistics Canada ID card.
    3. Determine their language preference (English or French).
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

# --- TAB 2: ENUMERATION DECISION ENGINE ---
with tab2:
    st.subheader("⚙️ Target Population & Residency Evaluation")
    st.write("Evaluate an individual or household member below to see if they should be enumerated at this address.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Lifecycle & Vital Dates")
        born_status = st.radio(
            "When was the individual born?",
            ["Before May 12, 2026", "On or after May 12, 2026"],
            key="born_status"
        )
        
        death_status = st.radio(
            "When did the individual die (if applicable)?",
            ["Still Alive / Not Applicable", "Before May 12, 2026", "On or after May 12, 2026"],
            key="death_status"
        )
        
    with col2:
        st.markdown("### Institutional Exposure")
        inst_status = st.radio(
            "Has the individual been admitted to an institution (e.g., older adult home, hospital, prison, rehab)?",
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
        decision_reason = "DO NOT ENUMERATE: Individuals institutionalized for 6 months or more are not counted at this private dwelling."
    elif legal_status in [
        "Resident of another country visiting Canada (e.g., vacation or business trip)",
        "Government representative of another country assigned to an embassy/diplomatic mission (and family)",
        "Member of the Armed Forces of another country stationed in Canada (and family)"
    ]:
        enum_decision = False
        decision_reason = f"DO NOT ENUMERATE: Foreign residents ({legal_status}) are excluded from the target population unless a family member independently belongs to the Canadian target population."
    elif living_situation == "Child in Joint Custody (Time spent equally, slept ELSEWHERE the night between May 11 and May 12, 2026)":
        enum_decision = False
        decision_reason = "DO NOT ENUMERATE: For equal joint custody, the child must be enumerated where they spent the night between May 11 and May 12, 2026."
    elif living_situation == "Temporary Resident / Visitor (Has a main residence elsewhere in Canada)":
        enum_decision = False
        decision_reason = "DO NOT ENUMERATE: Temporary residents who have a main residence elsewhere in Canada must be enumerated at their own main residence."

    # 2. Check clear inclusion parameters if no exclusions tripped
    elif legal_status != "-- Select Status --" and living_situation != "-- Select Situation --":
        # Check explicit death inclusion rule
        if death_status == "On or after May 12, 2026":
            enum_decision = True
            decision_reason = "ENUMERATE: Individuals who died on or after May 12, 2026 are included."
        # Check standard institutional inclusion rule
        elif inst_status == "Yes, admitted LESS than 6 months before Census Day (May 12, 2026)":
            enum_decision = True
            decision_reason = "ENUMERATE: Individuals institutionalized for less than 6 months belong at their main private residence."
        # Check standard residency scenarios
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
            decision_reason = f"ENUMERATE: Individual belongs to the target population and this address serves as their main residence under the condition: '{living_situation}'."

    # Render decision output block
    st.markdown("### Resolution Box")
    if enum_decision is True:
        st.success(f"✔️ **ENUMERATE THIS INDIVIDUAL**\n\n**Reasoning:** {decision_reason}")
        st.caption("📝 *Action:* Enumerate eligible person(s) on the appropriate questionnaire (2A or 2A-L).")
    elif enum_decision is False:
        st.error(f"❌ **DO NOT ENUMERATE**\n\n**Reasoning:** {decision_reason}")
    else:
        st.warning("⚠️ Pending Input: Please ensure you select both a valid Status and a Living Situation above.")

# --- TAB 3: NRFU OUTCOME CODES ---
with tab3:
    st.subheader("💾 Post-Interview Record Keeping")
    st.write("Complete the Survey Specific Identifier (SSID) information on the front of the questionnaire before moving to the next address. Log the outcome below:")
    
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
        "102 - Incorrect phone number": "Phone number for the dwelling is incorrect (e.g., belongs to an incorrect address, a fax machine, or has been disconnected).",
        "312 - Unoccupied dwelling": "The private dwelling meets either: No usual residents on Census Day, OR it is not the main residence of anyone temporarily away on Census Day.",
        "324 - Cancelled listing": "The listing does not exist or meet the definition of a private dwelling on Census Day and has no occupants.",
        "400 - Complete": "Questionnaire was completed and meets completeness requirements.",
        "402 - Incomplete": "The interview was conducted but the questionnaire does not meet completeness requirements. Some questions beyond question 1 may not be answered.",
        "429 - Requires further follow-up": "You are unable to obtain sufficient information to assign another outcome code, and further follow-up is required.",
        "500 - Total refusal": "Respondent refuses to provide any information beyond question 1.",
        "601 - Absent for the duration of collection": "On Census Day (May 12, 2026), the dwelling was occupied, or the occupancy status is unknown, and occupants will be absent past the end of the census collection (July 31, 2026).",
        "701 - Claims to have completed": "Respondent claims to have submitted a questionnaire and they have provided you with the confirmation number.",
        "703 - Census Day occupant moved": "On Census Day (May 12, 2026), the dwelling was occupied but householders have moved."
    }
    
    if outcome_selection != "-- Select Code --":
        st.info(f"**Code Application Criteria:**\n\n{code_details[outcome_selection]}")
        st.success(f"Ready to log code status to assignment paper lists. Case state set to: {outcome_selection[:3]}")
    
    st.markdown("---")
    st.markdown("### ☎️ Important Support Helplines")
    st.text("• Crew Leader (CL) Contact Information: [Refer to field dispatch assignment]")
    st.text("• Line for hearing impaired (TTY): 1-833-830-3109")
    st.text("• If Respondent requests identity verification, have them call: 1-833-852-2026")