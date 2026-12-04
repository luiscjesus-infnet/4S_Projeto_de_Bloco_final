# Model Report - Painel ODS 6

**Autor:** Luis Claudio de Jesus · Projeto de Bloco: IA Aplicada (INFNET)

Neste projeto o "modelo" tem duas partes, separadas de propósito:

1. **As contas que decidem a ordem das UFs** (tendência, meta de 2033, índice de prioridade). Ficam em Python, em `src/analise.py`, porque precisam ser exatas e auditáveis.
2. **O modelo de linguagem** (Qwen2.5-1.5B-Instruct, rodando na própria máquina), que explica a decisão, conversa sobre os dados e lê as notícias.

O modelo de linguagem nunca decide nada e nunca recebe dado cru: ele recebe os números já calculados, escritos em frases. Este relatório junta as decisões de modelagem que estavam espalhadas nos documentos do TP4 (item 1) e do TP5 (itens 2.3 a 2.9).

## 1. Índice de prioridade (modelo de decisão)

| Componente | O que mede | Como é calculado |
|---|---|---|
| Cobertura | quanto falta de água e de esgoto hoje | % sem água e % sem coleta de esgoto em 2024, normalizados de 0 a 100 entre as 27 UFs |
| Ritmo | quanto falta para a meta de 2033 no ritmo atual | inclinação da reta de 2010 a 2024 e ano projetado para chegar a 99% com água e 90% com esgoto (Lei 14.026/2020) |
| Saúde | quanto a falta já aparece nas internações | internações por doenças de veiculação hídrica a cada 10 mil habitantes |

O índice é a média ponderada dos três, de 0 a 100, com **pesos iguais por padrão**. Os pesos podem ser mudados na página Prioridades e na rota `GET /prioridades`.

Algumas escolhas e por quê:

- **Tendência pela reta dos 15 anos**, e não só por 2010 e 2024: 13 UFs têm pelo menos um salto de mais de 10 pontos de um ano para o outro (ex.: Amapá de 59,9% para 28,7% sem água em 2024). Com a reta, um ano isolado pesa menos. Os saltos ficam marcados e aparecem na ficha de cada UF.
- **Projeção linear** é uma simplificação: obra de saneamento não anda em ritmo constante. Uso a projeção para comparar UFs entre si ("no ritmo atual"), não como previsão de ano exato. Com 15 pontos por UF, um modelo mais complexo não traria ganho que eu conseguisse justificar, e perderia a explicação simples.
- **Resultado**: Maranhão (96,3), Acre (73,4), Pará (71,9), Rondônia (67,3) e Amapá (59,5) são as 5 primeiras.
- **E se os pesos mudarem?** Testei 4 cenários de pesos (só cobertura, só ritmo, só saúde e cobertura com peso dobrado). O Maranhão fica entre os 5 primeiros em todos e o Acre em 3. A ordem não depende de um ajuste fino.

## 2. Correlação entre falta de saneamento e internações

Para saber se a falta de saneamento e as internações "andam juntas" entre as UFs, calculo a correlação de Pearson ano a ano (`correlacao()` em `src/analise.py`, Python puro). O resultado aparece na página Evolução, com um gráfico de dispersão por ano e a linha da correlação de 2010 a 2024.

| Comparação com internações por 10 mil | 2010 | 2023 | 2024 |
|---|---|---|---|
| % sem acesso à água | 0,62 | 0,54 | 0,18 |
| % sem coleta de esgoto | 0,57 | 0,34 | -0,06 |

Em 2010 a relação era moderada: as UFs com menos saneamento tinham mais internações. Até 2023 ela foi enfraquecendo aos poucos, mais no esgoto que na água, porque as internações caíram muito mais rápido que a falta de saneamento (média das UFs: de 42,0 para 17,0 internações a cada 10 mil, enquanto a parcela sem esgoto foi de 73,0% para 58,4%).

Em 2024 a correlação despencou, e aqui tive cuidado antes de concluir. Conferi o efeito dos saltos da série: tirar o Amapá e o Piauí, que têm os maiores saltos em água, quase não muda o número (0,19). O que pesa é o DF, que tem a melhor cobertura do país e cujas internações triplicaram de um ano para o outro (de 11,8 para 35,5 a cada 10 mil). Sem o DF, a correlação de 2024 com a falta de água sobe para 0,31. Por isso leio 2024 com cautela: pode ser mudança na base de dados, e não só mudança real.

