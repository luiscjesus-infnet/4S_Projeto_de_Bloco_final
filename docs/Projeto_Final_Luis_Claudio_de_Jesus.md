# Projeto de Bloco: Inteligência Artificial Aplicada - Entrega final

**Aluno:** Luis Claudio de Jesus  
**Projeto:** Painel ODS 6 - água e esgoto por UF  
**Repositório:** <https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final>  
**Painel online:** <https://painel-ods6-saneamento.streamlit.app>

**Declaração:** Usei um assistente de IA (Claude) como apoio na escrita e revisão do código e do texto e na criação de documentações; os testes, as medições e as decisões foram conferidos por mim.

---

## 1. Links

| O quê | Link |
|---|---|
| Repositório final (código, dados processados e documentação) | <https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final> |
| Painel online (Streamlit Community Cloud) | <https://painel-ods6-saneamento.streamlit.app> |
| Como rodar, problemas comuns e publicação online (README) | [README.md](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/README.md) |
| Project Charter | [docs/project_charter.md](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/project_charter.md) |
| Data Summary Report (com o dicionário de dados) | [docs/data_summary_report.md](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/data_summary_report.md) |
| Model Report | [docs/model_report.md](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/model_report.md) |
| Exit Report | [docs/exit_report.md](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/exit_report.md) |
| Este documento | [docs/Projeto_Final_Luis_Claudio_de_Jesus.md](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/Projeto_Final_Luis_Claudio_de_Jesus.md) |
| Documentação de cada etapa | [TP3](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/TP3_Luis_Claudio_de_Jesus.md), [TP4](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/TP4_Luis_Claudio_de_Jesus.md), [TP5](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/TP5_Luis_Claudio_de_Jesus.md) |
| Repositórios das etapas anteriores | [TP1](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco), [TP2](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_tp2), [TP3](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_tp3), [TP4](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_tp4), [TP5](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_tp5) |

O projeto é o mesmo desde o TP1. Para esta entrega criei um repositório novo, como fiz nas etapas anteriores: o primeiro commit é o estado em que o TP5 foi entregue, e os seguintes são os ajustes finais.

## 2. O problema e a resposta

O recurso para água e esgoto é limitado, e quem prepara o material para o gestor precisa responder: **em quais UFs o investimento deveria chegar primeiro, considerando a cobertura atual, a evolução desde 2010 e o impacto na saúde?**

- **ODS 6** (água potável e saneamento): metas 6.1, 6.2 e 6.3. **ODS 3**: meta 3.3, doenças transmitidas pela água.
- **ESG**:
  - **S** prioriza onde falta o serviço básico e onde a falta já aparece nas internações;
  - **G** dá um critério explícito, com pesos visíveis e números conferíveis, e acompanha a meta legal de 2033 (Lei 14.026/2020);
  - **E** porque esgoto sem coleta e sem tratamento vai para rios e solo.
- **Para quem**: o analista de uma ONG ou secretaria que leva ao gestor uma lista curta e justificada de prioridades.

**A resposta do painel**, com os dados reais coletados:

| Prioridade | UF | Índice | Principais motivos |
|---|---|---|---|
| 1º | Maranhão | 96,3 | pior taxa de internações do país (48,6 a cada 10 mil); 46,3% sem água; não chega a nenhuma meta de 2033 |
| 2º | Acre | 73,4 | pior parcela sem água (55,7%); o acesso à água piorou de 2010 a 2024 |
| 3º | Pará | 71,9 | 4,2 milhões de pessoas sem água, o maior número do país; 90,0% sem coleta de esgoto |
| 4º | Rondônia | 67,3 | 46,5% sem água e 89,4% sem esgoto |
| 5º | Amapá | 59,5 | pior parcela sem coleta de esgoto (90,7%) |

O que os dados mostraram além da ordem (detalhes no [Exit Report](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/exit_report.md)):

- no ritmo de 2010 a 2024, só 2 UFs chegam à meta de água no prazo e só 4 à de esgoto;
- o DF tem a melhor cobertura, mas é a única UF em que as internações subiram;
- as internações caíram muito mais rápido que a falta de saneamento, e a correlação entre as duas coisas, que era 0,62 em 2010, ficou em 0,54 em 2023. A queda para 0,18 em 2024 coincide com as internações do DF triplicando, então leio esse ano com cuidado;
- saneamento quase não aparece no noticiário coletado: das 40 notícias, nenhuma trata de água encanada ou esgoto.

## 3. O ciclo de ciência de dados (CRISP-DM e TDSP)

