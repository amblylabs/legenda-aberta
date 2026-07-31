# Convenções de nomes

Os nomes preservam informações normalmente usadas por releases e pelos fluxos
do Radarr/Sonarr. Não invente propriedades ausentes: confirme-as na mídia com
`ffprobe` ou preserve o nome de origem até que sejam verificadas.

Use pontos como separadores, caracteres ASCII no nome do arquivo e o título
original da obra. A variante de idioma é sempre `pt-BR`.

## Filmes

```text
Title.Year.Resolution.Source.VideoCodec.AudioCodec[-Group].pt-BR.vX.Y.Z.srt
```

Exemplo:

```text
The.Daemon.2024.1080p.AMZN.WEB-DL.H264.EAC3.pt-BR.v1.1.0.srt
```

## Episódios

```text
Series.Title.Year.SxxEyy.Episode.Title.Resolution.Source.VideoCodec.AudioCodec[-Group].pt-BR.vX.Y.Z.srt
```

Exemplo:

```text
Example.Show.2025.S01E03.The.Return.1080p.WEB-DL.H264.EAC3.pt-BR.v1.0.0.srt
```

O título do episódio pode ser omitido quando não estiver confirmado. Temporadas
e episódios sempre usam dois dígitos.

## Arquivos em desenvolvimento

Acrescente `-dev` à versão:

```text
The.Daemon.2024.1080p.Amazon.EAC3.H264.pt-BR.v1.1.0-dev.srt
```

Arquivos `-dev`, fontes EN, checkpoints e experimentos nunca entram em
`subtitles/`.

## Compatibilidade

O nome ajuda humanos e gerenciadores, mas não prova compatibilidade. O manifesto
deve registrar duração, FPS, nome do release, hashes e outras edições testadas.

