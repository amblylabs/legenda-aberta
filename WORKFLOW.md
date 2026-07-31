# Fluxo de trabalho

Este documento é a máquina de estados editorial do projeto. Os estados devem
descrever trabalho realmente concluído; não são etiquetas promocionais.

## Estados

| Estado | Critério de entrada |
|---|---|
| `proposto` | Obra identificada e ausência de trabalho duplicado confirmada. |
| `fonte validada` | Fonte EN corresponde à edição e foi conferida quanto a completude e sincronismo. |
| `rascunho traduzido` | Tradução inicial completa, humana ou assistida por modelo. |
| `validado estruturalmente` | IDs, tempos, formato, linhas e pacotes foram verificados. |
| `revisado linguisticamente` | Todos os pares EN/PT-BR foram comparados e os achados tratados por revisor independente. |
| `revisado em reprodução` | A mídia foi assistida integralmente com a legenda candidata. |
| `pronto para release` | Todas as etapas anteriores passaram novamente após as últimas correções. |
| `recalled` | Um release publicado foi retirado por falha relevante. |

Não é permitido promover diretamente de `validado estruturalmente` para
`pronto para release`.

## Papéis

- **Proponente:** identifica a obra e a edição.
- **Tradutor:** produz ou corrige o PT-BR.
- **Revisor linguístico:** compara integralmente EN/PT-BR e não pode ser o único
  tradutor da versão avaliada.
- **Validador técnico:** executa verificações de SRT, hashes e leitura.
- **Revisor em reprodução:** assiste à edição inteira e registra os intervalos.
- **Mantenedor:** confirma os gates e publica ou retira o release.

Uma pessoa pode exercer mais de um papel, exceto aprovar sozinha a própria
tradução como `revisado linguisticamente`.

## Ciclo normal

1. Abrir issue com TMDB ID e edição.
2. Criar branch `movie/<tmdb-id>` ou `series/<tmdb-series-id>`.
3. Criar `projects/.../project.yml` a partir do template.
4. Selecionar, conferir e congelar a fonte EN por hash.
5. Traduzir e salvar como versão `-dev`.
6. Validar estrutura e produzir estatísticas.
7. Comparar todos os cues e tratar os achados.
8. Obter revisão linguística independente.
9. Assistir à mídia integralmente.
10. Repetir as validações depois da última alteração.
11. Remover `-dev`, atualizar o hash e mover o SRT para `subtitles/`.
12. Abrir PR de release para `main`.

## Recall e retorno à revisão

Quando feedback posterior revela erro relevante:

1. marcar a versão publicada como `recalled` no manifesto;
2. remover o arquivo correspondente de `subtitles/` na `main`;
3. abrir ou reabrir a branch do TMDB;
4. preservar o SRT retirado em `archive/` com sua versão original;
5. iniciar a próxima versão como `-dev`;
6. registrar feedback e achados em relatório;
7. repetir revisão linguística e reprodução — não apenas os cues denunciados;
8. publicar uma versão nova depois de todos os gates.

Recall não apaga o histórico e não reutiliza o mesmo número de versão.

## Versionamento

As legendas usam `MAJOR.MINOR.PATCH`:

- **MAJOR:** troca da fonte temporal, edição/cut incompatível ou nova
  sincronização que torna o arquivo incompatível com o release anterior;
- **MINOR:** nova rodada ampla de tradução ou revisão linguística;
- **PATCH:** correções localizadas que não alteram compatibilidade temporal.

Durante o trabalho, acrescente `-dev`. Exemplos:

```text
v1.0.0             primeiro release aprovado
v1.1.0-dev         revisão ampla ainda não aprovada
v1.1.0             revisão ampla publicada
v1.1.1             correções localizadas posteriores
v2.0.0             sincronização para outra edição incompatível
```

O estado `recalled` pertence ao manifesto e ao histórico; não muda
retroativamente o número da versão publicada.

