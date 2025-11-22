# final_hr_agent.py
# -----------------------------------------
# AI HR FAQ Agent (Console Version)
# Multi-Language: English, Marathi, Hindi
#
# NOTE:
# - This is the core agent logic.
# - Later, this same logic can be connected to:
#   (a) CrewAI (as backend brain)
#   (b) Streamlit (as web UI)
# -----------------------------------------


def answer_hr_question(question: str, lang: str = "en") -> str:
    """
    Very simple rule-based HR FAQ agent.
    lang:
        "en" - English
        "mr" - Marathi
        "hi" - Hindi
    """

    q = question.lower()

    # ---------- English ----------
    if lang == "en":
        if "leave" in q or "holiday" in q or "vacation" in q:
            return (
                "Our company generally gives different types of leaves like "
                "casual leave, sick leave and paid leave. The exact number "
                "and rules are written in the HR policy document or your "
                "appointment letter. Please contact HR for precise details."
            )
        if "salary" in q or "pay" in q:
            return (
                "Salary is usually credited once a month into the employee's "
                "bank account. The date, structure and deductions are written "
                "in your offer letter or can be confirmed with HR payroll."
            )
        if "notice" in q or "resign" in q or "resignation" in q:
            return (
                "The notice period depends on your role and company policy. "
                "Usually it is between 1 to 3 months. Please read your "
                "appointment letter or HR policy for the exact notice period."
            )
        if "work from home" in q or "wfh" in q or "remote" in q:
            return (
                "Work-from-home (WFH) policy is decided by the company and "
                "team manager. Please check the latest HR circular or discuss "
                "with your manager/HR for current rules."
            )
        if "probation" in q:
            return (
                "Probation period is a trial period for new employees. "
                "Its duration and rules are clearly mentioned in your "
                "appointment letter or HR policy."
            )
        # default fallback English
        return (
            "I am a simple HR FAQ demo agent. I do not have an exact answer "
            "for this question. Please contact your HR department for detailed information."
        )

    # ---------- Marathi ----------
    if lang == "mr":
        # येथे आपण प्रश्नात English शब्द देखील वापरले असतील म्हणून
        # खाली कधी कधी q (lowercase English) आणि original question दोन्ही तपासतो.
        if "रजा" in question or "सुट्टी" in question or "leave" in q:
            return (
                "कंपनीमध्ये साधारणपणे casual leave, sick leave आणि paid leave अशा "
                "वेगवेगळ्या रजा मिळतात. नक्की किती रजा, कोणत्या प्रकारची रजा आणि "
                "नियम काय आहेत हे जाणून घेण्यासाठी HR policy document किंवा तुमचे "
                "appointment/offer letter पहा किंवा HR department शी संपर्क करा."
            )
        if "पगार" in question or "salary" in q:
            return (
                "पगार साधारणपणे दर महिन्याला तुमच्या बँक खात्यात जमा होतो. "
                "नक्की तारीख, पगाराची रचना (CTC, in-hand) आणि वजावट (PF, tax वगैरे) "
                "ह्या सगळ्या गोष्टी तुमच्या offer letter मध्ये किंवा HR payroll कडून मिळू शकतात."
            )
        if "notice" in q or "राजीनामा" in question:
            return (
                "Notice period तुमच्या role आणि कंपनीच्या policy वर अवलंबून असतो. "
                "साधारणपणे तो १ ते ३ महिने असू शकतो. तुमच्या appointment letter मध्ये "
                "नक्की किती notice period आहे हे स्पष्टपणे लिहिलेले असते."
            )
        if "work from home" in q or "घरून" in question or "wfh" in q:
            return (
                "Work from home (घरून काम) policy कंपनी आणि तुमचे reporting manager "
                "ठरवतात. सध्याच्या नियमांसाठी HR चा circular पहा किंवा तुमच्या "
                "manager/HR शी थेट बोला."
            )
        if "probation" in q or "प्रोबेशन" in question:
            return (
                "Probation period म्हणजे नवीन कर्मचारीसाठी असलेला परिक्षाकाल आहे. "
                "या काळात तुमचे काम, वागणूक आणि performance पाहिले जाते. "
                "Probation किती महिन्यांचा आहे आणि त्याचे नियम काय आहेत हे "
                "appointment letter मध्ये दिलेले असते."
            )
        # default fallback Marathi
        return (
            "मी एक साधा HR FAQ demo agent आहे. या प्रश्नाचे अचूक उत्तर माझ्याकडे नाही. "
            "कृपया तुमच्या HR department शी संपर्क करा."
        )

    # ---------- Hindi ----------
    if lang == "hi":
        if "छुट्टी" in question or "leave" in q or "अवकाश" in question:
            return (
                "कंपनी में आमतौर पर casual leave, sick leave और paid leave दी जाती हैं. "
                "कितनी छुट्टियाँ मिलती हैं और उनके नियम क्या हैं, यह सब HR policy "
                "या आपके appointment/offer letter में लिखा होता है. अधिक जानकारी के लिए HR से संपर्क करें."
            )
        if "salary" in q or "वेतन" in question or "पगार" in question:
            return (
                "सैलरी आमतौर पर महीने में एक बार आपके बैंक अकाउंट में क्रेडिट की जाती है. "
                "सही तारीख, structure (CTC, in-hand) और deductions (PF, tax आदि) का "
                "detail आपके offer letter या HR payroll से मिल सकता है."
            )
        if "notice" in q or "resign" in q or "इस्तीफा" in question:
            return (
                "Notice period आपकी role और company policy पर depend करता है. "
                "आमतौर पर 1 से 3 महीने के बीच होता है. Exact notice period के लिए "
                "अपने appointment letter या HR policy को देखें."
            )
        if "work from home" in q or "घर से" in question or "wfh" in q:
            return (
                "Work from home policy company और आपके manager decide करते हैं. "
                "कृपया latest HR circular देखें या अपने manager/HR से बात करें."
            )
        if "probation" in q or "प्रोबेशन" in question:
            return (
                "Probation period नए employees के लिए trial period होता है. "
                "इस दौरान आपका performance और behaviour देखा जाता है. "
                "Probation की अवधि और नियम appointment letter में लिखे होते हैं."
            )
        # default fallback Hindi
        return (
            "मैं एक simple HR FAQ demo agent हूँ. इस सवाल का exact जवाब मेरे पास नहीं है. "
            "कृपया detail के लिए HR department से संपर्क करें."
        )

    # ---------- Fallback for unknown language ----------
    return "Language not supported yet."


