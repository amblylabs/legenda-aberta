# Tradução de legendas EN → PT-BR

Este guia documenta o fluxo usado para criar uma legenda PT-BR natural a partir
de uma faixa inglesa embutida em um MKV. O processo preserva IDs e timestamps,
permite retomada por checkpoint e inclui verificações para encontrar inglês
residual, cues deslocados e problemas de leitura.

Para executar este processo como agente reutilizável no Codex, use o skill
[`translate-review-subtitles`](skills/translate-review-subtitles/SKILL.md). Este
arquivo continua sendo o guia humano detalhado; o skill contém regras de
execução, estados de aprovação e critérios obrigatórios de parada.

## Aviso sobre o CBR

As [regras específicas de legendas do CBR](references/CBR-SUBTITLE-RULES.md)
informam que legendas geradas por IA, tradução automática ou de baixa qualidade
podem ser removidas. A tradução automática descrita aqui é somente a primeira
etapa. Antes de publicar:

1. Assista ao filme inteiro com a legenda.
2. Corrija sentido, contexto, gênero, nomes, expressões e continuidade.
3. Confirme que nenhuma fala foi juntada ao cue anterior ou deslocada.
4. Preserve créditos legítimos da legenda de origem.
5. Não insira referências ao CBR no SRT.

Uma validação estrutural perfeita não comprova qualidade linguística.

Use estes estados para não confundir validação técnica com revisão completa:

```text
rascunho traduzido
validado estruturalmente
revisado linguisticamente
revisado em reprodução
pronto para release
```

Nunca classifique uma legenda como pronta para release apenas porque IDs,
timestamps, linhas e pacotes estão corretos. Também não diga que ela foi
revisada ou assistida integralmente quando apenas uma amostra foi reproduzida.

## Dependências

Ferramentas usadas:

```bash
brew install ffmpeg ollama
```

O script local é [translate_subtitles.py](translate_subtitles.py). O modelo
recomendado é o TranslateGemma 12B:

```bash
ollama pull translategemma:12b
ollama list
```

O modelo ocupa aproximadamente 8,1 GB. Em um Mac com 16 GB de memória ele
funciona, mas a tradução de um longa pode levar bastante tempo.

## 1. Inspecionar o MKV

Defina o caminho do vídeo:

```bash
VIDEO="/caminho/Filme.2024.1080p.mkv"
```

Liste as faixas:

```bash
ffprobe -v error \
  -show_entries stream=index,codec_type,codec_name:stream_tags=language,title \
  -of json \
  "$VIDEO"
```

Localize a faixa de legenda inglesa. Exemplo:

```text
index: 2
codec_type: subtitle
codec_name: subrip
language: eng
title: English [CC]
```

O número do exemplo é apenas ilustrativo. Sempre use o índice encontrado no
arquivo atual.

## 2. Extrair a legenda inglesa

No exemplo, a faixa inglesa é `0:2`:

```bash
ffmpeg -y -v error \
  -i "$VIDEO" \
  -map 0:2 \
  -c:s srt \
  "Filme.2024.English.CC.srt"
```

Confira a quantidade de linhas, tamanho e últimos cues:

```bash
wc -l -c "Filme.2024.English.CC.srt"
tail -n 12 "Filme.2024.English.CC.srt"
```

## 3. Testar um trecho com diálogo

Não comece pelo arquivo inteiro. Escolha uma faixa de IDs que contenha:

- diálogo coloquial;
- mais de um personagem;
- expressões idiomáticas;
- rubricas CC;
- frases divididas entre cues.

Use saída e checkpoint temporários:

```bash
python3 translate_subtitles.py \
  "Filme.2024.English.CC.srt" \
  "/tmp/Filme.2024.pt-BR.test.srt" \
  --model "translategemma:12b" \
  --batch-size 30 \
  --start-id 50 \
  --end-id 100 \
  --checkpoint "/tmp/Filme.2024.pt-BR.test.json"
```

Revise o teste manualmente. Reprove o resultado se aparecerem construções como:

- tradução palavra por palavra;
- gênero incorreto;
- rubricas ainda em inglês;
- formalidade incompatível com a cena;
- frases movidas para o cue seguinte;
- conteúdo omitido ou inventado.

