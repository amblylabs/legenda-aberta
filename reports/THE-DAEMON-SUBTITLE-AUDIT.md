# Auditoria da legenda PT-BR — The Dæmon (2024)

Data da auditoria: 30 de julho de 2026  
Escopo: análise somente leitura, sem alteração da legenda.

## Conclusão

O feedback de que existem problemas na legenda procede. A estrutura do SRT está
correta, mas ainda há erros linguísticos, contextuais e de tradução de rubricas
CC suficientes para que a versão atual não seja considerada pronta para
publicação sem nova revisão.

Os problemas mais graves incluem:

- inversão ou alteração de sentido;
- expressões idiomáticas traduzidas literalmente;
- unidade de medida incorreta;
- gênero incorreto de personagens;
- frases corrompidas ou sem sentido;
- conteúdo duplicado ou deslocado entre cues;
- sons de acessibilidade traduzidos como ações diferentes;
- velocidade de leitura elevada em diversos trechos.

## Arquivos auditados

Legenda inglesa:

```text
projects/movie/1320320/source/The.Daemon.2024.English.CC.srt
SHA-256: 937c5c00815ed3875cc3e0f3268eab92747e7891f32cb625cb04967b458d94d1
```

Legenda PT-BR:

```text
projects/movie/1320320/archive/The.Daemon.2024.1080p.Amazon.EAC3.H264.pt-BR.v1.0.0.srt
SHA-256: f17dea31a8ecdabd8d770d0844e6b3f22238b7d9280327dfdbdf60fc8c1d3124
```

Cópia entregue ao lado do vídeo:

```text
/Users/michaelsantillan/Documents/DVDFab/StreamFab/Output/Amazon/The Daemon.2024.1080p.Amazon.EAC3.H264.srt
SHA-256: f17dea31a8ecdabd8d770d0844e6b3f22238b7d9280327dfdbdf60fc8c1d3124
```

O hash confirma que o arquivo do projeto e a cópia entregue são idênticos.

## Metodologia

A auditoria incluiu:

1. comparação dos 1.572 cues ingleses com os respectivos cues PT-BR;
2. conferência de IDs e timestamps;
3. busca de cues vazios, sobreposições e duração inválida;
4. verificação de quantidade e tamanho das linhas;
5. cálculo de velocidade de leitura em caracteres por segundo;
6. comparação de parênteses, colchetes, travessões e tags;
7. busca por inglês residual, artefatos e expressões problemáticas;
8. revisão de expressões idiomáticas, números, unidades e continuidade;
9. análise específica das rubricas de acessibilidade;
10. identificação de trechos cujo significado depende da imagem, da voz ou do
    áudio original.

Um teste complementar com `qwen3:8b` como segundo revisor foi interrompido
porque o modelo passou a marcar praticamente todos os cues com justificativas
genéricas e contraditórias. Esses resultados foram descartados e não fazem
parte dos achados abaixo.

## Erros de alta confiança

