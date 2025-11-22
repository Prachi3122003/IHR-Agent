 crew_ai_app.py
# Crew AI HR FAQ Agent (Streamlit GUI version)
# Offline, simple Python + Streamlit app

import streamlit as st

# ------------------- HR FAQ Logic -------------------
def answer_hr_question(question: str, lang: str = "en") -> str:
    q = question.lower()

    # English
    if lang == "en":
        if "leave" in q or "holiday" in q or "vacation" in q:
            return "Our company usually gives casual, sick, and paid leaves. Check HR policy or contact HR."
        if "salary" in q or "pay" in q:
            return "Salary is credited monthly. Check your offer letter or HR payroll for details."
        if "notice" in q or "resign" in q:
            return "Notice period depends on your role (usually 1-3 months). Check your appointment letter."
        if "work from home" in q or "wfh" in q or "remote" in q:
            return "WFH policy is decided by company/manager. Check HR circular or talk to your manager."
        return "I am a simple HR FAQ agent. Contact HR for detailed answers."

    # Marathi
    if lang == "mr":
        if "रजा" in q or "leave" in q or "सुट्टी" in q:
            return "कंपनीमध्ये casual, sick आणि paid leave मिळतात. तपशीलासाठी HR policy किंवा HR department शी संपर्क करा."
        if "पगार" in q or "salary" in q:
            return "पगार दर महिन्याला जमा होतो. तपशीलासाठी offer letter किंवा HR payroll पाहा."
        if "notice" in q or "राजीनामा" in q:
            return "Notice period तुमच्या role वर अवलंबून असतो (साधारण १-३ महिने). appointment letter पहा."
        if "work from home" in q or "wfh" in q or "घरून" in q:
            return "WFH policy कंपनी/मॅनेजर ठरवतात. नवीन नियम HR circular पाहा किंवा मॅनेजर/HR शी बोला."
        return "मी एक साधा HR FAQ agent आहे. तपशीलासाठी HR department शी संपर्क करा."

    # Hindi
    if lang == "hi":
        if "छुट्टी" in q or "leave" in q or "holiday" in q:
            return "कंपनी में casual, sick और paid leave मिलती है. विवरण के लिए HR policy या HR department से संपर्क करें."
        if "salary" in q or "पगार" in q or "वेतन" in q:
            return "सैलरी हर महीने बैंक में जमा होती है. विवरण के लिए offer letter या HR payroll देखें."
        if "notice" in q or "resign" in q or "इस्तीफा" in q:
            return "Notice period आपकी role पर निर्भर करता है (आमतौर 1-3 महीने). appointment letter देखें."
        if "work from home" in q or "wfh" in q or "घर से" in q:
            return "WFH policy कंपनी/टीम मैनेजर तय करते हैं. HR circular देखें या manager/HR से बात करें."
        return "मैं एक simple HR FAQ agent हूँ. विस्तार के लिए HR department से संपर्क करें."

    return "Language not supported yet."

# ------------------- Streamlit UI -------------------
st.set_page_config(page_title="Crew AI HR FAQ Agent", page_icon="🤖")

st.title("🤖 Crew AI HR FAQ Agent")
st.write("Ask your HR-related questions in English, Marathi, or Hindi (Offline)")

# Language selection
lang_option = st.selectbox("Select Language / भाषा निवडा / भाषा चुनें:", ["English", "Marathi", "Hindi"])
lang_map = {"English": "en", "Marathi": "mr", "Hindi": "hi"}
lang = lang_map[lang_option]

# User question input
question = st.text_input("Type your HR question here:")

# Answer button
if st.button("Get Answer"):
    if question.strip() == "":
        st.warning("Please type a question first!")
    else:
        answer = answer_hr_question(question, lang)
        st.success(answer)