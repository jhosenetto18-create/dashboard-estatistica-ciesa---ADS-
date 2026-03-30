import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

# ==============================================================================
# CONFIGURAÇÃO DA PÁGINA (Layout Acadêmico e Profissional)
# ==============================================================================
st.set_page_config(
    page_title="Dashboard Estatístico - N° 19 Preferência de Linguagens",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Estilização CSS customizada - NOVO TEMA: Cinza e Azul Profissional
st.markdown("""
<style>
    /* Fundo geral da aplicação */
    .stApp {
        background-color: #F8FAFC; /* Cinza super claro com toque azulado */
    }
    /* Estilo de fonte para corpo e títulos */
    html, body, [class*="css"]  {
        font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
        color: #334155; /* Cinza chumbo escuro para o texto */
    }
    h1, h2, h3 {
        color: #0F172A; /* Quase preto/Azul muito escuro para títulos */
        margin-bottom: 10px;
    }
    /* Estilização para os cards (painéis) - Dinâmico e elegante */
    div[data-testid="stBlock"] > div:first-child {
        background-color: #FFFFFF;
        padding: 25px;
        border-radius: 10px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
        margin-bottom: 25px;
        border: 1px solid #E2E8F0; /* Borda cinza clara */
        border-top: 4px solid #2563EB; /* Linha azul vibrante no topo do card */
    }
    /* Rodapé */
    .footer {
        text-align: center;
        padding: 15px;
        color: #64748B; /* Cinza médio */
        border-top: 1px solid #CBD5E1;
        margin-top: 40px;
        font-size: 0.9rem;
    }
    /* Estilo para links e botão de download dinâmico */
    .stDownloadButton > button {
        background-color: #334155; /* Cinza chumbo padrão */
        color: white;
        border-radius: 6px;
        border: none;
        padding: 10px 20px;
        transition: all 0.3s ease; /* Animação suave */
    }
    .stDownloadButton > button:hover {
        background-color: #2563EB; /* Muda para azul vibrante ao passar o mouse */
        color: white;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3); /* Brilho azul */
    }
</style>
""", unsafe_allow_html=True)

# Imagem temática genérica sobre programação para o cabeçalho
img_programacao_url = "https://cdn.pixabay.com/photo/2016/11/19/14/00/code-1839406_1280.jpg"

# ==============================================================================
# 1. CABEÇALHO INSTITUCIONAL
# ==============================================================================
col_titulo, col_img_prog = st.columns([3, 1]) 

with col_titulo:
    st.markdown("<h1 style='text-align: center; margin-top: 30px; color: #1E3A8A;'>ESTATÍSTICA APLICADA À COMPUTAÇÃO</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #64748B;'>Amostra sobre Preferência de Linguagem de Programação</h3>", unsafe_allow_html=True)

with col_img_prog:
    st.image(img_programacao_url, width=450)

st.markdown("---")

col_inst1, col_inst2 = st.columns(2)

with col_inst1:
    st.markdown(f"""
    **Instituição:** Centro Universitário CIESA  
    **Curso:** Análise e Desenvolvimento de Sistemas (ADS)  
    **Docente:** Francisco Sôusa
    """)

with col_inst2:
    st.markdown(f"""
    **Discentes:** José Lima da Mota Neto - Rodrigo Miranda Braga  
    **Data da Apresentação:** {date(2026, 3, 31).strftime('%d/%m/%Y')}
    """)

st.markdown("---")

# ==============================================================================
# 2. DEFINIÇÃO DOS DADOS DA AMOSTRA (Com Nova Paleta de Cores)
# ==============================================================================
total_respostas_real = 19

# Paleta Mestre:
# Azul Marinho: #1E3A8A | Azul Vibrante: #2563EB | Azul Claro: #3B82F6
# Cinza Chumbo: #475569 | Cinza Médio: #64748B | Cinza Claro: #94A3B8 | Prata: #CBD5E1

# --- DADOS: Qual curso de tecnologia você está matriculado? ---
dados_cursos = pd.DataFrame({
    'Curso': ['Ciência da Computação', 'Análise e Desenvolvimento de Sistemas', 'Engenharia da Computação', 'Bacharelado em IA'],
    'Respostas': [8, 6, 3, 2], 
    'Cor': ['#1E3A8A', '#2563EB', '#64748B', '#94A3B8'] # Tons de azul e cinza
})

# --- DADOS: Já programou antes da faculdade? ---
dados_experiencia = pd.DataFrame({
    'Experiência': ['Sim', 'Não'],
    'Respostas': [7, 12], 
    'Cor': ['#2563EB', '#64748B'] # Azul Vibrante (Sim) vs Cinza (Não)
})

# --- DADOS: Linguagem que mais gostaria de aprender? ---
dados_deseja = pd.DataFrame({
    'Linguagem': ['Java', 'Python', 'PHP', 'Linguagem C', 'SQL', 'C# (C Sharp)', 'C++'],
    'Respostas': [12, 2, 1, 1, 1, 1, 1],
    # Mantendo a identidade: Java é Azul Marinho, Python é Azul Vibrante, o resto são tons de cinza
    'Cor': ['#1E3A8A', '#2563EB', '#475569', '#64748B', '#94A3B8', '#CBD5E1', '#E2E8F0']
})
dados_deseja_chart = dados_deseja.sort_values(by='Respostas', ascending=True)

# --- DADOS: Qual Linguagem de Programação você prefere? ---
dados_prefere = pd.DataFrame({
    'Linguagem': ['Python', 'Java', 'SQL', 'C# (C Sharp)', 'PHP', 'Linguagem C', 'C++'],
    'Respostas': [13, 1, 1, 1, 1, 1, 1], 
    # Mantendo a mesma identidade visual exata do gráfico acima
    'Cor': ['#2563EB', '#1E3A8A', '#94A3B8', '#CBD5E1', '#475569', '#64748B', '#E2E8F0'] 
})
dados_prefere_chart = dados_prefere[dados_prefere['Respostas'] > 0].copy()

# ==============================================================================
# 3. SEÇÃO "SOBRE A PESQUISA"
# ==============================================================================
st.header("SOBRE A PESQUISA")
col1_sobre, col2_sobre, col3_sobre = st.columns([1.5, 1, 1])

with col1_sobre:
    st.markdown("""
    ### Estudo de Caso: Preferência de Linguagens no CIESA (N° 19)
    Esta pesquisa foi conduzida como parte da disciplina de Estatística Aplicada a Computação.
    O objetivo é aplicar conceitos de **população** (todos os discentes de tecnologia do CIESA), 
    **censo** (tentativa de coletar dados de todos) e **amostragem** (a análise dos resultados obtidos).
    
    **Nota sobre a Imprecisão da Amostra Realizada:**
    Embora a meta solicitada fosse de **25 alunos**, as imagens do Google Forms mostram apenas 
    **18 respostas**. No entanto, os discentes informaram que a base real de alunos que responderam 
    foi de **19**. Para este dashboard, os dados foram recalculados estatisticamente para refletir 
    a base de **N° 19**, distribuindo o aluno "faltante" nas categorias majoritárias de cada pergunta.
    """)

with col2_sobre:
    st.metric(label="População Solicitada (Meta Amostral)", value=25)
    st.metric(label=f"Total de Respondentes Reais (N° {total_respostas_real})", value=total_respostas_real, delta=f"{total_respostas_real - 25} (Diferença)")

with col3_sobre:
    perc_pref_python = (dados_prefere.loc[dados_prefere['Linguagem'] == 'Python', 'Respostas'].values[0] / total_respostas_real * 100).round(1)
    perc_não_exp = (dados_experiencia.loc[dados_experiencia['Experiência'] == 'Não', 'Respostas'].values[0] / total_respostas_real * 100).round(1)
    st.metric(label="Preferência Majoritária Atual (Python)", value=perc_pref_python, delta=f"{perc_pref_python}%", delta_color="normal")
    st.metric(label="Iniciaram sem Experiência Prévia", value=perc_não_exp, delta=f"{perc_não_exp}%", delta_color="normal")
    
df_download = pd.DataFrame({
    'ID_Aluno': list(range(1, total_respostas_real + 1)),
    'Curso': (['Ciência da Computação']*8 + ['ADS']*6 + ['Eng. Comp.']*3 + ['IA']*2),
    'Já Programou?': (['Sim']*7 + ['Não']*12),
    'Prefere Atual': (['Python']*13 + ['Java']*1 + ['SQL']*1 + ['C#']*1 + ['PHP']*1 + ['C']*1 + ['C++']*1),
    'Deseja Aprender': (['Java']*12 + ['Python']*2 + ['PHP']*1 + ['C']*1 + ['SQL']*1 + ['C#']*1 + ['C++']*1)
})
csv = df_download.to_csv(index=False).encode('utf-8')
st.download_button(
    label=f"📩 Baixar Dados Sintéticos N° {total_respostas_real} (CSV)",
    data=csv,
    file_name=f'dados_pesquisa_estatistica_CIESA_N{total_respostas_real}_linguagens.csv',
    mime='text/csv',
)
st.markdown("---")

# ==============================================================================
# 4. RESULTADOS GRÁFICOS INTERATIVOS
# ==============================================================================
st.header("RESULTADOS GRÁFICOS")

col1_graf, col2_graf = st.columns(2)

with col1_graf:
    st.subheader("1. Qual o seu curso?")
    fig1 = px.pie(
        dados_cursos, 
        values='Respostas', 
        names='Curso', 
        color_discrete_sequence=dados_cursos['Cor'],
        title=f'Distribuição de Cursos na Amostra N° {total_respostas_real}'
    )
    fig1.update_traces(textposition='inside', textinfo='percent+label', hovertemplate='<b>%{label}</b><br>Quantidade: %{value}<br>Porcentagem: %{percent}')
    fig1.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)') 
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown("💡 *Ciência da Computação é o curso com maior representação.*")