| Cue / tempo | Inglês | PT-BR atual | Problema |
|---|---|---|---|
| 59 — 00:05:29 | `Tom, who is it?` | `Tom, quem é você?` | “Quem é?” foi alterado para “quem é você?”. |
| 290 — 00:22:16 | `money pit... on the market like yesterday` | `buraco financeiro... vá para o mercado ontem mesmo` | Duas expressões foram traduzidas literalmente, produzindo uma frase artificial. |
| 344 — 00:24:14 | `this isn't up to you` | `isso não é da sua conta` | No contexto significa que não é responsabilidade ou decisão dela, não que ela esteja se intrometendo. |
| 417 — 00:27:08 | Tom: `I was right` | `eu estava certa` | Gênero incorreto para Tom. |
| 448 — 00:28:28 | `ax thuds / wood clatters` | `algo bate / madeira tilintando` | Omite o machado e descreve madeira “tilintando”. |
| 560 — 00:33:52 | `worshiped` | `admirados` | “Venerados/cultuados” foi reduzido a “admirados”. |
| 571–574 — 00:34:12 | Trecho musical com `anymore` | Conteúdo antecipado e repetido | A letra foi deslocada entre cues e perdeu a continuidade. |
| 594 — 00:35:21 | `We skip leg day, or something?` | `Vamos pular o dia de pernas, ou algo assim?` | Uma provocação sobre não treinar pernas virou sugestão futura. |
| 597 — 00:35:28 | `blow me` | `Que droga` | O insulto foi substituído por uma reação sem o mesmo sentido. |
| 608 — 00:35:49 | `come back to get them` | `voltar depois para pegar` | O objeto foi omitido e a frase ficou incompleta. |
| 618 — 00:36:14 | `85 pounds max` | `85 quilos no máximo` | Erro factual: 85 libras equivalem a aproximadamente 39 kg. |
| 665 — 00:37:53 | `be with the lake for an eternity` | `ficar para sempre perto do lago` | A pista sobrenatural “com o lago” virou apenas proximidade física. |
| 771 — 00:42:46 | `work saved the day for me` | `o trabalho salvou o meu dia` | Expressão idiomática traduzida literalmente. |
| 812 — 00:44:22 | `clears throat` | `tose` | Erro ortográfico e de rubrica. |
| 824 — 00:44:44 | `Cub Scout` | `lobisco` | Termo incorreto para a categoria escoteira. |
| 838–843 — 00:45:12 | Piada com `peanut butter, two words` | Alterna “pasta” e “manteiga de amendoim”, mantendo “duas palavras” | A adaptação invalida a contagem e a piada. |
| 879–881 — 00:47:19 | Tom: `on your own`; frase sobre família | `sozinha`; frase completa e repetida | Tom é tratado no feminino e parte da fala é duplicada. |
| 993 — 00:54:09 | `owl hooting` | `coruja coaxando` | “Coaxar” é associado a sapos, não ao som de uma coruja. |
| 1057 — 00:57:15 | `That's your business` | `Isso não é da sua conta` | O sentido foi invertido. |
| 1112 — 00:59:50 | `hair of the dog / shadow on my face` | `pelos daquele cachorro / sujeira no rosto` | Dois idiomatismos foram entendidos literalmente: bebida para ressaca e barba por fazer. |
| 1148 — 01:01:21 | `Didn't you get all my texts?` | `Você recebeu todas as minhas mensagens?` | A pergunta negativa e a expectativa foram removidas. |
| 1150–1151 — 01:01:25 | `You're all I think about` | `Você está... / Eu penso em você` | Frase quebrada e sentido parcialmente perdido. |
| 1236 — 01:05:35 | `I'm too hung over` | `Estou muito ressaca` | Construção gramatical incorreta. |
| 1262 — 01:06:30 | `stress plays tricks with our minds` | `O estresse preguiça na nossa cabeça` | Frase corrompida e sem sentido. |
| 1265 — 01:06:39 | `Your sister's fucking off` | `A irmã do seu está pirando` | Frase corrompida e sem sentido. |
| 1281 — 01:07:13 | `Get the shits` | `Vai dar merda` | Pelo contexto de arrumar as malas, provavelmente significa pegar as coisas. O áudio deve ser conferido. |
| 1284 — 01:07:20 | `Clear your head` | `Limpe a cabeça` | Idiomatismo traduzido literalmente. |
| 1291/1293 — 01:07:37 | `sniffles` | `solta fungos` | Erro evidente e sem sentido. |
| 1317 — 01:09:25 | `Fuck me` | `Me fodam` | Pessoa e número incorretos; construção artificial. |
| 1428 — 01:14:42 | `Fuck your lake!` | `Vai se foder com seu lago!` | A construção muda o alvo do insulto e não soa natural. |
| 1463 — 01:16:29 | `hiccupping` | `fungando` | Soluço virou fungada. |
| 1516 — 01:20:15 | `Just like us, let go` | `Deixe ir, como nós` | “Let go” foi traduzido literalmente e perde o sentido de se entregar ou soltar-se. |

## Outros problemas prováveis

### Diálogos e continuidade

- Cue 90: `just fine` virou `o suficiente`, reduzindo a ênfase.
- Cue 114: `hooked` virou `viciado`; é necessário confirmar se a fala pertence a
  Jess, o que exigiria feminino.
- Cue 122: `the cops... took me with them` virou uma construção pouco natural
  com sujeito no singular.
- Cue 125: `for a little bit` foi omitido e o preenchimento `um...` ficou
  deslocado.
- Cue 146: a intensidade de `fucking` foi omitida.
- Cue 299: a intensidade de `fucking kidding me` foi removida.
- Cue 303: `Comprende?` foi traduzido, eliminando a troca deliberada para o
  espanhol.
