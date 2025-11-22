# app.py
# Simple AI HR FAQ Chat Agent (console version)
# No Streamlit, no internet, only basic Python 😊

def answer_hr_question(question: str, lang: str = "en") -> str:
    """
    Very simple rule-based HR FAQ answerer.
    lang: "en" = English, "mr" = Marathi, "hi" = Hindi
    """

    q = question.lower()

    # --- English templates ---
    if lang == "en":
        if "leave" in q or "holiday" in q or "vacation" in q:
            return (
                "Our company usually gives casual leaves, sick leaves and paid leaves. "
                "For exact count and rules, employees should check the HR policy document "
                "or contact the HR team."
            )
        if "salary" in q or "pay" in q:
            return (
                "Salary is generally credited monthly to the employee's bank account. "
                "For exact date, structure and deductions, please refer to your offer letter "
                "or contact HR payroll."
            )
        if "notice" in q or "resign" in q:
            return (
                "Notice period depends on your role and company policy. "
                "Usually it is between 1 to 3 months. Please read your appointment "
                "letter or HR policy for the exact notice period."
            )
        if "work from home" in q or "wfh" in q or "remote" in q:
            return (
                "Work-from-home policy is decided by the company and team manager. "
                "Please check latest HR circular or talk to your manager/HR."
            )
        # default answer
        return (
            "I am a simple HR FAQ demo agent. I don't know the exact answer for this question, "
            "but you can contact your HR department for detailed information."
        )

    # --- Marathi templates ---
    if lang == "mr":
        if "रजा" in q or "leave" in q or "सुट्टी" in q:
            return (
                "कंपनीमध्ये साधारणपणे casual leave, sick leave आणि paid leave मिळतात. "
                "नक्की किती रजा आणि नियम काय आहेत हे जाणून घेण्यासाठी HR policy document "
                "किंवा HR department शी संपर्क करा."
            )
        if "पगार" in q or "salary" in q:
            return (
                "पगार साधारणपणे दर महिन्याला बँक खात्यात जमा होतो. "
                "नक्की तारीख, पगाराची रचना आणि वजावट जाणून घेण्यासाठी तुमच्या offer letter "
                "किंवा HR payroll शी संपर्क करा."
            )
        if "notice" in q or "राजीनामा" in q:
            return (
                "Notice period तुमच्या role आणि कंपनीच्या policy वर अवलंबून असतो. "
                "साधारणपणे १ ते ३ महिने असतो. नक्की किती आहे हे जाणून घेण्यासाठी "
                "appointment letter किंवा HR policy वाचा."
            )
        if "work from home" in q or "wfh" in q or "घरून" in q:
            return (
                "Work from home policy कंपनी आणि टीम मॅनेजर ठरवतात. "
                "नवीन नियम जाणून घेण्यासाठी HR चा circular पहा किंवा "
                "तुमच्या मॅनेजर/HR शी बोला."
            )
        return (
            "मी एक साधा HR FAQ demo agent आहे. या प्रश्नाचे अचूक उत्तर माझ्याकडे नाही. "
            "कृपया तुमच्या HR department शी संपर्क करा."
        )

    # --- Hindi templates ---
    if lang == "hi":
        if "छुट्टी" in q or "leave" in q or "holiday" in q:
            return (
                "कंपनी में आमतौर पर casual leave, sick leave और paid leave दिए जाते हैं. "
                "कितनी छुट्टियाँ मिलती हैं और नियम क्या हैं, इसके लिए HR policy "
                "या HR department से संपर्क करें."
            )
        if "salary" in q or "पगार" in q or "वेतन" in q:
            return (
                "सैलरी आमतौर पर हर महीने बैंक अकाउंट में क्रेडिट की जाती है. "
                "सही तारीख, structure और deductions जानने के लिए offer letter "
                "या HR payroll से पूछें."
            )
        if "notice" in q or "resign" in q or "इस्तीफा" in q:
            return (
                "Notice period आपकी role और company policy पर depend करता है. "
                "आमतौर पर 1 से 3 महीने होता है. सही जानकारी के लिए "
                "appointment letter या HR policy देखिए."
            )
        if "work from home" in q or "wfh" in q or "घर से" in q:
            return (
                "Work from home policy company और team manager decide करते हैं. "
                "नए नियमों के लिए HR circular देखें या manager/HR से बात करें."
            )
        return (
            "मैं एक simple HR FAQ demo agent हूँ. इस सवाल का exact जवाब मेरे पास नहीं है. "
            "कृपया detail के लिए HR department से संपर्क करें."
        )

    # fallback
    return "Language not supported yet."


def main():
    print("=======================================")
    print("   🤖 AI HR FAQ Agent (Console Demo)   ")
    print("=======================================\n")

    print("Choose language / भाषा निवडा / भाषा चुनें:")
    print("1. English")
    print("2. Marathi (मराठी)")
    print("3. Hindi (हिंदी)")

    lang_choice = input("\nEnter 1 / 2 / 3: ").strip()

    if lang_choice == "1":
        lang = "en"
    elif lang_choice == "2":
        lang = "mr"
    elif lang_choice == "3":
        lang = "hi"
    else:
        print("Invalid choice. Defaulting to English.")
        lang = "en"

    print("\nType your HR question (or 'exit' to quit):\n")

    while True:
        user_q = input("You: ")

        if user_q.lower().strip() in ["exit", "quit", "bye"]:
            print("Agent: Thank you! Goodbye 👋")
            break

        ans = answer_hr_question(user_q, lang)
        print("Agent:", ans)
        print("-" * 40)


if __name__ == "__main__":
    main()