def choose_language() -> str:
    """Ask user which language to use and return code 'en'/'mr'/'hi'."""
    print("Choose language / भाषा निवडा / भाषा चुनें:")
    print("1. English")
    print("2. Marathi (मराठी)")
    print("3. Hindi (हिंदी)")

    choice = input("\nEnter 1 / 2 / 3: ").strip()

    if choice == "1":
        return "en"
    if choice == "2":
        return "mr"
    if choice == "3":
        return "hi"

    print("Invalid choice. Defaulting to English.\n")
    return "en"


def main():
    print("=======================================")
    print("        🤖 AI HR FAQ Agent            ")
    print("        (Console Demo Project)        ")
    print("=======================================\n")

    lang = choose_language()

    print("\nType your HR question (or 'exit' to quit):\n")

    while True:
        user_q = input("You: ")

        if user_q.lower().strip() in ["exit", "quit", "bye"]:
            if lang == "mr":
                print("Agent: धन्यवाद! भेटूया पुन्हा 👋")
            elif lang == "hi":
                print("Agent: धन्यवाद! फिर मिलेंगे 👋")
            else:
                print("Agent: Thank you! Goodbye 👋")
            break

        answer = answer_hr_question(user_q, lang)
        print("Agent:", answer)
        print("-" * 40)


if __name__ == "__main__":
    main()