- Cue 310: `Oh, fucking great` virou `Que ótimo, droga`, construção artificial.
- Cue 338: `motherfucker` foi suavizado para `cara`.
- Cue 339: `got in my face` virou apenas `me encarou de perto`, reduzindo a
  confrontação.
- Cue 343: `Mom` virou `a mãe`, embora o contexto possa exigir `minha mãe`.
- Cue 407: `blows raspberry` virou o vago `faz um barulhinho`.
- Cues 415–418: vários palavrões foram removidos no correio de voz de Tom.
- Cue 537: `What's that?` virou `O que foi isso?`, possivelmente sugerindo um som
  que não existe.
- Cue 552: `cool story, bro` perdeu o sarcasmo.
- Cue 561: `fuck Bambi` foi suavizado para `esquece o Bambi`.
- Cue 646: `developing` virou o literal `desenvolvimento`, embora o assunto seja
  construção imobiliária.
- Cue 650: `hit the shore` virou `bater na costa`, pouco natural no contexto de
  navegação.
- Cue 653: `fucking internet` virou `internet do caralho`, que pode soar como
  elogio à qualidade da internet.
- Cues 707 e 715: `preocupado` pode estar no gênero errado se a fala for de
  Kathy.
- Cue 779: `get back inside` virou `me deixa entrar de novo`, como se o
  personagem pedisse permissão.
- Cue 794: o fragmento inglês `port--` permaneceu na legenda.
- Cue 841: `take it easy, sis` virou `cuide-se, irmãzinha`, mudando a intenção.
- Cue 879: além do gênero, `on your own` deveria ser conferido junto à imagem e
  ao falante.
- Cue 936: `fire crackling` virou `Estalido de fogo`, construção pouco natural.
- Cue 960: a repetição deliberada de `lie` foi alterada para `mentir/enganar`.
- Cue 1010: `não está fazendo sentido` é um decalque do inglês.
- Cues 1044–1045: `Maybe it was... the whiskey` virou `por causa de... o whisky`,
  combinação gramatical incorreta.
- Cue 1062: a intensidade de `shit` foi removida.
- Cue 1082: a insinuação sexual de `a lot of anothers` foi enfraquecida.
- Cue 1126: `Feel better, buddy` virou o pouco natural `Fica melhor, amigo`.
- Cue 1155: `juntas` exige confirmação do gênero de Clint.
- Cue 1175: `flesh tearing` virou `tecido rasgando`, mudando a descrição.
- Cue 1249: `You see` virou o decalque `Você vê`.
- Cue 1253: `fucking face` perdeu a intensidade.
- Cue 1257: `estar com você em relação a isso` soa artificial.
- Cue 1269: `Let them` virou `Deixem elas`, com pessoa verbal e gênero
  possivelmente incorretos.
- Cue 1270: `not right` virou `errada`, embora o sentido aparente ser que a
  personagem não está bem.
- Cue 1316: `Se foda, sim, seu filho da puta` é gramatical e pragmaticamente
  problemático.
- Cue 1332: a legenda acrescenta `não aguento mais` a uma fala inglesa truncada.
- Cue 1375: `Oh, come on, Mark` foi reduzido a `Ah, Mark`.
- Cue 1412: `creature roaring` virou `Monstro roncando`, alterando criatura e
  som.
- Cues 1413, 1417 e 1419: `sobbing` virou `choraminga`, termo que pode reduzir a
  intensidade da cena.
- Cues 1490, 1492 e 1499: ondas aparecem `uivando`.

## Problemas recorrentes nas rubricas CC

### `gasps` como suspiro ou engasgo

Foram encontrados pelo menos 15 casos:

```text
269, 478, 482, 516, 526, 695, 702, 726, 968, 1033,
1036, 1164, 1314, 1356 e 1393
```

`Gasp` normalmente indica uma inspiração súbita, arfada ou reação de susto. Não
é automaticamente suspiro nem engasgo.

### `birds cawing` como canto ou cacarejo

Foram encontrados pelo menos 14 casos:

```text
14, 214, 218, 223, 227, 246, 248, 610, 614, 703,
1290, 1358, 1365 e 1444
```

`Cawing` descreve grasnado, geralmente de corvos, e não canto ou cacarejo.

### Rugido como ronco

`Creature roaring` virou `roncando` nos cues:

```text
513, 527, 1195, 1200 e 1412
```