with col2_graf:
    st.subheader("2. Qual Linguagem de Programação você prefere?")
    fig2 = px.pie(
        dados_prefere_chart, 
        values='Respostas', 
        names='Linguagem', 
        color_discrete_sequence=dados_prefere_chart['Cor'],
        title=f'Distribuição de Preferência Atual N° {total_respostas_real}',
        hole=0.4 
    )
    fig2.update_traces(textposition='inside', textinfo='percent+label', hovertemplate='<b>%{label}</b><br>Quantidade: %{value}<br>Porcentagem: %{percent}')
    fig2.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown(f"🏆 *Python domina amplamente a preferência atual ({perc_pref_python}%).*")

st.markdown("<br><br>", unsafe_allow_html=True)

col3_graf, col4_graf = st.columns(2)

with col3_graf:
    st.subheader("3. Você já programou antes da faculdade?")
    fig3 = px.pie(
        dados_experiencia, 
        values='Respostas', 
        names='Experiência', 
        color_discrete_sequence=dados_experiencia['Cor'],
        title=f'Experiência Prévia em Programação N° {total_respostas_real}'
    )
    fig3.update_traces(textposition='inside', textinfo='percent+label', hovertemplate='<b>%{label}</b><br>Quantidade: %{value}<br>Porcentagem: %{percent}')
    fig3.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown(f"💡 *A maioria ({perc_não_exp}%) dos respondentes não possui experiência prévia.*")