No caso que originou este guia, `qwen3:8b` produziu traduções como “É eu” e
rubricas artificiais. O modelo foi reprovado e substituído pelo
`translategemma:12b`.

## 4. Executar a tradução completa

Use sempre um checkpoint exclusivo para o filme. Nunca reutilize o JSON de
outro título.

```bash
SOURCE="Filme.2024.English.CC.srt"
OUTPUT="Filme.2024.pt-BR.srt"
CHECKPOINT=".Filme.2024.pt-BR.checkpoint.json"

python3 translate_subtitles.py \
  "$SOURCE" \
  "$OUTPUT" \
  --model "translategemma:12b" \
  --batch-size 30 \
  --checkpoint "$CHECKPOINT"
```

O tamanho de lote `30` foi escolhido porque lotes de `80` ultrapassaram o
timeout de 15 minutos em cenas com muito diálogo.

Mensagens esperadas:

```text
Traduzindo 241-270 (270/1572)
Resposta parcial; solicitando apenas ids ausentes=[...]
Concluído: Filme.2024.pt-BR.srt (1572/1572 blocos)
```

Uma resposta parcial não significa perda de conteúdo. O script conserva os IDs
recebidos e solicita somente os ausentes.

### Retomar após interrupção

Execute exatamente o mesmo comando, com o mesmo checkpoint:

```bash
python3 translate_subtitles.py \
  "$SOURCE" \
  "$OUTPUT" \
  --model "translategemma:12b" \
  --batch-size 30 \
  --checkpoint "$CHECKPOINT"
```

O script ignora os IDs já salvos e continua do próximo lote. Não apague o
checkpoint antes de concluir e validar o SRT.

## 5. Validar IDs, timestamps e estrutura

Esta verificação exige que o SRT inglês e o PT-BR tenham a mesma segmentação:

```bash
SOURCE="Filme.2024.English.CC.srt"
OUTPUT="Filme.2024.pt-BR.srt"

python3 - "$SOURCE" "$OUTPUT" <<'PY'
import re
import sys
from pathlib import Path

pattern = re.compile(
    r"(?ms)^\s*(\d+)\s*\n"
    r"(\d\d:\d\d:\d\d,\d{3}\s+-->\s+"
    r"\d\d:\d\d:\d\d,\d{3}[^\n]*)\n"
    r"(.*?)(?=\n{2,}\d+\s*\n|\Z)"
)

def load(filename):
    text = Path(filename).read_text(encoding="utf-8-sig")
    text = text.replace("\r\n", "\n")
    return [
        (int(match.group(1)), match.group(2), match.group(3).strip())
        for match in pattern.finditer(text)
    ]

source = load(sys.argv[1])
output = load(sys.argv[2])

assert len(source) == len(output), (len(source), len(output))
assert [row[0] for row in source] == [row[0] for row in output]
assert [row[1] for row in source] == [row[1] for row in output]
assert all(row[2] for row in output)
assert max(row[2].count("\n") + 1 for row in output) <= 2

print(
    f"OK: {len(output)} cues; IDs e timestamps idênticos; "
    "nenhum cue vazio; máximo de duas linhas"
)
PY
```

## 6. Procurar inglês residual e erros conhecidos

Faça uma busca conservadora. Analise cada resultado em vez de substituir tudo
automaticamente, pois nomes próprios e termos legítimos podem coincidir:

```bash
rg -n -i \
  "\b(gasp|gasps|music|sighs|groans|whispers|screams|laughing|\
chuckles|door|water|wind|birds|phone|buzzing|thuds|whimpers|continues|\
screen|static|no audio)\b| =|\(\[|música suspensa|cascos de|é eu" \
  "$OUTPUT"
```

Também procure termos específicos vistos durante a revisão:

```bash
rg -n -i \
  "oxy|corn flakes|gaspia|música tensa e suspense|Tom, jovem|\
Kathy:|Mark:" \
  "$OUTPUT"
```

Exemplos de adaptações aplicadas:

```text
Yeah, that's me.             → É, sou eu.
oxy                           → oxicodona
corn flakes                   → cereal
Super Frosties                → Super Sucrilhos
suspenseful music             → música tensa / música de suspense
birds chirping                → pássaros cantando
wind whooshing                → vento soprando
parole                        → liberdade condicional
```

## 7. Detectar cues possivelmente deslocados