### `Humming` como murmúrio

`Humming` virou `murmurando` em pelo menos nove cues:

```text
256, 258, 1511, 1532, 1535, 1537, 1539, 1546 e 1549
```

O significado mais provável é cantarolar, vocalizar ou emitir um som musical
contínuo.

### `Sniffles` como soluço ou “fungos”

Casos encontrados:

```text
89, 429, 1051, 1115, 1291 e 1293
```

### Outros sons incorretos ou imprecisos

- Cues 362 e 365: `knuckles rapping` virou `batidas de dedos nas unhas`.
- Cue 752: `waves whooshing` virou `sons de vento`.
- Cue 1024: `screen whooshes` virou `som de vento`.
- Cue 993: `owl hooting` virou `coruja coaxando`.
- Cue 1463: `hiccupping` virou `fungando`.
- Cues 1490, 1492 e 1499: `waves whooshing` virou `ondas uivando`.
- Cues 189, 198, 1186 e 1189 usam `música estranha`, expressão que o próprio
  guia de tradução havia marcado como indesejada.

## Velocidade de leitura

Usando uma contagem simples de caracteres visíveis por segundo:

```text
280 cues acima de 20 CPS
83 cues acima de 25 CPS
16 cues acima de 30 CPS
```

Os cues acima de 30 CPS são:

```text
92, 297, 324, 362, 502, 503, 559, 610, 623, 631,
747, 795, 1148, 1212, 1213 e 1341
```

Alguns são rubricas ou duas falas simultâneas e podem ser aceitáveis, mas todos
devem ser reproduzidos para avaliar a legibilidade real.

## Pontos que exigem reprodução manual

### Referente de `lid cracks`

Conferir os cues:

```text
474, 480, 509, 515, 944 e 1095
```

O termo foi traduzido alternadamente como `tampa` e `pálpebra`. A imagem é
necessária para identificar o referente correto.

### Identidade e gênero de quem fala

Conferir:

```text
114, 417, 707, 715, 879, 1155, 1265 e 1269
```

### Humor, letra e adaptação cultural

- Cues 571–574: letra musical deslocada.
- Cues 824 e 837–843: escotismo, animais e piada da contagem de palavras.
- Cues 1112–1114: `hair of the dog` e barba por fazer.
- Cues 1150–1155: continuidade da conversa entre Kathy e Clint.

### Texto lovecraftiano

Conferir os cues 1303–1307 como uma única frase. A versão atual começa:

```text
De fora, daquele caos que se move, promete a salvação.
```

A construção parece não ter sujeito claro e pode não representar corretamente
o texto mostrado ou falado.

### Possíveis problemas na própria legenda inglesa

Alguns trechos da fonte inglesa parecem truncados, conter erro de transcrição ou
depender fortemente do áudio:

- cue 1184: `chocking`, provavelmente pretendendo `choking`;
- cue 1281: `Get the shits`, possivelmente `Get the shit`;
- cue 1315: `You good.` sem marca interrogativa;
- cue 1332: fala interrompida em `I don't fucking...`;
- cue 1470: `I thought lost you`, aparentemente sem `I`.

Esses pontos não devem ser corrigidos apenas por dedução. É necessário ouvir o
áudio original.

## Validação estrutural

Apesar dos problemas linguísticos, a estrutura do arquivo está correta:

```text
1572 cues em inglês
1572 cues em PT-BR
IDs idênticos
timestamps idênticos
0 cues vazios
0 durações inválidas
0 sobreposições
no máximo 2 linhas por cue
0 linhas acima de 45 caracteres
1572 pacotes SubRip reconhecidos pelo FFprobe
```

Isso indica que o problema principal é de tradução, contexto, naturalidade,
acessibilidade e velocidade de leitura, não de corrupção do SRT ou perda de
sincronização estrutural.

## Recomendação

Antes de publicar:

1. corrigir primeiro os erros de alta confiança;
2. revisar todas as recorrências de rubricas CC;
3. assistir aos trechos marcados como dependentes de imagem ou áudio;
4. revisar os 16 cues acima de 30 CPS;
5. fazer uma reprodução integral com a legenda final;
6. repetir a validação de IDs, timestamps, linhas e pacotes após qualquer
   correção.

Este relatório não altera nem aprova automaticamente nenhuma redação
substituta. Ele identifica problemas e pontos que exigem decisão editorial ou
revisão manual.
