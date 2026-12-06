import streamlit as st

st.set_page_config(page_title="Fake Job Detector")
st.title("🕵️ Fake Job Detector")
st.write("Job description ah inga paste pannunga, fake ah real ah nu solluren!")

job_text = st.text_area("Job Description:", height=200, placeholder="Ex: Work from home, daily 5000 salary, no interview...")

if st.button("Check Pannu"):
    if job_text == "":
        st.warning("First job description type pannu da!")
    else:
        text = job_text.lower()
        score = 0
        reasons = []
        if "http" in text or "bit.ly" in text or ".com" in text or "click" in text and "link" in text:
            score +=30
            reasons.append("Suspicious Linkanupuranga")

        if "whatsapp" in text or "telegram" in text:
            score += 30
            reasons.append("WhatsApp / Telegram la contact solranga")
        if "registration fee" in text or ("pay" in text and "fee" in text):
            score += 30
            reasons.append("Fees / Money kekuranga")
        if "no interview" in text or "no experience" in text:
            score += 20
            reasons.append("Interview illama velai tharanga")
        if "daily" in text and "5000" in text:
            score += 20
            reasons.append("Rompa periya salary ah easy ah solranga")

        if score >= 50:
            st.error(f"🚨 FAKE ah iruka 99% chance! Score: {score}/100")
            for r in reasons:
                st.write("- " + r)
        elif score >= 20:
            st.warning(f"⚠️ Konjam doubt ah iruku! Score: {score}/100")
            for r in reasons:
                st.write("- " + r)
        else:
            st.success(f"✅ Real ah iruka chance athigam! Score: {score}/100")

st.write("---")
st.write("Made by you ❤️")