Modelos podem preservar todos os IDs e ainda mover o conteúdo para o cue
seguinte. Compare no mínimo:

- quantidade de parênteses;
- quantidade e nomes dos identificadores entre colchetes;
- cues muito menores ou maiores que o original;
- falas consecutivas duplicadas;
- frases que começam ou terminam abruptamente.

Para listar divergências de parênteses e colchetes:

```bash
python3 - "$SOURCE" "$OUTPUT" <<'PY'
import re
import sys
from pathlib import Path

pattern = re.compile(
    r"(?ms)^\s*(\d+)\s*\n[^\n]+\n"
    r"(.*?)(?=\n{2,}\d+\s*\n|\Z)"
)

def load(filename):
    return {
        int(match.group(1)): match.group(2).strip()
        for match in pattern.finditer(
            Path(filename).read_text(encoding="utf-8-sig")
        )
    }

source = load(sys.argv[1])
output = load(sys.argv[2])

for cue_id in sorted(source):
    en = source[cue_id]
    pt = output[cue_id]
    if en.count("(") != pt.count("(") or en.count("[") != pt.count("["):
        print(f"{cue_id}\nEN: {en}\nPT: {pt}\n")
PY
```

No filme usado como teste, essa verificação revelou blocos em que uma fala foi
anexada ao cue anterior e deslocou vários cues seguintes. Esses trechos foram
realinhados diretamente a partir do inglês.

## 8. Validar limites de linha

Como referência prática:

- no máximo duas linhas por cue;
- preferencialmente até 45 caracteres por linha;
- quebras equilibradas e em pontos sintáticos naturais.

Liste linhas longas:

```bash
python3 - "$OUTPUT" <<'PY'
import re
import sys
from pathlib import Path

pattern = re.compile(
    r"(?ms)^\s*(\d+)\s*\n[^\n]+\n"
    r"(.*?)(?=\n{2,}\d+\s*\n|\Z)"
)

for match in pattern.finditer(
    Path(sys.argv[1]).read_text(encoding="utf-8-sig")
):
    cue_id = int(match.group(1))
    lines = match.group(2).strip().splitlines()
    if max(map(len, lines)) > 45:
        print(cue_id, [len(line) for line in lines], " / ".join(lines))
PY
```

Rebalancear linhas não autoriza mudar timestamps nem criar três linhas.

## 9. Confirmar que o arquivo é um SRT válido

Converta para um arquivo temporário e conte os pacotes:

```bash
ffmpeg -y -v error \
  -f srt \
  -i "$OUTPUT" \
  -c:s srt \
  "/tmp/Filme.2024.pt-BR.validated.srt"

ffprobe -v error \
  -count_packets \
  -show_entries stream=codec_name,codec_type,nb_read_packets \
  -of default=nw=1 \
  "/tmp/Filme.2024.pt-BR.validated.srt"
```

O número de pacotes deve corresponder à quantidade de cues.

Gere também um hash local:

```bash
shasum -a 256 "$OUTPUT"
```

## 10. Fazer uma revisão crítica cue a cue

Compare todos os cues PT-BR com o inglês e com as falas vizinhas. Uma amostra
serve para avaliar o modelo, mas não serve para aprovar o longa completo.

### Traduções literais

Procure expressões idiomáticas, phrasal verbs, metáforas, sarcasmo e gírias. A
pergunta principal não é “as palavras correspondem?”, mas “o sentido e a
intenção continuam iguais em uma fala natural de brasileiro?”.

Exemplos de falhas encontradas após a auditoria que motivou esta revisão:

```text
money pit                    → “buraco financeiro”
on the market like yesterday → “ir para o mercado ontem”
saved the day                → “salvou o meu dia”
hair of the dog              → “pelos daquele cachorro”
clear your head              → “limpe a cabeça”
let go                       → “deixe ir” sem considerar a cena
That's your business         → “isso não é da sua conta” (sentido invertido)
```

Trate como erro grave qualquer inversão de sentido, frase sem sentido, unidade
incorreta, gênero incompatível ou informação objetiva alterada.

### Rubricas CC

Não basta traduzir a rubrica: preserve o tipo de som ou reação. Revise todas as
ocorrências de um mesmo termo em conjunto.

