#!/usr/bin/env python3
"""Translate an English SRT to idiomatic Brazilian Portuguese with Ollama."""

from __future__ import annotations

import argparse
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path


SRT_BLOCK = re.compile(
    r"(?ms)^\s*(\d+)\s*\n"
    r"(\d\d:\d\d:\d\d,\d{3}\s+-->\s+\d\d:\d\d:\d\d,\d{3}[^\n]*)\n"
    r"(.*?)(?=\n{2,}\d+\s*\n|\Z)"
)

SYSTEM_PROMPT = """\
Você é tradutor e revisor brasileiro especializado em legendagem audiovisual.
Traduza do inglês para português brasileiro natural, conciso e contemporâneo.

Regras obrigatórias:
- Traduza pelo sentido e pela situação, jamais palavra por palavra.
- As falas devem soar espontâneas quando ditas por brasileiros, sem formalidade
  artificial, "tradutês" ou construções típicas do inglês.
- Preserve nomes próprios, continuidade, intenção, ambiguidade e intensidade.
- Use "você", contrações naturais e palavrões equivalentes quando existirem.
- Traduza rubricas CC entre parênteses de modo curto e idiomático.
- Em rubricas, prefira descrições consagradas e simples: "suspenseful music" =
  "música de suspense"; "eerie music" = "música sinistra"; "ominous/foreboding
  music" = "música sombria"; "birds chirping" = "pássaros cantando"; "birds
  cawing" = "pássaros grasnando"; "insects chirping" = "insetos cricrilando";
  "wind whooshing" = "vento soprando"; "water sloshing" = "água se agitando".
- Nunca use nas rubricas "música suspensa", "música estranha", "ominosa",
  "vento passando", "água passando", "cascos de pássaros" ou "cascos de insetos".
- Preserve colchetes de identificação, mas traduza apenas descrições; nomes ficam.
- Preserve tags como <i>, </i>, travessões e quebras de linha quando úteis.
- Preserve os parênteses das rubricas. Se a entrada for "(som)", a saída deve
  continuar sendo "(som traduzido)", nunca apenas "som traduzido".
- Não acrescente explicações, censura, créditos ou informações inexistentes.
- Cada item de saída deve corresponder exatamente ao mesmo id da entrada.
- Responda somente no JSON solicitado.
"""