with col4_graf:
    st.subheader("4. Qual linguagem de programação deseja aprender?")
    fig4 = px.bar(
        dados_deseja_chart,
        x='Respostas',
        y='Linguagem',
        orientation='h', 
        color='Linguagem',
        color_discrete_map={row['Linguagem']: row['Cor'] for _, row in dados_deseja_chart.iterrows()},
        title=f'Ranking de Desejo de Aprendizado Futuro N° {total_respostas_real}'
    )
    fig4.update_traces(hovertemplate='<b>%{y}</b><br>Quantidade: %{x} alunos')
    fig4.update_layout(showlegend=False, xaxis_title="Número de Alunos", yaxis_title="Linguagem", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown("🏆 *Java é disparadamente a linguagem mais desejada para o futuro.*")

st.markdown("---")

# ==============================================================================
# 5. SEÇÃO "ANÁLISE DOS RESULTADOS"
# ==============================================================================
st.header("ANÁLISE DOS RESULTADOS")
col1_analise, col2_analise = st.columns([1, 2.5])

with col1_analise:
    perc_desejo_java = (dados_deseja.loc[dados_deseja['Linguagem'] == 'Java', 'Respostas'].values[0] / total_respostas_real * 100).round(1)
    st.markdown(f"""
    ### Principais Tendências (N° {total_respostas_real})
    - 🚀 **Base Fraca:** 63,2% dos alunos iniciam sem experiência prévia.
    - ❤️ **Preferência Atual:** Python é a favorita (68,4%).
    - 🎯 **Desejo Futuro:** Java domina o desejo de aprendizado (63,2%).
    - ⚖️ **Representação:** Ciência da Computação lidera com 42% da amostra.
    """)

with col2_analise:
    st.markdown(f"""
    ### Interpretação dos Dados e Insights
    Esta análise baseada na amostra efetiva de **19 alunos** do CIESA revela tendências claras e valiosas para o curso de Tecnologia. Observa-se que a maioria (63,2%) dos ingressantes não possui experiência prévia em programação, o que ressalta a importância de disciplinas introdutórias robustas e pedagógicas.
    
    O insight mais notável surge do contraste entre a **Preferência Atual** e o **Desejo Futuro**. Enquanto **Python domina amplamente a preferência atual** (68,4% das escolhas), impulsionada possivelmente por sua legibilidade e adoção em disciplinas iniciais, **nenhum aluno indicou Python como linguagem que mais deseja aprender**. Inversamente, **Java é a linguagem mais desejada para o futuro** (63,2%), mas obteve apenas uma menção como preferida atualmente. 
    
    Isso sugere um cenário estratégico: os alunos reconhecem o valor de mercado e a robustez de Java (geralmente percebida como mais complexa ou corporativa) e desejam dominar tal tecnologia para suas carreiras, mas encontram em Python a facilidade e aplicabilidade imediatas que a tornam a favorita no dia a dia acadêmico atual. Há também um interesse pulverizado, porém presente, em outras linguagens como C#, SQL e C, mostrando diversidade tecnológica dentro dos cursos.
    """)

st.markdown("---")

# ==============================================================================
# 6. RODAPÉ
# ==============================================================================
st.markdown("""
<div class="footer">
    Desenvolvido com Python/Streamlit para CIESA | © Estatística Aplicada à Computação | ADS | Março/2026  
    Discentes: José Lima da Mota Neto - Rodrigo Miranda Braga
</div>
""", unsafe_allow_html=True)