import streamlit as st

from config import APP_NAME


# ==========================================================
# Consumers Lack Awareness About Sustainable Purchasing Choices
# ==========================================================

def show_sustainability_awareness():

    st.title("🌱 Sustainable Purchasing Awareness")

    st.markdown(
        "### Problem Statement: Consumers lack awareness about sustainable purchasing choices."
    )

    st.divider()

    # ======================================================
    # Problem Overview
    # ======================================================

    st.subheader("📌 Overview")

    st.info("""
Most consumers want to make environmentally responsible purchases, but a lack of
clear, trustworthy, and accessible information at the point of sale prevents them
from doing so consistently. Vague labeling, greenwashing, and information overload
mean that "sustainable intent" rarely translates into "sustainable action."
""")

    st.divider()

    # ======================================================
    # Root Causes
    # ======================================================

    st.subheader("🔍 Root Causes")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.warning("""
**🏷 Confusing Labels**

- Inconsistent eco-certifications
- No universal sustainability score
- Jargon-heavy packaging claims
""")

    with c2:

        st.warning("""
**🌫 Greenwashing**

- Vague terms like "eco-friendly"
- Unverified sustainability claims
- Marketing over substance
""")

    with c3:

        st.warning("""
**📉 Information Gap**

- No easy way to compare alternatives
- Limited access to supply-chain data
- Sustainability info buried in fine print
""")

    st.divider()

    # ======================================================
    # Impact Snapshot (illustrative)
    # ======================================================

    st.subheader("📊 Impact Snapshot")

    st.caption("Illustrative figures used to frame the scale of the problem — replace with sourced research data as needed.")

    m1, m2, m3, m4 = st.columns(4)

    m1.metric("🛒 Consumers who *want* to buy sustainably", "60%+")
    m2.metric("🤷 Who find it hard to identify sustainable options", "50%+")
    m3.metric("🏷 Who distrust eco-labels", "1 in 3")
    m4.metric("💸 Willing to pay more for verified sustainability", "Majority")

    st.divider()

    # ======================================================
    # Why It Matters
    # ======================================================

    st.subheader("🌍 Why It Matters")

    st.success("""
- **Environmental:** Uninformed purchases sustain demand for high-impact products (excess packaging, unsustainable sourcing, high carbon footprint).
- **Economic:** Sustainable brands struggle to compete when consumers can't easily verify or compare credentials.
- **Behavioral:** Good intentions don't convert into action without clear, low-friction guidance at the moment of decision.
""")

    st.divider()

    # ======================================================
    # Potential Solutions / How AI Can Help
    # ======================================================

    st.subheader("💡 Potential Solutions")

    s1, s2, s3 = st.columns(3)

    with s1:

        st.success("""
### 🤖 AI-Powered Guidance
- Instant product sustainability lookups
- Plain-language label explanations
- Personalized alternative suggestions
""")

    with s2:

        st.success("""
### 🧾 Transparency Tools
- Verified certification lookups
- Supply-chain traceability
- Standardized sustainability scoring
""")

    with s3:

        st.success("""
### 📚 Consumer Education
- Bite-sized sustainability content
- Interactive quizzes & tips
- Community-driven reviews
""")

    st.divider()

    # ======================================================
    # Notes Section
    # ======================================================

    st.subheader("📝 Notes & Next Steps")

    st.text_area(
        "Add research notes, data sources, or next steps for this problem statement:",
        placeholder="e.g., Cite Nielsen/GlobeScan sustainability studies, define target user persona, outline MVP features...",
        height=150,
    )

    st.divider()

    st.caption(f"{APP_NAME} • Problem Statement Module")