def parse_srt(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    blocks = [
        {"id": int(m.group(1)), "time": m.group(2), "text": m.group(3).strip()}
        for m in SRT_BLOCK.finditer(text)
    ]
    if not blocks:
        raise ValueError(f"Nenhum bloco SRT encontrado em {path}")
    return blocks


def ollama_chat(model: str, items: list[dict], purpose: str) -> dict[int, str]:
    if model.startswith("translategemma"):
        compact = "\n".join(
            f'<cue id="{item["id"]}">{item["text"]}</cue>' for item in items
        )
        user_prompt = (
            "You are a professional English (en) to Brazilian Portuguese (pt-BR) "
            "translator. Your goal is to accurately convey the meaning, subtext, "
            "tone and nuances of the original English dialogue while adhering to "
            "natural contemporary Brazilian Portuguese grammar, vocabulary and "
            "cultural usage. Adapt idioms by meaning; never translate literally. "
            "The result must sound like dialogue originally spoken in Brazilian "
            "Portuguese, with concise wording suitable for film subtitles. Preserve "
            "names, speaker labels, parentheses, dashes, HTML tags and profanity. "
            "Translate accessibility sound descriptions naturally and briefly. "
            "Produce only the translated XML cue elements, without commentary. "
            "Preserve every <cue id=\"...\"> opening tag and </cue> closing tag "
            "exactly. Translate only text inside each element; never merge, split, "
            "duplicate, omit or renumber cue elements. "
            "Please translate the following English text into Brazilian Portuguese:"
            "\n\n"
            + compact
        )
        messages = [{"role": "user", "content": user_prompt}]
    else:
        compact = "\n".join(
            f'{item["id"]}|||{item["text"].replace(chr(10), r"\N")}' for item in items
        )
        user_prompt = (
            f"{purpose}\n\n"
            "Formato obrigatório: uma linha por item, ID|||TEXTO. Represente quebras "
            r"internas como \N. Não escreva nada antes ou depois das linhas."
            "\nConteúdo:\n"
            + compact
            + "\n/no_think"
        )
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT + "\n/no_think"},
            {"role": "user", "content": user_prompt},
        ]
    payload = {
        "model": model,
        "stream": False,
        "think": False,
        "messages": messages,
        "options": {
            "temperature": 0.2,
            "top_p": 0.8,
            "num_ctx": 8192,
            "num_predict": 4000,
        },
        "keep_alive": "30m",
    }
    request = urllib.request.Request(
        "http://127.0.0.1:11434/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=900) as response:
        outer = json.loads(response.read().decode("utf-8"))
    content = outer["message"]["content"]
    if model.startswith("translategemma"):
        parsed = [
            {"id": int(match.group(1)), "text": match.group(2).strip()}
            for match in re.finditer(
                r'(?s)<cue\s+id="(\d+)">(.*?)</cue>', content
            )
        ]
        result = {item["id"]: item["text"] for item in parsed}
        if result:
            return result
    result: dict[int, str] = {}
    for line in content.splitlines():
        cleaned = line.strip().strip(",").strip()
        if cleaned.startswith('"'):
            cleaned = cleaned[1:]
        if cleaned.endswith('"'):
            cleaned = cleaned[:-1]
        match = re.match(r"^\s*(\d+)\s*\|\s*\|\s*\|\s*(.*)$", cleaned)
        if match:
            translated = match.group(2).replace(r"\N", "\n").strip()
            translated = re.sub(r"(?m)^-\s*\(", "- (", translated)
            result[int(match.group(1))] = translated
    if not result:
        raise ValueError(
            "resposta sem linhas reconhecíveis: "
            + repr(content[:500])
            + "; pensamento="
            + repr(outer["message"].get("thinking", "")[:200])
        )
    return result


def translate_chunk(model: str, chunk: list[dict], attempts: int = 3) -> dict[int, str]:
    expected = {item["id"] for item in chunk}
    by_id = {item["id"]: item for item in chunk}
    collected: dict[int, str] = {}
    purpose = (
        "Traduza e adapte estes blocos consecutivos. Leia o conjunto como uma cena: "
        "use as falas vizinhas para resolver referências, tom e naturalidade."
    )
    last_error: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            remaining = [by_id[item_id] for item_id in sorted(expected - set(collected))]
            translated = ollama_chat(model, remaining, purpose)
            collected.update(
                {item_id: text for item_id, text in translated.items() if item_id in expected}
            )
            if set(collected) != expected:
                missing = sorted(expected - set(collected))
                print(f"Resposta parcial; solicitando apenas ids ausentes={missing}", flush=True)
                continue
            if any(not collected[item_id] for item_id in expected):
                raise ValueError("o modelo devolveu texto vazio")
            return collected
        except (ValueError, KeyError, json.JSONDecodeError, urllib.error.URLError) as exc:
            last_error = exc
            print(f"Tentativa {attempt}/{attempts} falhou: {exc}", flush=True)
            time.sleep(attempt * 2)
    raise RuntimeError(
        f"Falha ao traduzir ids {min(expected)}-{max(expected)}; "
        f"ausentes={sorted(expected - set(collected))}"
    ) from last_error


def write_srt(blocks: list[dict], translations: dict[int, str], path: Path) -> None:
    parts = []
    for block in blocks:
        text = translations.get(block["id"], block["text"]).strip()
        source = block["text"].strip()
        if source.startswith("(") and source.endswith(")") and not text.startswith("("):
            text = f"({text})"
        parts.append(f'{block["id"]}\n{block["time"]}\n{text}')
    path.write_text("\n\n".join(parts) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--model", default="translategemma:12b")
    parser.add_argument("--batch-size", type=int, default=30)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--start-id", type=int)
    parser.add_argument("--end-id", type=int)
    args = parser.parse_args()

    blocks = parse_srt(args.source)
    if args.start_id is not None:
        blocks = [block for block in blocks if block["id"] >= args.start_id]
    if args.end_id is not None:
        blocks = [block for block in blocks if block["id"] <= args.end_id]
    if args.checkpoint.exists():
        saved = json.loads(args.checkpoint.read_text(encoding="utf-8"))
        translations = {int(k): v for k, v in saved.items()}
    else:
        translations = {}

    total = len(blocks)
    for start in range(0, total, args.batch_size):
        chunk = blocks[start : start + args.batch_size]
        pending = [item for item in chunk if item["id"] not in translations]
        if not pending:
            continue
        print(
            f"Traduzindo {pending[0]['id']}-{pending[-1]['id']} "
            f"({min(start + len(chunk), total)}/{total})",
            flush=True,
        )
        translations.update(translate_chunk(args.model, pending))
        args.checkpoint.write_text(
            json.dumps(translations, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        write_srt(blocks, translations, args.output)

    write_srt(blocks, translations, args.output)
    print(f"Concluído: {args.output} ({len(translations)}/{total} blocos)", flush=True)


if __name__ == "__main__":
    main()
