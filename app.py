
import streamlit as st
from integrations.google_sheets import get_recent_leads


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Lead Qualification & Response AI",
    page_icon="🤖",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 3rem;
        max-width: 1500px;
    }

    h1 {
        font-weight: 750 !important;
        letter-spacing: -1.2px;
    }

    .hero-caption {
        color: #9CA3AF;
        font-size: 15px;
        margin-top: -8px;
        margin-bottom: 25px;
    }

    .section-label {
        color: #9CA3AF;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-bottom: 8px;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 14px;
        border-color: rgba(128, 128, 128, 0.25);
    }

    div[data-testid="stMetric"] {
        padding: 8px 4px;
    }

    div[data-testid="stMetricLabel"] {
        font-size: 14px;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        font-size: 32px;
        font-weight: 750;
    }

    div.stButton > button {
        border-radius: 9px;
        font-weight: 600;
        min-height: 40px;
    }

    div[data-testid="stDataFrame"] {
        border-radius: 12px;
        overflow: hidden;
    }

    .footer {
        color: #9CA3AF;
        font-size: 12px;
        text-align: center;
        padding-top: 15px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

header_col1, header_col2 = st.columns([5, 1])

with header_col1:
    st.title("🤖 Lead Qualification & Response AI")

    st.markdown(
        '<div class="hero-caption">'
        'AI-powered lead understanding, qualification, '
        'personalized responses, and automated email communication.'
        '</div>',
        unsafe_allow_html=True
    )

with header_col2:
    st.write("")

    if st.button("↻ Refresh Data", use_container_width=True):
        st.rerun()


st.divider()


# --------------------------------------------------
# LOAD LEAD DATA
# --------------------------------------------------

st.markdown(
    '<div class="section-label">OVERVIEW</div>',
    unsafe_allow_html=True
)

st.subheader("Lead Management Dashboard")

try:
    leads = get_recent_leads()

    total_leads = len(leads)

    sent_emails = sum(
        lead["email_status"] == "Sent"
        for lead in leads
    )

    pending_emails = sum(
        lead["email_status"] in ["Pending Send", "Sending"]
        for lead in leads
    )

    high_priority = sum(
        lead["priority"] == "High"
        for lead in leads
    )

    failed_emails = sum(
        lead["email_status"] in ["Failed", "Send Uncertain"]
        for lead in leads
    )

    skipped_emails = sum(
        lead["email_status"] == "Skipped"
        for lead in leads
    )


    # --------------------------------------------------
    # KPI CARDS
    # --------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        with st.container(border=True):
            st.metric("Total Leads", total_leads)
            st.caption("All recorded inquiries")

    with col2:
        with st.container(border=True):
            st.metric("Emails Sent", sent_emails)
            st.caption("Accepted by Gmail API")

    with col3:
        with st.container(border=True):
            st.metric("Pending Emails", pending_emails)
            st.caption("Awaiting processing")

    with col4:
        with st.container(border=True):
            st.metric("High Priority", high_priority)
            st.caption("Leads requiring attention")


    # --------------------------------------------------
    # EMAIL STATUS SUMMARY
    # --------------------------------------------------

    st.markdown("")

    st.markdown(
        '<div class="section-label">EMAIL PERFORMANCE</div>',
        unsafe_allow_html=True
    )

    status1, status2, status3 = st.columns(3)

    with status1:
        st.metric("Sent", sent_emails)

    with status2:
        st.metric("Failed / Uncertain", failed_emails)

    with status3:
        st.metric("Skipped", skipped_emails)


    st.divider()


    # --------------------------------------------------
    # RECENT LEADS TABLE
    # --------------------------------------------------

    st.markdown(
        '<div class="section-label">LEAD ACTIVITY</div>',
        unsafe_allow_html=True
    )

    st.subheader("Recent Leads")

    if leads:

        display_leads = []

        for lead in leads:

            created_at = lead.get("created_at", "")

            if created_at:
                created_at = (
                    str(created_at)[:16].replace("T", " ")
                )

            display_leads.append({
                "Name": lead.get("name", ""),
                "Email": lead.get("email", ""),
                "Company": lead.get("company", ""),
                "Score": int(lead.get("score") or 0),
                "Priority": lead.get("priority", ""),
                "Recommended Action": lead.get("action", ""),
                "Email Status": lead.get("email_status", ""),
                "Created At": created_at
            })


        st.dataframe(
            display_leads,
            use_container_width=True,
            hide_index=True,
            height="auto",
            column_config={
                "Name": st.column_config.TextColumn(
                    "Lead Name",
                    width="small"
                ),
                "Email": st.column_config.TextColumn(
                    "Email Address",
                    width="medium"
                ),
                "Company": st.column_config.TextColumn(
                    "Company",
                    width="small"
                ),
                "Score": st.column_config.ProgressColumn(
                    "Lead Score",
                    min_value=0,
                    max_value=100,
                    format="%d/100",
                    width="small"
                ),
                "Priority": st.column_config.TextColumn(
                    "Priority",
                    width="small"
                ),
                "Recommended Action": st.column_config.TextColumn(
                    "Action",
                    width="medium"
                ),
                "Email Status": st.column_config.TextColumn(
                    "Email Status",
                    width="small"
                ),
                "Created At": st.column_config.TextColumn(
                    "Created At",
                    width="small"
                )
            }
        )

        st.caption(
            f"Showing {len(display_leads)} recent lead records."
        )

    else:
        st.info(
            "No leads found yet. Submit an inquiry through "
            "your connected Google Form to get started."
        )


except Exception as error:
    st.error("Unable to load lead dashboard.")
    st.exception(error)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    '<div class="footer">'
    'Lead Qualification & Response AI · '
    'Powered by Python, Gemini, Gmail API & Google Sheets'
    '</div>',
    unsafe_allow_html=True
)