**Correlação não prova causa**, e com 27 pontos por ano um caso fora do padrão muda bastante o número. Por isso uso a correlação como contexto, não como componente do índice.

## 3. Escolha do modelo de linguagem

### O que o modelo precisa fazer

- classificar o **tema** e o **sentimento** de notícias e observações (lista fechada de categorias);
- escrever **resumos** curtos de notícias (até 3 frases);
- **conversar** sobre os dados do painel, lembrando o que já foi perguntado;
- tudo em **português**.

### Critérios

| Critério | O que olhei | Como medi |
|---|---|---|
| Desempenho | acerto no meu tipo de texto e tempo de resposta | banco de provas com 48 textos rotulados à mão (`data/avaliacao/banco_de_provas.csv`) |
| Custo computacional | RAM, disco, tempo de carga, necessidade de GPU | pico de memória do processo (`psutil`), tamanho dos pesos, cronômetro; tudo só em CPU |
| Acessibilidade | download sem conta, licença, carga com Transformers, português | model card + download real + carga com `local_files_only=True` |

### Resultados (CPU, Intel Core i5-11600K, 48 GB, Windows 11, 16/11/2026)

| Modelo | Tema (de 48) | Sentimento (de 48) | s por texto (tema) | Resumo | RAM no pico | Licença |
|---|---|---|---|---|---|---|
| mDeBERTa-v3-base (zero-shot) | 19 | 26 | 4,92 | não faz | 1,11 GB | MIT |
| Qwen2.5-0.5B-Instruct | 8 | 30 | 1,45 | 8,5 s | 2,79 GB | Apache 2.0 |
| **Qwen2.5-1.5B-Instruct** | **41** | **36** | 4,09 | 25,4 s | 6,93 GB | Apache 2.0 |
| Qwen2.5-3B-Instruct | 43 | 37 | 8,05 | 76,4 s | 12,77 GB | uso não comercial |

Gemma 3 1B e Llama 3.2 1B ficaram de fora porque exigem conta e aceite de termos para baixar: quem clonasse o repositório não conseguiria rodar com um comando só. O BART-MNLI foi descartado porque só entende inglês.

### Decisão

Escolhi o **Qwen2.5-1.5B-Instruct**, em `float32`, rodando em CPU:

- **desempenho**: 41 de 48 temas e 36 de 48 sentimentos; o 3B acertou só 2 temas a mais, diferença pequena para um banco de 48;
- **custo**: 6,9 GB de RAM no pico, 2,9 GB em disco, sem GPU. Cabe com folga numa máquina de 16 GB, com navegador e painel abertos. O 3B usa quase o dobro de memória, leva o dobro do tempo e quase 80 s por resumo;
- **acessibilidade**: licença Apache 2.0, download sem conta nem token, carrega direto com o Transformers;
- **um modelo para tudo**: classifica, resume e conversa com o mesmo modelo carregado.

Um achado importante do benchmark: **o pedido (prompt) pesou mais que o tamanho do modelo**. O mesmo 1.5B foi de 15 para 41 acertos de tema só trocando um pedido simples por um pedido com a definição de cada categoria.

## 4. Integração local

| Item | Como fiz | Por quê |
|---|---|---|
| Bibliotecas | `torch` 2.15 (CPU), `transformers` 5.x, `huggingface_hub`, num `requirements-llm.txt` separado | o painel publicado online não precisa de PyTorch |
| Download | `python -m src.baixar_modelo`, ou automático pelo `iniciar.py` | o modelo tem ~3 GB e não vai para o GitHub |
| Nada vai para a nuvem | modo offline do HuggingFace e `local_files_only=True` | depois do download, a internet não é usada |
| Carga única | `lifespan` do FastAPI carrega o modelo quando a API sobe (cerca de 8 s) | não recarregar a cada pedido |
| Rotas pesadas com `def` | o FastAPI roda cada uma numa thread | o modelo não trava as outras rotas |
| Precisão | `float32` por padrão; `bfloat16` para máquinas com pouca memória | em CPU, `float32` foi o mais rápido (4,07 s contra 10,51 s do `bfloat16`) |
| GPU | `LLM_DISPOSITIVO=auto` usa placa NVIDIA se houver | o mesmo código roda nos dois casos |
| Limites | entrada cortada em 1.024 tokens, resumo em 160, 90 s por análise (504 se passar), um pedido por vez (503 com `Retry-After`) | evitar espera infinita e disputa pela CPU |
| Modelo trocável | `MODELO_LLM` no `.env` | usar o 3B numa máquina maior sem mexer no código |

