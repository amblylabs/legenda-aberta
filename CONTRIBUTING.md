# Como contribuir

Obrigado por ajudar a produzir legendas PT-BR melhores. Você não precisa
traduzir um filme inteiro: revisão, validação e reprodução são contribuições
independentes e igualmente importantes.

## Antes de começar

- Pesquise por TMDB ID nas issues, branches, pull requests e em `subtitles/`.
- Identifique se é filme, série ou episódio.
- Confirme a edição da mídia, duração, FPS e nome do release quando possível.
- Prefira uma legenda inglesa oficial ou bem transcrita e registre sua origem.
- Nunca reutilize checkpoint de outro título.

## Branches

Use exclusivamente o identificador numérico do TMDB:

```text
movie/1320320
series/1399
```

Uma branch representa uma obra. Episódios da mesma série podem ser trabalhados
na mesma branch `series/<tmdb-series-id>`, organizados por temporada.

## Diretório de trabalho

Na branch, use:

```text
projects/movie/<tmdb-id>/
projects/series/<tmdb-series-id>/Sxx/Exx/
```

Cada projeto deve conter `project.yml`, a fonte EN, o arquivo PT-BR atual e os
relatórios relevantes. Checkpoints locais não devem ser enviados.

## Pull requests

Informe no PR:

- TMDB e IMDb IDs;
- edição/release de referência;
- fonte da legenda inglesa;
- versão anterior e versão candidata;
- estado alcançado;
- verificações executadas;
- todos os intervalos efetivamente assistidos;
- pendências que exigem áudio ou imagem.

Tradutor e revisor devem ser pessoas diferentes para promoção a
`revisado linguisticamente`. A pessoa que fez a reprodução integral pode ser
uma delas, mas deve registrar explicitamente a edição assistida.

## O que revisar

Compare todos os cues EN/PT-BR, incluindo os cues anterior e posterior. Procure:

- inversão, perda ou invenção de sentido;
- expressões e phrasal verbs literais;
- rubricas CC que descrevem outro som;
- falante, gênero, nomes, números e unidades;
- omissão, acréscimo, repetição e deslocamento;
- humor, ironia, palavrões e intensidade;
- naturalidade oral, quebras de linha e velocidade de leitura;
- defeitos da própria fonte inglesa.

Separe erros confirmados, problemas prováveis e trechos que precisam ser vistos
ou ouvidos. Consulte o [checklist crítico](skills/translate-review-subtitles/references/critical-review.md).

## Quando um PR pode entrar na main

Um PR de release precisa ter:

- IDs e timestamps validados;
- todos os cues comparados;
- revisão independente aprovada;
- reprodução integral registrada;
- manifesto atualizado;
- versão final sem sufixo `-dev`;
- SRT colocado em `subtitles/`;
- hash SHA-256 final.

Feedback grave depois da publicação abre um recall. Nesse caso, o arquivo sai
de `subtitles/`, a versão publicada é preservada no histórico do projeto e o
trabalho recomeça em uma nova versão de desenvolvimento.

