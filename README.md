# Legendas PT-BR colaborativas

Este projeto organiza traduções extraoficiais de legendas audiovisuais do
inglês para português brasileiro. O objetivo não é apenas gerar um SRT: é
produzir uma legenda natural, rastreável, revisada por outra pessoa e conferida
durante a reprodução da mídia.

Tradução automática é aceita como ponto de partida, nunca como produto final.
O fluxo local usa Ollama e recomenda `translategemma:12b`. O modelo `qwen3:8b`
foi testado neste projeto, produziu PT-BR artificial e não deve ser usado para
traduzir nem para aprovar revisões.

## Onde estão as legendas prontas?

Somente arquivos em [`subtitles/`](subtitles/) estão prontos para uso:

```text
subtitles/
├── movies/<tmdb-id>/
└── series/<tmdb-series-id>/Sxx/
```

Se uma legenda não estiver nessa pasta, ela ainda não concluiu o processo. Um
release retirado depois de feedback também sai desse catálogo até ser revisado
novamente.

## Como funciona

Cada trabalho começa em uma branch identificada pelo TMDB:

```text
movie/<tmdb-id>
series/<tmdb-series-id>
```

Exemplos:

```bash
git switch main
git pull --ff-only
git switch -c movie/1320320
```

O trabalho passa obrigatoriamente pelos seguintes estados:

```text
proposto
fonte validada
rascunho traduzido
validado estruturalmente
revisado linguisticamente
revisado em reprodução
pronto para release
```

Uma validação estrutural perfeita não comprova qualidade linguística. Todos os
cues EN/PT-BR precisam ser comparados, e o filme ou episódio precisa ser
assistido integralmente antes de a legenda entrar em `subtitles/`.

Leia o [fluxo do projeto](WORKFLOW.md) para conhecer estados, responsáveis,
recall e versionamento. As regras de nomes estão em
[`docs/NAMING.md`](docs/NAMING.md).

## Quero contribuir

1. Procure uma issue ou branch existente para evitar trabalho duplicado.
2. Confirme o TMDB ID da obra e a edição exata da mídia.
3. Leia o [guia de contribuição](CONTRIBUTING.md).
4. Crie a branch `movie/<tmdb-id>` ou `series/<tmdb-series-id>`.
5. Copie [`templates/project.yml`](templates/project.yml) para o diretório do
   projeto e preencha os dados conhecidos.
6. Abra um pull request, mesmo que queira contribuir apenas com parte da
   tradução ou da revisão.

É possível contribuir como tradutor, revisor linguístico, revisor de
acessibilidade, validador técnico ou revisor em reprodução.

## Tradução local

Dependências no macOS:

```bash
brew install ffmpeg ollama
ollama pull translategemma:12b
```

Exemplo de tradução:

```bash
python3 translate_subtitles.py \
  "Movie.Title.2024.English.CC.srt" \
  "Movie.Title.2024.1080p.WEB-DL.H264.EAC3.pt-BR.v0.1.0-dev.srt" \
  --model "translategemma:12b" \
  --batch-size 30 \
  --checkpoint ".Movie.Title.2024.pt-BR.checkpoint.json"
```

Antes do longa completo, teste uma cena com diálogo, mais de um personagem,
expressão idiomática, rubrica CC e frase dividida entre cues. Checkpoints são
exclusivos de cada título.

O guia técnico completo está em
[`SUBTITLE-TRANSLATION.md`](SUBTITLE-TRANSLATION.md). Agentes Codex devem usar o
skill [`translate-review-subtitles`](skills/translate-review-subtitles/SKILL.md).

## Caso de referência: The Dæmon

The Dæmon (`TMDB 1320320`) teve uma primeira versão publicada e recebeu
feedback que revelou problemas linguísticos apesar de o SRT ser estruturalmente
válido. A `v1.0.0` foi marcada como `recalled` e voltou para revisão com versão
alvo `v1.1.0`.

O [relatório de auditoria](reports/THE-DAEMON-SUBTITLE-AUDIT.md) documenta os
tipos de falha que o processo precisa detectar: literalidade, inversão de
sentido, rubricas CC incorretas, gênero, unidades, conteúdo deslocado e leitura
rápida.

## Estrutura do repositório

```text
subtitles/     releases aprovados e prontos para uso
projects/      trabalho e manifesto do título, mantidos na branch correspondente
templates/     arquivos iniciais para novos filmes e séries
docs/          convenções do projeto
references/    regras e referências editoriais
reports/       auditorias preservadas como histórico
skills/        skill reutilizável do Codex
```

