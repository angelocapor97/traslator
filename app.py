import streamlit as st
import csv
import random
import string
import os
from PIL import Image
import io
import base64

percorso_file = "dizionario.csv"


def carica_dizionario(percorso_file):
    dizionario = {}
    if not os.path.exists(percorso_file):
        with open(percorso_file, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["italiano", "tocchese"])
        return dizionario
    with open(percorso_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=",")
        for riga in reader:
            it = riga["italiano"].strip().lower()
            to = riga["tocchese"].strip()
            if it:
                dizionario[it] = to
    return dizionario


def aggiungi_parola(percorso_file, italiano, tocchese):
    nuovo_file = (
        not os.path.exists(percorso_file) or os.path.getsize(percorso_file) == 0
    )
    with open(percorso_file, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if nuovo_file:
            writer.writerow(["italiano", "tocchese"])
        writer.writerow([italiano, tocchese])


def pulisci_input(testo):
    return testo.translate(str.maketrans("", "", string.punctuation)).strip().lower()


img_str = ""
img_path = "Urbex-Campania-paesi-abbandonati-borgo-fantasma-di-Tocco-Caudio-1.jpg"
try:
    if os.path.exists(img_path):
        img = Image.open(img_path)
        buffered = io.BytesIO()
        img.save(buffered, format="JPEG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
except Exception:
    pass


background_style = (
    f'background-image: url("data:image/jpeg;base64,{img_str}");'
    if img_str
    else "background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);"
)

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto+Slab:wght@400;700&display=swap');

    .stApp {{
        {background_style}
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        font-family: 'Roboto Slab', serif;
        color: #fff;
    }}

    /* Titolo principale */
    h1 {{ 
        text-align: center; 
        color: #ffd699; 
        margin-top: 20px;
        font-size: 3rem !important;
        text-shadow: 3px 3px 8px rgba(0,0,0,0.8);
        margin-bottom: 10px !important;
    }}

    /* Sottotitoli */
    h2 {{ 
        text-align: center; 
        margin-top: 40px; 
        color: #ffe0b3;
        font-size: 1.8rem !important;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.8);
    }}

    h3 {{
        color: #ffe0b3;
        font-size: 1.3rem !important;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.8);
        margin-top: 50px !important;
    }}

    /* Box con blur migliorato per leggibilità */
    .blur-box {{
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        background-color: rgba(0,0,0,0.6);
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 20px;
        text-align: center;
        border: 2px solid rgba(255,214,153,0.3);
    }}

    /* Filastrocca di benvenuto */
    .filastrocca {{
        font-size: 22px;
        font-weight: 400;
        color: #fff5e6;
        margin: 30px auto;
        line-height: 1.8;
        max-width: 700px;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.9);
    }}

    /* Box traduzione principale */
    .main-translation-area {{
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        background-color: rgba(0,0,0,0.7);
        border-radius: 20px;
        padding: 35px;
        margin: 30px auto;
        max-width: 800px;
        border: 3px solid rgba(255,214,153,0.5);
        box-shadow: 0 8px 32px rgba(0,0,0,0.5);
    }}

    /* Parola da tradurre */
    .parola-box {{
        font-size: 28px;
        font-weight: 700;
        color: #ffdd99;
        margin: 20px 0;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.9);
    }}

    /* Traduzione */
    .traduzione-box {{
        font-size: 32px;
        font-weight: 700;
        color: #99ccff;
        margin: 20px 0;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.9);
    }}

    /* Input field */
    .stTextInput > div > div > input {{
        background-color: rgba(255,255,255,0.15) !important;
        color: #fff !important;
        border-radius: 10px !important;
        border: 2px solid rgba(255,214,153,0.4) !important;
        font-size: 18px !important;
        padding: 12px !important;
        text-shadow: 1px 1px 3px rgba(0,0,0,0.8);
    }}

    .stTextInput > div > div > input:focus {{
        border-color: rgba(255,214,153,0.8) !important;
        box-shadow: 0 0 10px rgba(255,214,153,0.5) !important;
    }}

    /* Nasconde label del text input */
    .stTextInput > label {{
        display: none !important;
    }}

    /* Nasconde il contenitore vuoto del text input */
    .main-translation-area .stTextInput {{
        margin-bottom: 0 !important;
    }}

    .main-translation-area .stTextInput > div {{
        margin-bottom: 0 !important;
    }}

    /* Pulsante TRADUCI principale - più grande e visibile */
    .stButton > button {{
        background-color: rgba(0,0,0,0.7) !important;
        color: #fff !important;
        border-radius: 12px !important;
        border: 2px solid rgba(255,214,153,0.5) !important;
        font-size: 26px !important;
        font-weight: 700 !important;
        padding: 20px 50px !important;
        width: 100% !important;
        box-shadow: 0 8px 25px rgba(0,0,0,0.6) !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
        transition: all 0.3s ease !important;
        margin: 25px 0 !important;
    }}

    .stButton > button:hover {{
        background-color: rgba(0,0,0,0.85) !important;
        border-color: rgba(255,214,153,0.8) !important;
        box-shadow: 0 10px 30px rgba(0,0,0,0.8) !important;
        transform: translateY(-3px);
    }}

    /* Pulsanti secondari */
    div[data-testid="stExpander"] .stButton > button,
    .stApp > div > div > div > div:last-child .stButton > button {{
        background-color: rgba(0,0,0,0.6) !important;
        border: 2px solid rgba(255,214,153,0.4) !important;
        font-size: 16px !important;
        padding: 10px 20px !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.4) !important;
    }}

    div[data-testid="stExpander"] .stButton > button:hover,
    .stApp > div > div > div > div:last-child .stButton > button:hover {{
        background-color: rgba(0,0,0,0.75) !important;
        border-color: rgba(255,214,153,0.6) !important;
    }}

    /* Expander */
    .streamlit-expanderHeader {{
        background-color: rgba(0,0,0,0.5) !important;
        border-radius: 10px !important;
        color: #ffe0b3 !important;
        font-weight: 600 !important;
    }}

    /* Messaggi di avviso */
    .stAlert {{
        background-color: rgba(0,0,0,0.6) !important;
        backdrop-filter: blur(10px) !important;
        border-radius: 10px !important;
    }}

    /* Lista parole */
    .stMarkdown p {{
        text-shadow: 1px 1px 3px rgba(0,0,0,0.8);
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown("<h1>👴 Rocco, lo traduttore de Tuocco</h1>", unsafe_allow_html=True)
st.markdown(
    """
    <div class="blur-box filastrocca">
    Sono di Tocco, fiero del mio paese.<br>
    Scrivi una parola in italiano e te la traduco in tocchese.<br>
    Parlamo accussine da Fruini alla Riola.<br>
    Scrivi e chiano chiano de lo tocchese ti fazzo scola.
    </div>
    """,
    unsafe_allow_html=True,
)

dizionario = carica_dizionario(percorso_file)


st.markdown(
    """
    <h2 style='text-align: center; margin-top: 40px; margin-bottom: 25px; color: #ffe0b3; font-size: 1.8rem; text-shadow: 2px 2px 6px rgba(0,0,0,0.8);'> Traduci dall'italiano al tocchese</h2>
    """,
    unsafe_allow_html=True,
)

user_input = st.text_input(
    "Inserisci la parola o frase italiana:",
    key="input_parola",
    placeholder="Scrivi qui la parola da tradurre...",
)

traduci_btn = st.button(" TRADUCI", key="btn_traduci", use_container_width=True)

if traduci_btn:
    if user_input:
        user_input_pulito = pulisci_input(user_input)
        parole = user_input_pulito.split()
        traduzioni = [dizionario[p] for p in parole if p in dizionario]

        if traduzioni:
            st.markdown(
                f"<div class='blur-box traduzione-box'> {' '.join(traduzioni)}</div>",
                unsafe_allow_html=True,
            )
        else:
            st.warning(
                " Rocco: "
                + random.choice(
                    [
                        "Nun o saccio come dice!",
                        "Ripietilo, ca forse mo' capisco.",
                        "Hmm... sta parola nun a trovo dinto o vocabolario de Tuocco."
                        "Boh, si o sai o to dicino come si dice scrivilo loco sotta",
                    ]
                )
            )
    else:
        st.info(" Inserisci prima una parola da tradurre!")


st.markdown("<h3>  Insegna nuove parole a Rocco</h3>", unsafe_allow_html=True)
with st.expander("➕ Aggiungi una nuova parola al dizionario"):
    nuova_it = st.text_input("Parola italiana", key="it")
    nuova_to = st.text_input("Traduzione in tocchese", key="to")
    if st.button("Aggiungi parola"):
        if nuova_it and nuova_to:
            nuova_it_pulita = pulisci_input(nuova_it)
            dizionario[nuova_it_pulita] = nuova_to
            aggiungi_parola(percorso_file, nuova_it_pulita, nuova_to)
            st.success(f"✅ Rocco: Ho imparato '{nuova_it_pulita}' -> '{nuova_to}'!")
        else:
            st.error("❌ Rocco: Devi inserire entrambe le parole!")


st.markdown("<br>", unsafe_allow_html=True)
if st.button("📖 Mostra tutte le parole del dizionario"):
    if dizionario:
        st.markdown("<div class='blur-box'>", unsafe_allow_html=True)
        st.write("**Parole conosciute da Rocco:**")
        for it, to in sorted(dizionario.items()):
            st.write(f"• {it} → {to}")
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("Il dizionario è ancora vuoto. Inizia ad aggiungere parole!")
