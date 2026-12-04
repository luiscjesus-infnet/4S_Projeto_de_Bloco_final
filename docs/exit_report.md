# Exit Report - Painel ODS 6

**Autor:** Luis Claudio de Jesus · Projeto de Bloco: IA Aplicada (INFNET) · dezembro de 2026

Relatório de encerramento do projeto: o que foi entregue, o que os dados responderam, se as metas foram atingidas e o que fica para depois. O planejamento está no [Project Charter](project_charter.md), os dados no [Data Summary Report](data_summary_report.md) e as decisões de modelagem no [Model Report](model_report.md).

## 1. O que foi entregue

| Entrega | Para quem | Onde |
|---|---|---|
| **Painel Streamlit** com 10 páginas: Início, Prioridades, Panorama, Evolução, Notícias, Assistente, Análise de texto, Como a IA funciona, API do projeto, Enviar e baixar arquivos | analista de ONG ou secretaria | `app.py` e `paginas/`; online em [https://painel-ods6-saneamento.streamlit.app](https://painel-ods6-saneamento.streamlit.app) (as páginas de dados) e completo na máquina local |
| **Assistente com memória da conversa** | analista que quer perguntar em vez de procurar na tabela | página "Assistente do painel" e `POST /conversar` |
| **API FastAPI** com 13 rotas documentadas em `/docs` | outro sistema (de uma secretaria, por exemplo) | `api/` |
| **Coletas** pela API do IBGE, com BeautifulSoup e com Selenium | quem for atualizar os dados | `src/coleta_*.py`, `src/ibge.py` |
| **Script para subir tudo** com um comando (`python iniciar.py`) | quem for rodar o projeto | `iniciar.py` |
| Documentação do TDSP | quem for avaliar ou continuar o projeto | `docs/` |

## 2. A pergunta de negócio e a resposta

**Pergunta:** em quais UFs o investimento em água e esgoto deveria chegar primeiro, considerando a cobertura atual, a evolução desde 2010 e o impacto na saúde?

| Prioridade | UF | Índice | Por quê (calculado no Python) |
|---|---|---|---|
| 1º | **Maranhão** | 96,3 | 1º pior do país em internações por doenças de veiculação hídrica (48,6 a cada 10 mil hab.); 4º pior em água (46,3% sem); 5º pior em esgoto (86,9% sem); não chega a nenhuma das metas de 2033 no ritmo atual |
| 2º | **Acre** | 73,4 | 1º pior em água (55,7% sem); 4º pior em esgoto (89,0%); o acesso à água piorou de 2010 a 2024; não chega a nenhuma das metas |
| 3º | **Pará** | 71,9 | 2º pior em água (48,4%, que são 4,2 milhões de pessoas, o maior número do país) e em esgoto (90,0%); não chega à meta de esgoto |
| 4º | Rondônia | 67,3 | 3º pior em água (46,5%) e em esgoto (89,4%); não chega à meta de esgoto |
| 5º | Amapá | 59,5 | 1º pior em esgoto (90,7%); 5º pior em internações (23,9) |

O resultado se mantém quando mudo os pesos: o Maranhão fica entre os 5 primeiros nos 4 cenários que testei e o Acre em 3.

## 3. O que os dados mostraram

- **A meta de 2033 está longe para quase todos.** No ritmo de 2010 a 2024, só 2 UFs chegam à meta de água no prazo (Piauí e Sergipe) e só 4 à de esgoto (DF e São Paulo já cumprem; Roraima e Paraná chegam em 2031 e 2032). Cinco UFs (AC, AL, CE, MA, RN) não chegam a nenhuma das duas.
- **O Acre é o único estado em que nenhum dos dois indicadores melhorou.**
- **O DF tem a melhor cobertura do país, mas é a única UF em que as internações subiram** desde 2010 (de 10,6 para 35,5 a cada 10 mil). Uma hipótese é o atendimento, nos hospitais de Brasília, de pessoas de outros estados. Isso não está nos dados e precisaria ser investigado.
- **A saúde melhorou mais rápido que a cobertura**: na média das UFs, as internações caíram de 42,0 para 17,0 a cada 10 mil, enquanto a parcela sem esgoto só foi de 73,0% para 58,4%.
- **A ligação entre falta de saneamento e internações enfraqueceu.** A correlação entre as UFs foi de 0,62 (água) e 0,57 (esgoto) em 2010 para 0,54 e 0,34 em 2023, e despencou em 2024 (0,18 e -0,06). A queda de 2024 deve ser lida com cuidado: nesse ano as internações do DF triplicaram, e sem o DF a correlação com a água fica em 0,31. Mesmo assim, a falta de saneamento sozinha explica cada vez menos a diferença de internações entre os estados. Por isso o índice olha cobertura, ritmo e saúde juntos.
- **Percentual e número absoluto apontam para lugares diferentes**: o Norte tem a pior parcela sem água (33,8% na média das UFs), mas o Nordeste tem o dobro de pessoas sem água (14,8 milhões contra 7,0 milhões).
- **Saneamento quase não aparece no noticiário coletado**: das 40 notícias de meio ambiente e saúde (outubro e novembro de 2026), nenhuma trata de água encanada ou esgoto. Para uma ONG, isso também é um dado: o tema precisa ser pautado.

## 4. Metas e indicadores: resultado

| Meta | Resultado |
|---|---|
| Cobrir as 27 UFs com água, esgoto e saúde do ano mais recente | 27 de 27 (2024) ✅ |
| Série 2010-2024 de pelo menos 3 indicadores para todas as UFs | 1.215 de 1.215 valores ✅ |
| Chegar ao ranking de prioridade em até 2 cliques | 1 clique ✅ |
| Disponibilizar os dados para outro sistema sem raspagem | 13 rotas, todas com response model ✅ |
| Resumo de prioridades legível em menos de 1 minuto | 3 UFs com até 3 motivos na página inicial; respostas do assistente com até 3 frases ✅ |
| Assistente acertar pelo menos 8 de 10 perguntas encadeadas | 8 de 10 com o modelo local ✅ |
| Tamanho do pedido ao modelo não crescer com a conversa | 907 → 1.094 tokens da 1ª à 10ª pergunta ✅ |
| Resposta em até 30 s numa máquina comum, só CPU | mediana de 11,6 s ✅ |
| Toda notícia com tema e resumo automáticos | 40 de 40 ✅ |

## 5. Testes de aceite

| Teste | Resultado |
|---|---|
| Roteiro da API (`python -m src.testar_api`): rotas de dados, entradas inválidas, modelo ocupado, conversa de 3 perguntas, serviço externo sem configuração | 33 de 33 chamadas com o código esperado (03/12/2026) |
| Conversa de teste com gabarito (`python -m src.avaliar_memoria`) | 8 de 10 com janela + notas; 0 de 10 com a tabela crua |
| Benchmark do modelo (48 textos rotulados) | 41 de 48 temas e 36 de 48 sentimentos |
| Todas as 10 páginas do painel abertas com e sem a API no ar | sem erro; sem a API, as páginas de IA explicam como subir e as outras funcionam |
| Assistente com pergunta em andamento | o campo de pergunta e o botão "Nova conversa" ficam travados até a resposta chegar |
| Números das respostas conferidos com os dados que o modelo leu | número sem origem vira aviso na tela |

## 6. Como usar

- **Online**: o painel publicado no Streamlit Cloud (https://painel-ods6-saneamento.streamlit.app) mostra as páginas de dados (Início, Prioridades, Panorama, Evolução, Notícias, Como a IA funciona, arquivos). O assistente e a análise de texto precisam da API e do modelo, que não cabem no plano gratuito.
- **Na máquina**: `python iniciar.py`. Na primeira vez ele baixa o modelo (~3 GB); depois sobe a API e o painel juntos e abre o navegador. O passo a passo e os problemas comuns estão no `README.md`.
- **Por outro sistema**: a API em `http://127.0.0.1:8000/docs`.

## 7. Ligação com os ODS e com ESG

| Referência | Como a solução se liga |
|---|---|
| ODS 6.1 (água potável para todos) | parcela sem água, pessoas sem água, meta de 99% |
| ODS 6.2 (esgotamento sanitário) | parcela sem coleta de esgoto, meta de 90% |
| ODS 6.3 (tratamento de efluentes) | esgoto tratado em relação à água consumida |
| ODS 3.3 (doenças transmitidas pela água) | internações e óbitos por doenças de veiculação hídrica; componente "saúde" do índice; correlação com a falta de saneamento |
| **S** de ESG | prioriza onde falta o serviço básico e onde a falta já aparece nas internações |
| **G** de ESG | critério explícito, pesos visíveis e números conferíveis; acompanha a meta legal de 2033; ajuda a prestar contas de por que um estado veio antes do outro |
| **E** de ESG | esgoto sem coleta e sem tratamento vai para rios e solo; o indicador de esgoto tratado entra na ficha de cada UF |

## 8. Limitações e próximos passos

- **Modelo pequeno**: erra 2 das 10 perguntas da conversa de teste e às vezes troca um número verdadeiro de lugar. Com GPU ou com o serviço externo configurado, dá para usar um modelo maior com o mesmo código.
- **Avaliação com poucos exemplos**: 10 perguntas e 48 textos mostram diferenças, mas não são estatística. O próximo passo é ter mais conversas e um conjunto separado só para conferência.
- **O índice ordena necessidade, não viabilidade**: não considera custo da obra, capacidade de execução nem investimento já contratado.
- **Projeção linear**: serve para comparar UFs, não para prever o ano exato.
- **Nível estadual**: o passo natural seguinte é descer para municípios, onde a decisão de obra acontece.
- **Online só com os dados**: publicar o assistente exigiria um servidor com mais memória ou usar apenas o serviço externo de IA.

## 9. Como o projeto evoluiu

| Etapa | O que entrou |
|---|---|
| TP1 | problema, ODS 6, Charter inicial, primeiro painel com amostra do IBGE |
| TP2 | interatividade, scraping de manchetes com BeautifulSoup, cache, upload e download |
| TP3 | várias páginas, série 2010-2024 com Selenium, API FastAPI, Charter e Data Summary revisados, plano de uso de LLM |
| TP4 | modelo de linguagem local escolhido por benchmark; tema, sentimento e resumo; response models e tratamento de erros |
| TP5 | índice de prioridade e metas de 2033; assistente com memória; notícias com IA em lote; painel final |
| Final | Model Report e Exit Report; script para subir tudo com um comando; campo do assistente travado durante a resposta; nuvem de palavras; correlação entre saneamento e internações; painel publicado |
