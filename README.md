# Painel ODS 6 - água e esgoto por UF

Projeto de Bloco: Inteligência Artificial Aplicada (INFNET) - versão final
Autor: Luis Claudio de Jesus

**Pergunta que o projeto responde:** em quais UFs o investimento em água e esgoto deveria chegar primeiro, considerando a cobertura atual, a evolução desde 2010 e o impacto na saúde?

- **Coleta**: API do IBGE, BeautifulSoup (páginas estáticas) e Selenium (página dinâmica)
- **Análise** em Python: tendência 2010-2024, ano projetado para a meta do Marco Legal do Saneamento (2033), índice de prioridade por UF e correlação entre falta de saneamento e internações
- **IA**: assistente com **memória da conversa** e tema, sentimento e resumo das notícias, com o modelo **Qwen2.5-1.5B-Instruct rodando na própria máquina**. O assistente também pode usar um serviço externo compatível com a OpenAI (chave no `.env`)
- **Apresentação**: painel Streamlit com 10 páginas e API FastAPI com 13 rotas

**Painel online:** <https://painel-ods6-saneamento.streamlit.app> (as páginas de dados; o assistente e a análise de texto rodam na máquina local, ver "Publicação online").

Nesta versão final: script `iniciar.py` para subir a API e o painel com um comando, campo do assistente travado enquanto o modelo responde, nuvem de palavras nas notícias e correlação entre saneamento e internações na página Evolução.

## Documentação

| Documento | Conteúdo |
|---|---|
| [Documento final](docs/Projeto_Final_Luis_Claudio_de_Jesus.md) | visão geral do projeto, links e onde está cada item |
| [Project Charter](docs/project_charter.md) | problema, ODS, ESG, metas, riscos, etapas do TDSP e do CRISP-DM |
| [Data Summary Report](docs/data_summary_report.md) | fontes, integração dos dados e dicionário de dados |
| [Model Report](docs/model_report.md) | índice de prioridade, correlação, escolha do modelo de linguagem, prompt e memória |
| [Exit Report](docs/exit_report.md) | resultado, insights, metas atingidas, testes e próximos passos |
| [TP3](docs/TP3_Luis_Claudio_de_Jesus.md), [TP4](docs/TP4_Luis_Claudio_de_Jesus.md), [TP5](docs/TP5_Luis_Claudio_de_Jesus.md) | documentação de cada etapa, com o detalhe técnico |

## Requisitos

- Python 3.11 ou mais novo, 64 bits (usei o 3.14)
- Para o modelo local: cerca de 7 GB de RAM livres (uma máquina de 16 GB é suficiente) e 3 GB de disco. Não precisa de placa de vídeo
- Internet só na primeira vez (download do modelo) e para atualizar os dados
- Google Chrome, só para a coleta da série histórica com Selenium

## Como rodar

Na pasta do projeto:

```
python -m venv venv
venv\Scripts\activate                  # no Linux/macOS: source venv/bin/activate
pip install -r requirements-coleta.txt -r requirements-llm.txt
python iniciar.py
```

O `iniciar.py` baixa o modelo na primeira vez (~3 GB), sobe a API e o painel e abre o navegador em http://localhost:8501. Ctrl+C encerra os dois. Para não baixar o modelo (por exemplo, para usar só o serviço externo), use `python iniciar.py --sem-modelo`.

Se preferir subir cada parte separadamente:

```
python -m src.baixar_modelo           # uma vez
uvicorn api.main:app                  # terminal 1 -> http://127.0.0.1:8000/docs
streamlit run app.py                  # terminal 2 -> http://localhost:8501
```

**Só o painel, sem IA:** `pip install -r requirements.txt` e `streamlit run app.py`. As páginas de dados funcionam; as de IA explicam que a API não está no ar.

**Serviço externo de IA (opcional):** copie `.env.exemplo` para `.env`, preencha `LLM_API_CHAVE` e `LLM_API_MODELO` (e `LLM_API_URL`, se não for o OpenRouter) e reinicie a API. O painel passa a oferecer os dois motores. Sem `.env`, tudo funciona com o modelo local. O `.env` está no `.gitignore`.

**Atualizar os dados e refazer as análises (opcional):**

```
python -m src.coleta_painel          # indicadores por UF (BeautifulSoup)
python -m src.coleta_dinamica        # série 2010-2024 (Selenium)
python -m src.coleta_noticias        # notícias (acumula, 10 s entre páginas)
python -m src.classificar_noticias   # tema, sentimento e resumo das notícias novas
python -m src.avaliar_memoria        # avaliação da memória (~20 min em CPU)
python -m src.testar_api             # testes da API (com a API rodando)
```

## Problemas comuns

| O que aparece | Causa provável | O que fazer |
|---|---|---|
| "A API não respondeu em http://127.0.0.1:8000" no assistente | a API não está rodando | `python iniciar.py`, ou `uvicorn api.main:app` na pasta do projeto |
| O assistente diz que o modelo local não está pronto | o modelo não foi baixado | `python -m src.baixar_modelo` e reiniciar a API |
| `ModuleNotFoundError: No module named 'src'` | comando rodado fora da pasta do projeto | rodar a partir da pasta onde está o `app.py` |
| "address already in use" ou a API não sobe | porta 8000 ou 8501 ocupada por outra execução | fechar a outra janela do projeto e rodar de novo |
| A resposta do assistente demora | o modelo roda no processador | de 10 a 40 s é normal; com placa NVIDIA, instale o `torch` com CUDA e o código usa a placa sozinho |
| A máquina fica lenta ou sem memória | o modelo usa cerca de 7 GB | `LLM_PRECISAO=bfloat16` no `.env` (metade da memória, mais lento) ou usar o serviço externo com `--sem-modelo` |
| A coleta da série falha | o Selenium precisa do Google Chrome | instalar o Chrome; o painel continua funcionando com o CSV já salvo |
| "limite de uso" no serviço externo (429) | limite do plano gratuito | esperar o tempo indicado ou escolher o modelo local no painel |
| `pip` não acha o `torch` | Python de 32 bits ou versão sem pacote do PyTorch | usar Python 3.11 a 3.14 de 64 bits |

