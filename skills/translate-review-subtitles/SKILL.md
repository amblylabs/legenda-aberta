---
name: translate-review-subtitles
description: Traduz e audita legendas audiovisuais do inglês para português brasileiro com Ollama, preservando SRT, contexto e sincronismo. Use quando o usuário pedir para extrair, traduzir, revisar, auditar, corrigir ou validar legendas EN → PT-BR, especialmente quando for necessário detectar traduções literais, rubricas CC incorretas, gênero, unidades, conteúdo deslocado, leitura rápida ou trechos que exigem reprodução manual.
---

# Traduzir e revisar legendas

Produzir PT-BR audiovisual natural sem tratar a saída do modelo como produto
final. Separar tradução automática, auditoria estrutural, revisão linguística e
reprodução manual.

## Respeitar o escopo solicitado

- Em pedido de auditoria, trabalhar somente em leitura e não alterar o SRT.
- Em pedido de correção, preservar uma cópia ou checkpoint e editar apenas os
  cues confirmados.
- Não muxar, publicar nem substituir arquivos sem autorização explícita.
- Preservar créditos legítimos e nunca inserir referências a trackers.

## Localizar os artefatos

Identificar:

- vídeo ou MKV de origem;
- faixa inglesa correta, inclusive se é CC/SDH;
- SRT inglês extraído;
- SRT PT-BR;
- checkpoint exclusivo do título;
- modelo e parâmetros usados.

Usar `ffprobe` para inspecionar faixas e `ffmpeg` para extrair a legenda. Não
inferir o índice da faixa a partir de exemplos antigos.

## Traduzir com Ollama

Preferir `translategemma:12b` e sempre informar o modelo explicitamente. O
`qwen3:8b` já produziu PT-BR artificial neste fluxo e não deve ser escolhido por
padrão nem usado como autoridade de revisão.

Se o repositório contiver `translate_subtitles.py`, executá-lo com:

```bash
python3 translate_subtitles.py \
  "$SOURCE" "$OUTPUT" \
  --model "translategemma:12b" \
  --batch-size 30 \
  --checkpoint "$CHECKPOINT"
```

Antes do longa completo, testar uma cena que contenha diálogo, mais de um
personagem, expressão idiomática, rubrica CC e frase dividida entre cues.
Rejeitar o modelo se houver literalidade, gênero incorreto, conteúdo inventado,
omissão, rubrica artificial ou deslocamento.

Nunca reutilizar checkpoint de outro título. Em resposta parcial, conservar os
IDs válidos e solicitar somente os ausentes.

## Preservar a estrutura

Exigir:

- mesma quantidade e sequência de IDs;
- timestamps idênticos aos da fonte, salvo ressincronização solicitada;
- nenhum cue vazio;
- no máximo duas linhas por cue;
- preferencialmente até 45 caracteres por linha;
- tags, travessões, parênteses e identificadores preservados;
- SRT reconhecido pelo FFmpeg/FFprobe;
- ausência de conteúdo deslocado ou duplicado entre cues.

Uma estrutura perfeita não comprova qualidade linguística.

## Fazer revisão crítica obrigatória

Ler [references/critical-review.md](references/critical-review.md) antes de
aprovar, corrigir ou produzir um relatório sobre uma legenda.

Comparar todos os cues EN/PT-BR, não apenas uma amostra. Priorizar:

1. inversão ou perda de sentido;
2. expressões e phrasal verbs traduzidos literalmente;
3. rubricas CC que descrevem outro som ou ação;
4. gênero, falante, nomes, números e unidades;
5. omissão, acréscimo, duplicação e deslocamento;
6. humor, ironia, palavrões e intensidade;
7. naturalidade oral e leitura;
8. defeitos da própria legenda inglesa.

Não aceitar automaticamente uma sugestão de outro modelo. Tratar modelos como
geradores de candidatos e confirmar cada achado diretamente no par EN/PT-BR e
nos cues vizinhos.

## Marcar o que exige reprodução manual

Exigir imagem ou áudio quando houver:

- referente ambíguo;
- falante ou gênero incerto;
- palavra inglesa possivelmente transcrita errada;
- piada, letra musical ou texto exibido na tela;
- rubrica cujo som não pode ser distinguido pelo texto;
- fala sobreposta;
- leitura acima de 20 CPS, especialmente acima de 25 CPS;
- possível problema de sincronismo perceptivo.

Não afirmar que a legenda foi assistida ou revisada integralmente se isso não
aconteceu. Informar claramente quais minutos ou cenas foram reproduzidos.

## Usar estados de aprovação explícitos

Classificar o resultado em um dos estados:

- `rascunho traduzido`: saída do modelo, ainda sem auditoria;
- `validado estruturalmente`: IDs, timestamps e formato corretos;
- `revisado linguisticamente`: todos os cues comparados e achados tratados;
- `revisado em reprodução`: filme assistido integralmente com a legenda;
- `pronto para release`: todas as etapas anteriores concluídas.

Nunca promover diretamente de `validado estruturalmente` para `pronto para
release`.

## Relatar resultados

Em auditoria, entregar:

- conclusão clara sobre a gravidade;
- cue e timestamp de cada erro de alta confiança;
- texto EN, texto PT-BR e natureza do problema;
- padrões recorrentes separados de ocorrências isoladas;
- lista de trechos para reprodução manual;
- estatísticas estruturais e de leitura;
- hash do arquivo auditado;
- confirmação explícita de que nada foi alterado, quando aplicável.

Não minimizar falhas relevantes como “apenas estilísticas” se houver inversão
de sentido, frase sem sentido, erro factual, gênero incorreto ou rubrica que
descreva outro som.