| Etapa do TDSP | Fase do CRISP-DM | O que fiz | Onde está |
|---|---|---|---|
| Business Understanding | 1. Entendimento do negócio | pergunta de negócio, público, ODS, KPIs, riscos | [Project Charter](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/project_charter.md) |
| Data Acquisition & Understanding | 2. Entendimento dos dados e 3. Preparação | API do IBGE; BeautifulSoup (indicadores de 27 UFs e notícias); Selenium (1.215 valores de 2010 a 2024); conversão de números, junção das UFs, marcação de saltos | [`src/`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/tree/main/src), [Data Summary Report](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/data_summary_report.md) |
| Modeling | 4. Modelagem e 5. Avaliação | tendência, meta de 2033, índice de prioridade, correlação; modelo de linguagem escolhido por benchmark; memória escolhida por avaliação com gabarito | [`src/analise.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/src/analise.py), [Model Report](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/model_report.md) |
| Deployment | 6. Implantação | painel Streamlit com 10 páginas, API FastAPI com 13 rotas, `iniciar.py` para subir tudo | [README](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/README.md) |
| Customer Acceptance | 5. Avaliação (negócio) | metas medidas, testes da API e da conversa, limites assumidos | [Exit Report](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/exit_report.md) |

## 4. Arquitetura e telas

| Camada | O que faz | Onde |
|---|---|---|
| 1. Coleta (roda à parte) | API do IBGE, BeautifulSoup (indicadores e notícias) e Selenium (série 2010-2024) gravam os arquivos | `src/coleta_*.py`, `src/ibge.py` |
| 2. Dados | CSV e JSON processados, que o painel e a API leem | `data/processed/` |
| 3. Análise | tendência, meta de 2033, índice de prioridade e correlação, em Python | `src/analise.py` |
| 4. Fatos | os números calculados escritos em frases curtas para o modelo | `src/fatos.py` |
| 5. IA | Qwen2.5-1.5B na própria máquina, ou serviço externo configurado no `.env`; memória da conversa e conferência dos números | `src/assistente.py`, `src/memoria.py`, `src/motor_llm.py`, `src/motor_api.py` |
| 6. Apresentação | painel Streamlit (10 páginas) e API FastAPI (13 rotas) | `app.py`, `paginas/`, `api/` |

O painel e a API nunca raspam nada na hora, e o modelo de linguagem nunca recebe dado cru: o Python faz as contas e entrega os fatos prontos.

**Início:** a resposta curta e as etapas do projeto com os números reais.

![Início](img/final_inicio.png)

**Assistente com memória:** à direita, o que ele está lembrando e o tamanho de cada pedido. Embaixo de cada resposta, o tempo, os tokens e "o que o modelo leu".

![Assistente](img/final_assistente.png)

**Evolução:** a relação entre falta de saneamento e internações, ano a ano.

![Correlação](img/final_correlacao.png)

**Notícias:** a nuvem de palavras e os termos mais frequentes das notícias coletadas.

![Nuvem de palavras](img/final_nuvem_palavras.png)

## 5. Metas e indicadores de sucesso

| Meta | Resultado |
|---|---|
| Cobrir as 27 UFs com água, esgoto e saúde do ano mais recente | 27 de 27 (2024) |
| Série 2010-2024 de pelo menos 3 indicadores para todas as UFs | 1.215 de 1.215 valores |
| Chegar ao ranking de prioridade em até 2 cliques | 1 clique |
| Dados disponíveis para outro sistema sem raspagem | 13 rotas, todas com response model |
| Assistente acertar pelo menos 8 de 10 perguntas encadeadas | 8 de 10 com o modelo local |
| Pedido ao modelo não crescer com a conversa | 907 → 1.094 tokens da 1ª à 10ª pergunta |
| Resposta em até 30 s numa máquina comum, só CPU | mediana de 11,6 s |
| Toda notícia com tema e resumo automáticos | 40 de 40 |

## 6. Onde está cada item avaliado

| Item | Onde está |
|---|---|
| Dados de APIs e scraping gerando insights de ESG e ODS | índice, metas de 2033 e correlação a partir do IBGE, BeautifulSoup e Selenium; notícias com IA; seção 2 deste documento e [Exit Report](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/exit_report.md) |
| Ciclo completo: coleta, processamento, análise e apresentação | seção 3; página Início, "Do dado à decisão" |
| Como a solução resolve o problema, com impacto em ESG e ODS | seção 2; [Exit Report](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/exit_report.md), itens 2 e 7 |
| Metas realistas e métricas mensuráveis | seção 5; [Project Charter](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/project_charter.md), "Metas e indicadores" |
| Ambiente com Git, documentado, prevendo problemas de deploy | [README](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/README.md): "Como rodar", "Problemas comuns" e "Publicação online"; `.gitignore`; requirements separados para painel, coleta e modelo |
| Visualizações dinâmicas e interativas (nuvem de palavras, gráficos estatísticos) | [`paginas/noticias.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/paginas/noticias.py) (nuvem e frequência de termos); [`paginas/evolucao.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/paginas/evolucao.py) (dispersão por região e correlação ano a ano); [`paginas/prioridades.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/paginas/prioridades.py) (índice com pesos ajustáveis) |
| Cache e estado de sessão | [`src/comum.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/src/comum.py) (`st.cache_data`, `st.cache_resource`, filtros que persistem entre páginas); conversa do assistente no `st.session_state` |
| Upload e download de arquivos | [`paginas/arquivos.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/paginas/arquivos.py) com validação em [`src/validacao.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/src/validacao.py); downloads em Panorama e Prioridades |
| Menu de navegação com várias páginas | [`app.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/app.py): `st.navigation` em 3 grupos (Painel, Inteligência artificial, Dados) |
| API FastAPI documentada e compatível com o painel | [`api/`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/tree/main/api); 13 rotas com `/docs` automático; tabela de rotas no README; o painel consome a API por [`src/cliente_api.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/src/cliente_api.py) |
| Coleta ética de páginas dinâmicas com BeautifulSoup e Selenium | [`src/coleta_dinamica.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/src/coleta_dinamica.py) (Selenium), [`src/coleta_painel.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/src/coleta_painel.py) e [`src/coleta_noticias.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/src/coleta_noticias.py) (BeautifulSoup); `robots.txt` respeitado, 10 s entre páginas, User-Agent identificado, conteúdo Creative Commons com link de origem |
| Integração local do modelo (ambiente, bibliotecas, hardware) | [Model Report](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/model_report.md), item 4; [TP4](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/TP4_Luis_Claudio_de_Jesus.md), item 2 |
| Response Models | [`api/modelos.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/api/modelos.py); todas as rotas declaram `response_model` |
| Tratamento de erros com exceções HTTP | [`api/erros.py`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/api/erros.py) (422, 404, 503 com `Retry-After`, 504); roteiro de testes com 33 de 33 chamadas corretas |
| Justificativa da escolha do modelo de linguagem | [Model Report](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/model_report.md), item 3: desempenho, custo computacional e acessibilidade medidos com 4 modelos |
| Uso eficiente do LLM, alinhado ao objetivo | assistente com memória "janela + notas" e fatos prontos (8 de 10 contra 0 de 10 com a tabela crua); notícias processadas em lote; modelo local por padrão e serviço externo opcional |
| Dashboard com visualizações claras | seção 4; 10 páginas, cada uma com uma análise |
| Artefatos do TDSP completos e atualizados | Project Charter, Data Summary Report, Model Report e Exit Report em [`docs/`](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/tree/main/docs) |
| Simplicidade e fluidez no uso | resposta já na página inicial; padrões que funcionam sem configurar; opções avançadas escondidas; `python iniciar.py` sobe tudo; o campo do assistente trava enquanto o modelo responde; sem a API, as páginas de IA explicam o que falta e as outras seguem funcionando |

## 7. Escolha do modelo de linguagem, em resumo

Testei 4 modelos que rodam na própria máquina, com um banco de 48 textos rotulados à mão, medindo acerto, tempo, memória e acesso. Escolhi o **Qwen2.5-1.5B-Instruct**:

- **desempenho**: 41 de 48 temas e 36 de 48 sentimentos;
- **custo**: cerca de 7 GB de RAM, só CPU;
- **acessibilidade**: licença Apache 2.0 e download sem conta.

O modelo de 3B acertou só 2 temas a mais, usando o dobro de memória e de tempo, e tem licença de uso não comercial. O que mais fez diferença não foi o tamanho do modelo, e sim o pedido: com a definição de cada categoria, o acerto de tema foi de 15 para 41. Tudo está no [Model Report](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/docs/model_report.md).

## 8. Como rodar

```
git clone https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final.git
cd 4S_Projeto_de_Bloco_final
python -m venv venv
venv\Scripts\activate                  # no Linux/macOS: source venv/bin/activate
pip install -r requirements-coleta.txt -r requirements-llm.txt
python iniciar.py
```

O `iniciar.py` baixa o modelo na primeira vez (~3 GB), sobe a API e o painel juntos e abre o navegador. Os pesos do modelo não estão no GitHub, por causa do tamanho, mas o script baixa sozinho. O serviço externo de IA é opcional e usa a chave de quem roda, num `.env` que não vai para o Git. A forma manual, os requisitos e as soluções para os problemas mais comuns estão no [README](https://github.com/luiscjesus-infnet/4S_Projeto_de_Bloco_final/blob/main/README.md).

**Online:** o painel está publicado no Streamlit Community Cloud, em <https://painel-ods6-saneamento.streamlit.app>. As páginas de dados funcionam lá. O assistente e a análise de texto precisam da API e do modelo de ~3 GB, que não cabem no limite de memória do plano gratuito, por isso ficam para a execução local.

## 9. Limitações

- O modelo pequeno erra 2 das 10 perguntas da conversa de teste e às vezes troca um número verdadeiro de lugar. Por isso cada resposta mostra o que o modelo leu e avisa número sem origem.
- O índice ordena necessidade, não viabilidade: não considera custo de obra nem capacidade de execução.
- A projeção da meta é linear e serve para comparar UFs, não para prever o ano exato.
- O projeto trabalha no nível estadual. O passo seguinte natural é descer para municípios.

## Fontes consultadas

- Dados: Painel Saneamento Brasil (Instituto Trata Brasil), API de serviços de dados do IBGE e Agência Brasil (Creative Commons)
- Lei 14.026/2020 (Marco Legal do Saneamento), metas de 2033
- Documentação do Streamlit, do FastAPI, do Pydantic, do HuggingFace Transformers e do Selenium
- Qwen2.5-1.5B-Instruct (HuggingFace, licença Apache 2.0)
- Microsoft Team Data Science Process (TDSP) e CRISP-DM