O assistente também pode usar um **serviço externo** compatível com o formato da OpenAI (OpenRouter, OpenAI, Gemini), configurado só no `.env`. O modelo local continua sendo o padrão: custo zero, nada sai da máquina e não há limite de uso.

## 5. Engenharia de prompt: fatos prontos

O Python escreve os números em frases curtas (`src/fatos.py`) e escolhe só os blocos que interessam à pergunta: visão geral (~185 tokens), a ficha da UF em foco (~230 tokens), um ranking quando a pergunta compara, o bloco de regiões quando a pergunta fala de região. As instruções pedem:

- no máximo 3 frases, começando pela resposta direta com o nome da UF;
- até dois números dos fatos, copiados como estão, com o ano;
- nenhuma conta;
- usar a conversa e as notas quando a pergunta se refere a algo dito antes;
- dizer que o painel não tem o dado quando ele não estiver nos fatos.

Cada regra veio de um erro que observei. Sem número, a resposta não convencia. Com notas de componente, o modelo leu "cobertura 89" como "89% de cobertura". Com o ano mal organizado, ele citou 2024 numa pergunta sobre 2010. Com respostas longas, ele inventava números. O limite de 3 frases também é garantido no código, porque o modelo nem sempre obedece.

**Medição**: com a mesma memória, o modelo acertou **8 de 10** perguntas recebendo os fatos e **0 de 10** recebendo a tabela crua. Com a tabela, ele leu a coluna errada, não conseguiu calcular índice nem meta e escreveu números no formato americano.

## 6. Memória da conversa

Comparei cinco jeitos de lembrar numa conversa fixa de 10 perguntas com gabarito, 6 delas dependentes das anteriores (`data/avaliacao/conversa_teste.csv`, `src/avaliar_memoria.py`):

| Jeito de lembrar | Acertos | Tokens na 1ª → 10ª pergunta | Mediana por resposta |
|---|---|---|---|
| sem memória | 4/10 | 907 → 597 | 11,1 s |
| conversa inteira | 7/10 | 907 → 1.327 | 10,8 s |
| janela de 2 trocas | 6/10 | 907 → 693 | 10,7 s |
| janela + resumo feito pelo modelo | 8/10 | 907 → 1.111 | 23,9 s |
| **janela + notas (a do painel)** | **8/10** | **907 → 1.094** | **11,6 s** |

Escolhi **janela + notas**: as 2 últimas trocas vão inteiras e o resto vira notas (UFs perguntadas, assunto, região, ano) que o próprio Python anota, sem chamar o modelo. Acerta tanto quanto a melhor opção, o pedido não cresce com a conversa e não gasta tempo resumindo. Quem guarda a conversa é o painel (`st.session_state`); a API não guarda nada, então várias pessoas podem conversar ao mesmo tempo.

## 7. Conferência dos números

Depois de cada resposta, o Python procura cada número da resposta no que o modelo leu. Se um número não estiver lá, aparece um aviso na tela. A conferência pega número inventado, mas não pega número verdadeiro colocado no lugar errado. Por isso cada resposta mostra também "o que o modelo leu", para a pessoa conferir.

## 8. Limitações do modelo

- O Qwen2.5-1.5B erra 2 das 10 perguntas da conversa de teste e às vezes troca um número verdadeiro de lugar.
- Na classificação, ainda confunde "saúde" em geral com doença ligada à água.
- Em CPU, uma resposta curta leva cerca de 12 s, e uma explicação de 3 frases de 20 a 40 s.
- O banco de provas (48 textos) e a conversa de teste (10 perguntas) mostram diferenças entre opções, mas não são estatística. O próximo passo é ter mais exemplos e um conjunto separado só para conferência.
