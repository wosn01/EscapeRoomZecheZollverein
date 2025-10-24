import streamlit as st  
import time  
  
st.set_page_config(page_title="Zollverein Escape Room", page_icon="⛏️")  
  
if "room" not in st.session_state:  
    st.session_state.room = 1  
if "solved" not in st.session_state:  
    st.session_state.solved = [False]*4  
  
st.title("⛏️ Zeche Zollverein Escape Room")  
st.markdown("Willkommen! Löse die Rätsel, um den digitalen Escape Room zu verlassen. Viel Erfolg! 🚪")  
  
def lade_animation(text="Tür öffnet sich", punkte=3, delay=0.3):  
    msg = st.empty()  
    for i in range(punkte):  
        msg.markdown(f"**{text}{'.' * (i+1)}**")  
        time.sleep(delay)  
    msg.empty()  
  
# Raum 1: Geschichte  
if st.session_state.room == 1:  
    st.subheader("Raum 1: Geschichte")  
    st.write("In welchem Jahr wurde die Zeche Zollverein zum UNESCO-Welterbe erklärt?")  
    antwort = st.text_input("Deine Antwort (Jahreszahl):", key="frage1")  
    if antwort:  
        if antwort.strip() == "2001":  
            st.success("Richtig! Die nächste Tür öffnet sich.")  
            lade_animation()  
            st.session_state.solved[0] = True  
            st.session_state.room = 2  
            st.experimental_rerun()  
        else:  
            st.error("Leider falsch. Tipp: Es war zu Beginn des 21. Jahrhunderts.")  
  
# Raum 2: Gebäude  
if st.session_state.room == 2:  
    st.subheader("Raum 2: Gebäude")  
    st.write("Wie nennt man das Gebäude, in dem die Kohle gewaschen wurde?")  
    antwort = st.radio(  
        "Wähle die richtige Antwort:",  
        ["Förderturm", "Kohlenwäsche", "Maschinenhaus"],  
        key="frage2"  
    )  
    if st.button("Antwort bestätigen", key="button2"):  
        if antwort == "Kohlenwäsche":  
            st.success("Sehr gut! Die nächste Tür öffnet sich.")  
            lade_animation()  
            st.session_state.solved[1] = True  
            st.session_state.room = 3  
            st.experimental_rerun()  
        else:  
            st.error("Leider falsch. Tipp: Es hat mit Waschen zu tun.")  
  
# Raum 3: Technik/Schätzen  
if st.session_state.room == 3:  
    st.subheader("Raum 3: Technik")  
    st.write("Schätze: Wie viele Tonnen Kohle wurden auf Zollverein insgesamt gefördert?")  
    st.write("Tipp: Es sind mehrere Millionen Tonnen.")  
    antwort = st.slider("Deine Schätzung (in Millionen Tonnen)", 10, 300, 100)  
    if st.button("Schätzung abgeben", key="button3"):  
        if 220 <= antwort <= 250:  
            st.success("Sehr gut geschätzt! Die letzte Tür öffnet sich.")  
            lade_animation("Letzte Tür öffnet sich")  
            st.session_state.solved[2] = True  
            st.session_state.room = 4  
            st.experimental_rerun()  
        else:  
            st.error("Nicht ganz. Tipp: Es waren über 200 Millionen Tonnen.")  
  
# Raum 4: Logik/Finale  
if st.session_state.room == 4:  
    st.subheader("Raum 4: Finale Logik")  
    st.write("Welches Symbol steht für die Zeche Zollverein?")  
    antwort = st.radio(  
        "Wähle das richtige Symbol:",  
        ["Förderrad", "Förderturm", "Schornstein"],  
        key="frage4"  
    )  
    if st.button("Escape Room abschließen", key="button4"):  
        if antwort == "Förderturm":  
            st.balloons()  
            st.success("Herzlichen Glückwunsch! Du hast den Escape Room erfolgreich gelöst! 🎉")  
            st.session_state.solved[3] = True  
            st.write("Danke fürs Mitspielen! Sag dem Guide das Lösungswort **'Förderturm'**.")  
        else:  
            st.error("Leider falsch. Tipp: Es ist das bekannteste Bauwerk auf dem Gelände.")  
  
# Fortschritt  
st.progress(sum(st.session_state.solved)/4, text="Fortschritt")  
  
# Neustart-Button  
if all(st.session_state.solved):  
    if st.button("Nochmal spielen"):  
        st.session_state.room = 1  
        st.session_state.solved = [False]*4  
        st.experimental_rerun()  