## Publicação online (Streamlit Community Cloud)

O painel está publicado em <https://painel-ods6-saneamento.streamlit.app>. Para publicar de novo, não precisa de nenhuma configuração extra: em share.streamlit.io, "Create app", repositório `luiscjesus-infnet/4S_Projeto_de_Bloco_final`, branch `main`, arquivo `app.py`. Cada `git push` na `main` atualiza o app sozinho.

- **O que funciona online**: Início, Prioridades, Panorama, Evolução, Notícias, Como a IA funciona e Enviar e baixar arquivos. Os dados processados estão no repositório e os cálculos são em Python puro.
- **O que só funciona na máquina**: o assistente, a análise de texto e a página da API. Elas dependem da API e do modelo de ~3 GB, que não cabem no limite de cerca de 1 GB de memória do plano gratuito. Online, essas páginas avisam isso, e o resto do painel continua funcionando.

Cuidados que tomei para o deploy não falhar:

- o repositório é público, o que o plano gratuito exige;
- o `requirements.txt` da raiz, que é o que o Cloud instala, tem só `streamlit` e `requests`; PyTorch e Selenium ficam em `requirements-llm.txt` e `requirements-coleta.txt`, que são para rodar na máquina;
- os caminhos são montados a partir do próprio arquivo (`Path(__file__)`), sem caminho fixo de pasta;
- nenhuma chave no código; o painel online não precisa de chave;
- se o app ficar parado, o Cloud o coloca para dormir: basta abrir o link e clicar para acordar. Se algo der errado, os logs ficam em "Manage app".

## Estrutura

```
iniciar.py              sobe a API e o painel com um comando (baixa o modelo na primeira vez)
app.py                  roteador do Streamlit (menu, estado comum, rodapé)
paginas/                uma página por análise
api/main.py             cria a API e prepara os motores de IA e o assistente uma vez (lifespan)
api/modelos.py          modelos Pydantic de entrada, saída e erro
api/erros.py            cada falha vira um código HTTP e uma mensagem clara
api/rotas/              dados, análise de texto e assistente com memória
src/analise.py          tendência, meta de 2033, índice de prioridade e correlação (só Python)
src/fatos.py            os números em frases curtas, que é o que o modelo lê
src/memoria.py          notas da conversa e estratégias de memória
src/assistente.py       escolhe os fatos, monta o pedido, chama o motor e confere os números
src/motor_llm.py        modelo local (HuggingFace Transformers)
src/motor_api.py        serviço externo compatível com a OpenAI (requests)
src/coleta_*.py, ibge.py  coletas (BeautifulSoup, Selenium, API do IBGE)
src/                    leitura de dados, cliente da API, avaliações e testes
data/processed/         arquivos que o painel e a API leem
data/avaliacao/         banco de provas, conversa de teste e resultados
modelos/                pesos do modelo (fora do Git, ~3 GB)
docs/                   Charter, Data Summary, Model Report, Exit Report e documentos das etapas
```

## Rotas da API

| Método | Rota | Para que serve |
|---|---|---|
| GET | `/` | descrição, motores prontos e lista de rotas |
| GET | `/fontes` | origem, técnica, linhas e data de cada conjunto de dados |
| GET | `/saneamento` | indicadores de todas as UFs (filtro por região, ordenação) |
| GET | `/saneamento/ranking` | UFs em pior situação num indicador |
| GET | `/saneamento/{sigla}` | indicadores de uma UF |
| GET | `/prioridades` | índice de prioridade com pesos ajustáveis, metas de 2033 e motivos |
| GET | `/serie/{sigla}` | evolução 2010-2024 de um indicador |
| GET | `/noticias` | notícias coletadas |
| GET/POST | `/observacoes` | observações enviadas por usuários |
| POST | `/processar_texto` | tema, sentimento ou resumo de um texto com o modelo local |
| GET | `/modelo` | situação do modelo local |
| POST | `/conversar` | assistente com memória: pergunta + histórico + notas -> resposta + notas atualizadas |
| GET | `/motores` | motores de IA prontos (local e serviço externo) e o motivo de quem não está |

A documentação interativa de cada rota fica em http://127.0.0.1:8000/docs, com a API rodando.

## Fontes

- [Painel Saneamento Brasil](https://www.painelsaneamento.org.br) - Instituto Trata Brasil (`robots.txt` permite a coleta)
- [API de serviços de dados do IBGE](https://servicodados.ibge.gov.br/api/docs)
- [Agência Brasil](https://agenciabrasil.ebc.com.br) - conteúdo sob licença Creative Commons, sempre com o link da notícia original
- [Lei 14.026/2020 - Marco Legal do Saneamento](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/lei/l14026.htm) - metas de 2033
- [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) - modelo de linguagem (licença Apache 2.0)
