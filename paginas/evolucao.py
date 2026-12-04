import streamlit as st

from src.analise import correlacao
from src.comum import fmt, obter_serie
from src.dados import INDICADORES_SERIE, SIGLAS

st.title("📈 Evolução 2010-2024")
st.caption("Série histórica coletada com Selenium na página dinâmica 'Por Indicador' do Painel Saneamento Brasil.")

serie = obter_serie()
if not serie:
    st.error("A série histórica ainda não foi coletada. Rode: python -m src.coleta_dinamica")
    st.stop()

c1, c2 = st.columns([1, 2])
c1.selectbox("Indicador", list(INDICADORES_SERIE), format_func=INDICADORES_SERIE.get, key="indicador_serie")
# a lista de UFs comparadas fica no session_state e continua lá quando o usuário troca de página
c2.multiselect("UFs para comparar (até 6)", SIGLAS, max_selections=6, key="ufs_comparadas")

indicador = st.session_state["indicador_serie"]
ufs = st.session_state["ufs_comparadas"]

if not ufs:
    st.info("Escolha pelo menos uma UF para ver a evolução.")
else:
    pontos = [p for p in serie if p["indicador"] == indicador and p["sigla"] in ufs and p["valor"] is not None]
    grafico = [{"ano": str(p["ano"]), "UF": p["sigla"], "valor": p["valor"]} for p in pontos]
    st.line_chart(grafico, x="ano", y="valor", color="UF", height=400)

    st.subheader("O que mudou de 2010 para 2024")
    colunas = st.columns(len(ufs))
    for coluna, sigla in zip(colunas, ufs):
        da_uf = {p["ano"]: p["valor"] for p in pontos if p["sigla"] == sigla}
        inicio, fim = da_uf.get(2010), da_uf.get(2024)
        if inicio is None or fim is None:
            coluna.metric(sigla, "sem dado")
            continue
        # para os três indicadores, cair é bom; por isso uso delta_color="inverse"
        coluna.metric(sigla, fmt(fim), delta=fmt(fim - inicio), delta_color="inverse")

    st.caption(
        "Os três indicadores são do tipo 'quanto menor, melhor'. Seta verde para baixo = melhora. "
        "Saltos muito grandes de um ano para o outro (Amapá e Piauí em 2024, por exemplo) podem refletir "
        "mudança na base de origem dos dados e não só obra nova; por isso olho a tendência, não um ano isolado."
    )

# ---------------------------------------------------------------- relação entre saneamento e saúde
st.divider()
st.subheader("Falta de saneamento e internações")
st.caption("Cada ponto é uma UF. Se os pontos sobem da esquerda para a direita, as UFs com menos saneamento "
           "também têm mais internações por doenças ligadas à água.")

EIXOS = {"POP_SEM_AG%": "Sem acesso à água (%)", "POP_SEM_ES%": "Sem coleta de esgoto (%)"}
anos = sorted({p["ano"] for p in serie})
por_ano_uf = {}
for p in serie:
    por_ano_uf.setdefault((p["ano"], p["sigla"]), {"regiao": p["regiao"]})[p["indicador"]] = p["valor"]


def pontos_do_ano(ano, eixo):
    return [{"UF": sigla, "região": d["regiao"], EIXOS[eixo]: d[eixo], "internações por 10 mil": d["INCIDE_VH"]}
            for (a, sigla), d in por_ano_uf.items()
            if a == ano and d.get(eixo) is not None and d.get("INCIDE_VH") is not None]


def correlacao_do_ano(ano, eixo):
    pontos_ano = pontos_do_ano(ano, eixo)
    return correlacao([p[EIXOS[eixo]] for p in pontos_ano], [p["internações por 10 mil"] for p in pontos_ano])


c1, c2 = st.columns([1, 2])
eixo = c1.radio("Comparar as internações com", list(EIXOS), format_func=EIXOS.get)
ano = c2.select_slider("Ano", anos, value=anos[-1])

g1, g2 = st.columns([2, 1])
g1.scatter_chart(pontos_do_ano(ano, eixo), x=EIXOS[eixo], y="internações por 10 mil", color="região", height=380)

por_ano = {a: correlacao_do_ano(a, eixo) for a in anos}
r_inicio, r_ano = por_ano[anos[0]], por_ano[ano]
g2.metric(f"Correlação em {ano}", fmt(r_ano, 2),
          delta=None if ano == anos[0] else f"{fmt(r_ano - r_inicio, 2)} desde {anos[0]}", delta_color="off",
          help="Vai de -1 a 1. Perto de 1: as duas coisas sobem juntas. Perto de 0: quase não há relação.")
g2.line_chart([{"ano": str(a), "correlação": r} for a, r in por_ano.items() if r is not None],
              x="ano", y="correlação", height=220)

r_penultimo, r_fim = por_ano[anos[-2]], por_ano[anos[-1]]
leitura = (f"A correlação era {fmt(r_inicio, 2)} em {anos[0]}, {fmt(r_penultimo, 2)} em {anos[-2]} "
           f"e {fmt(r_fim, 2)} em {anos[-1]}. ")
if r_penultimo is not None and r_fim is not None and r_penultimo - r_fim > 0.2:
    leitura += (f"A queda de {anos[-1]} pede cuidado: nesse ano a série tem saltos grandes de um ano para o outro "
                "(as internações do DF, que tem a melhor cobertura, triplicaram), o que pode ser mudança na base "
                "de dados e não só mudança real. ")
st.caption(leitura + "Correlação não prova causa: ela só mostra se os dois números sobem e descem juntos entre as UFs.")
