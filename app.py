import streamlit as st
import pandas as pd
import numpy as np
import math

st.set_page_config(page_title="Estatística Decisória", layout="wide")

st.markdown("""
<style>
    :root {
        --primary-color: #22c7ff;
        --background-color: #0b1423;
        --secondary-background-color: #16263e;
        --text-color: #ffffff;
    }

    .stApp {
        background-color: #0b1423 !important;
        color: #ffffff !important;
    }

    div[data-baseweb="input"], div[data-baseweb="base-input"] {
        background-color: #16263e !important;
        border: 1px solid #1f4e79 !important;
        color: white !important;
    }

    input[type="number"], input[type="text"] {
        background-color: transparent !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        caret-color: white !important;
        border: none !important;
    }

    input:focus {
        background-color: transparent !important;
        outline: none !important;
        box-shadow: none !important;
    }

    input::-webkit-outer-spin-button,
    input::-webkit-inner-spin-button {
        -webkit-appearance: none !important;
        margin: 0 !important;
    }

    label {
        color: #8fb3d9 !important;
        font-weight: 500 !important;
    }

    .stButton > button {
        background-color: #1f4e79 !important;
        color: white !important;
        border: 1px solid #22c7ff !important;
        border-radius: 4px !important;
        height: 45px !important;
        width: 100% !important;
        font-weight: bold !important;
    }

    .stButton > button:hover {
        background-color: #22c7ff !important;
        color: #0b1423 !important;
    }

    .card {
        background: #13233d !important;
        border: 1px solid #1f4e79 !important;
        border-radius: 10px !important;
        padding: 20px !important;
        text-align: center !important;
        margin-bottom: 10px !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3) !important;
    }
    .card-title { font-size: 11px; color: #8fb3d9; text-transform: uppercase; letter-spacing: 1.5px; }
    .card-value { font-size: 28px; font-weight: bold; margin: 10px 0; }
    .blue  { color: #22c7ff; }
    .yellow{ color: #ffd166; }
    .green { color: #00f5a0; }
    .pink  { color: #ff5c8a; }
    .purple{ color: #bb86fc; }

    .section-box {
        background: #101d2f !important;
        border-radius: 10px !important;
        padding: 20px !important;
        border: 1px solid #1f4e79 !important;
        margin-bottom: 20px !important;
    }

    /* TABELA MELHORADA */
    table {
        width: 100% !important;
        border-collapse: collapse !important;
        color: #ffffff !important;
        border-radius: 10px !important;
        overflow: hidden !important;
    }

    thead tr th {
        background-color: #16263e !important;
        color: #22c7ff !important;
        padding: 14px !important;
        text-align: center !important;
        border-bottom: 2px solid #1f4e79 !important;
        font-size: 12px !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
    }

    tbody tr td {
        padding: 12px !important;
        text-align: center !important;
        border: 1px solid #1f4e79 !important;
        font-size: 14px !important;
    }

    tbody tr:nth-child(even) {
        background-color: #101d2f !important;
    }

    tbody tr:nth-child(odd) {
        background-color: #0d1b2a !important;
    }

    tbody tr:last-child td {
        background-color: #16263e !important;
        font-weight: bold !important;
        color: #00f5a0 !important;
        border-top: 2px solid #1f4e79 !important;
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# LÓGICA
# =========================================================
if "dados" not in st.session_state:
    st.session_state.dados = []

def format_num(n):
    if isinstance(n, (int, float)):
        return float(f"{n:.4f}")
    return n

def card(titulo, valor, formula, cor_classe):
    st.markdown(f"""
    <div class="card">
        <div class="card-title">{titulo}</div>
        <div class="card-value {cor_classe}">{valor}</div>
        <div style="color:#5c7a99; font-size:10px; font-family:monospace;">{formula}</div>
    </div>
    """, unsafe_allow_html=True)

# =========================================================
# INTERFACE
# =========================================================
st.markdown("### 📊 Estatística Descritiva")

with st.container():
    st.markdown('<div class="section-box">', unsafe_allow_html=True)
    c_in1, c_in2, c_in3, c_in4 = st.columns([2, 2, 2, 1.5])

    with c_in1:
        li = st.number_input("Limite Inferior (Li)", value=1.0, step=0.5)
    with c_in2:
        ls = st.number_input("Limite Superior (Ls)", value=2.0, step=0.5)
    with c_in3:
        fi = st.number_input("Frequência (Fi)", min_value=1, value=5, step=1)
    with c_in4:
        st.write("<div style='height:28px'></div>", unsafe_allow_html=True)
        if st.button("Adicionar"):
            if ls > li:
                st.session_state.dados.append({"li": float(li), "ls": float(ls), "fi": int(fi)})
                st.rerun()
            else:
                st.error("Erro: Limite superior deve ser maior que Limite inferior")

    if st.button("Limpar Tudo"):
        st.session_state.dados = []
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# CÁLCULOS E RESULTADOS
# =========================================================
if len(st.session_state.dados) > 0:
    df = pd.DataFrame(st.session_state.dados)
    df["classe"] = df.apply(lambda x: f"{x['li']:g} - {x['ls']:g}", axis=1)
    df["mi"] = (df["li"] + df["ls"]) / 2
    df["mi_fi"] = df["mi"] * df["fi"]
    n = df["fi"].sum()
    media = df["mi_fi"].sum() / n
    df["fac"] = df["fi"].cumsum()
    df["diff"] = df["mi"] - media
    df["diff2"] = df["diff"] ** 2
    df["fi_diff2"] = df["fi"] * df["diff2"]

    variancia = df["fi_diff2"].sum() / n
    desvio_padrao = math.sqrt(variancia)
    erro_padrao = desvio_padrao / math.sqrt(n)

    # Mediana
    pos_md = n / 2
    idx_md = df[df["fac"] >= pos_md].index[0]
    c_md = df.loc[idx_md]
    fac_ant = df.loc[idx_md - 1, "fac"] if idx_md > 0 else 0
    h = c_md["ls"] - c_md["li"]
    mediana = c_md["li"] + ((pos_md - fac_ant) / c_md["fi"]) * h

    # Moda (Czuber)
    idx_mo = df["fi"].idxmax()
    c_mo = df.loc[idx_mo]
    f1 = c_mo["fi"]
    f0 = df.loc[idx_mo - 1, "fi"] if idx_mo > 0 else 0
    f2 = df.loc[idx_mo + 1, "fi"] if idx_mo < len(df) - 1 else 0
    d1, d2 = (f1 - f0), (f1 - f2)
    moda = c_mo["li"] + (d1 / (d1 + d2)) * h if (d1 + d2) != 0 else c_mo["mi"]

    # Cards
    c1, c2, c3 = st.columns(3)
    with c1: card("Média Aritmética", format_num(media), "x̄ = Σ(mi·fi) / n", "blue")
    with c2: card("Mediana", format_num(mediana), "Md = Li + [(n/2 - Fac_ant)/fi]·h", "yellow")
    with c3: card("Moda (Czuber)", format_num(moda), "Mo = Li + [Δ1/(Δ1+Δ2)]·h", "green")

    c4, c5, c6 = st.columns(3)
    with c4: card("Variância", format_num(variancia), "σ² = Σ[fi·(mi-x̄)²] / n", "pink")
    with c5: card("Desvio Padrão", format_num(desvio_padrao), "σ = √σ²", "purple")
    with c6: card("Erro Padrão", format_num(erro_padrao), "EP = σ / √n", "pink")

    # Tabela Melhorada
    st.markdown("### ⚙️ Tabela de Cálculo Intermediário")

    view_df = pd.DataFrame({
        "CLASSE": df["classe"],
        "MI": df["mi"].apply(lambda x: f"{x:g}"),
        "FI": df["fi"],
        "MI × FI": df["mi_fi"].map(format_num),
        "FI (ACUM.)": df["fac"],
        "(MI - x̄)": df["diff"].map(format_num),
        "(MI - x̄)²": df["diff2"].map(format_num),
        "FI × (MI - x̄)²": df["fi_diff2"].map(format_num)
    })

    total_row = pd.DataFrame([{
        "CLASSE": "TOTAL", "MI": "-", "FI": int(n),
        "MI × FI": format_num(df["mi_fi"].sum()),
        "FI (ACUM.)": "-", "(MI - x̄)": "-", "(MI - x̄)²": "-",
        "FI × (MI - x̄)²": format_num(df["fi_diff2"].sum())
    }])

    final_table = pd.concat([view_df, total_row], ignore_index=True)

    # Renderiza sem índice e com estilo aplicado via CSS
    st.write(final_table.to_html(index=False, escape=False), unsafe_allow_html=True)

else:
    st.info("Adicione as classes acima para iniciar.")