```text
gasp       não é automaticamente sigh ou choke
sniffle    não é sob nem hiccup
caw        não é chirp nem cluck
roar       não é snore
hum        não é murmur
waves      não são wind
knuckles rapping não são unhas arranhando
```

Evite acrescentar ações que a fonte não confirma. Por exemplo, `door clicks`
não prova sozinho que a porta foi destrancada. Se imagem ou áudio forem
necessários para decidir, marque o cue para reprodução manual.

### Conteúdo deslocado e continuidade

Mesmo com IDs e timestamps perfeitos, confirme:

- frase completa associada ao personagem correto;
- ausência de repetição no cue seguinte;
- gênero, número, nomes e relações familiares;
- números e unidades;
- intensidade de humor, ironia e palavrões;
- letras musicais e piadas preservadas entre cues;
- nenhuma explicação ou ação inventada.

### Velocidade de leitura

Além do limite de 45 caracteres por linha, calcule caracteres visíveis por
segundo:

- acima de 20 CPS: alerta;
- acima de 25 CPS: prioridade de revisão;
- acima de 30 CPS: reprodução obrigatória.

Esses limites são indicadores, não aprovação automática. Cues simultâneos e
rubricas rápidas precisam ser assistidos.

### Segundo modelo não substitui revisão

Um segundo LLM pode sugerir candidatos, mas não deve aprovar ou reprovar cues
sozinho. No caso auditado, `qwen3:8b` marcou quase todos os cues com categorias
genéricas e contraditórias; seus resultados foram descartados. Confirme cada
achado diretamente no inglês, no PT-BR e no contexto.

## 11. Assistir e revisar em reprodução

Esta é a etapa decisiva. Durante a reprodução, confira:

- sentido de pronomes e referências;
- gênero e relação entre personagens;
- ironia, humor, ameaça e palavrões;
- frases partidas entre cues;
- vocabulário recorrente;
- nomes, drogas, lugares e termos técnicos;
- rubricas sincronizadas com o som;
- velocidade de leitura;
- créditos da legenda original.

Se uma frase parecer escrita em vez de falada, reescreva-a em PT-BR natural sem
alterar a intenção da cena.

Registre quais minutos foram efetivamente assistidos. Se apenas os primeiros 20
minutos foram reproduzidos, a situação correta é “amostra assistida”, não
“filme revisado integralmente”.

## 12. Entregar ao lado do vídeo

Para carregamento automático, use a mesma base do MKV:

```bash
VIDEO="/caminho/The Movie.2024.1080p.AMZN.WEB-DL.mkv"
OUTPUT="The.Movie.2024.pt-BR.srt"
DESTINATION="${VIDEO%.mkv}.srt"

cp "$OUTPUT" "$DESTINATION"
ls -lh "$DESTINATION"
shasum -a 256 "$DESTINATION"
```

Resultado:

```text
The Movie.2024.1080p.AMZN.WEB-DL.mkv
The Movie.2024.1080p.AMZN.WEB-DL.srt
```

Para o fluxo CBR, confira novamente as
[regras específicas de legendas](references/CBR-SUBTITLE-RULES.md) antes de
publicar.

## Problemas conhecidos e decisões tomadas

| Problema | Decisão |
|---|---|
| Modelo geral produziu PT-BR artificial | Usar `translategemma:12b` |
| Lote de 80 cues excedeu 15 minutos | Usar `--batch-size 30` |
| Modelo omitiu parte de uma resposta | Recuperar apenas IDs ausentes |
| IDs corretos, mas conteúdo deslocado | Comparar estrutura e revisar o trecho no inglês |
| Rubricas inconsistentes | Padronizar vocabulário e capitalização |
| Tradução literal preservou palavras, mas mudou o sentido | Comparar todos os cues e revisar idiomatismos no contexto |
| Rubrica descreveu outro som ou ação | Conferir a categoria em inglês e assistir quando houver ambiguidade |
| Validação estrutural passou, mas há erros linguísticos | Manter estados de aprovação separados |
| Segundo modelo marcou quase tudo | Descartar resultados genéricos e confirmar cada achado diretamente |
| Inglês residual | Buscar com `rg` e corrigir manualmente |
| Processo interrompido | Reexecutar com o mesmo checkpoint |
| Checkpoint de outro filme | Nunca reutilizar; criar um nome exclusivo |
