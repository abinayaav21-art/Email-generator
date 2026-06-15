import streamlit as st

st.set_page_config(
    page_title="AI Email Generator",
    page_icon="📧"
)

st.title("📧 AI Email Generator")

email_type = st.selectbox(
    "Select Email Type",
    [
        "Leave Request",
        "Job Application",
        "Internship Request",
        "Resignation",
        "Meeting Request"
    ]
)

recipient = st.text_input(
    "Recipient Name"
)

sender = st.text_input(
    "Your Name"
)

details = st.text_area(
    "Additional Details"
)

if st.button("Generate Email"):

    email = ""

    if email_type == "Leave Request":

        email = f"""
Subject: Leave Request

Dear {recipient},

I hope you are doing well.

I would like to request leave due to {details}.

Kindly approve my leave request.

Thank you for your consideration.

Best Regards,
{sender}
"""

    elif email_type == "Job Application":

        email = f"""
Subject: Application for Job Position

Dear {recipient},

I hope you are doing well.

I am writing to express my interest in the job opportunity.

{details}

I look forward to hearing from you.

Best Regards,
{sender}
"""

    elif email_type == "Internship Request":

        email = f"""
Subject: Internship Request

Dear {recipient},

I am interested in applying for an internship opportunity.

{details}

I would appreciate the opportunity to contribute and learn.

Best Regards,
{sender}
"""

    elif email_type == "Resignation":

        email = f"""
Subject: Resignation Letter

Dear {recipient},

Please accept this email as my formal resignation.

{details}

Thank you for the support and opportunities.

Best Regards,
{sender}
"""

    elif email_type == "Meeting Request":

        email = f"""
Subject: Meeting Request

Dear {recipient},

I would like to request a meeting regarding:

{details}

Please let me know a suitable time.

Best Regards,
{sender}
"""

    st.subheader("Generated Email")

    st.text_area(
        "Email Output",
        email,
        height=300
    )