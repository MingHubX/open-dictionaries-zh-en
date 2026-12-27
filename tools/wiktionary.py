"""Build language-specific glosses and bilingual translation tables from Kaikki raw JSONL.gz."""
import argparse
import gzip
import json
from contextlib import ExitStack
from pathlib import Path
from urllib.parse import quote
from collections import Counter


def select(record, edition):
    word = record.get("word")
    lang = record.get("lang_code")
    if not word or lang not in ("en", "zh"):
        return
    # Prefer the source page when the extractor supplies it separately.
    title = record.get("original_title") or word
    page = quote(title.replace(" ", "_"), safe="/:()'!-")
    base = {"word": word, "pos": record.get("pos", ""),
            "source": f"https://{edition}.wiktionary.org/wiki/{page}"}
    senses = []
    for item in record.get("senses", []):
        glosses = [g for g in item.get("glosses", []) if g.strip()]
        if glosses:
            sense = {"glosses": glosses}
            if item.get("tags"):
                sense["tags"] = item["tags"]
            senses.append(sense)
    if senses:
        yield f"wiki-{lang}-{edition}", {**base, "senses": senses}
    # Translation tables on monolingual pages differ from foreign-language definitions.
    if lang == edition:
        target = "zh" if lang == "en" else "en"
        codes = ("zh", "cmn") if target == "zh" else ("en",)
        translations = []
        for t in record.get("translations", []):
            if (t.get("lang_code") or t.get("code")) in codes and t.get("word", "").strip():
                translations.append({k: t[k] for k in ("word", "sense", "roman", "tags") if t.get(k)})
        if translations:
            yield f"wiki-{lang}-{target}-translations", {**base, "translations": translations}


def build(source, edition, out):
    out.mkdir(exist_ok=True, parents=True)
    counts = Counter()
    other = "zh" if edition == "en" else "en"
    keys = [f"wiki-{edition}-{edition}", f"wiki-{other}-{edition}",
            f"wiki-{edition}-{other}-translations"]
    with ExitStack() as stack:
        files = {k: stack.enter_context((out / (k + ".jsonl")).open("w", encoding="utf-8", newline="\n"))
                 for k in keys}
        with gzip.open(source, "rb") as data:
            for row in data:
                for key, item in select(json.loads(row), edition):
                    files[key].write(json.dumps(item, ensure_ascii=False, separators=(",", ":")) + "\n")
                    counts[key] += 1
    return counts


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("edition", choices=["en", "zh"], help="Language of the source Wiktionary")
    cli.add_argument("raw", type=Path, help="Raw wiktextract JSONL.gz from Kaikki")
    cli.add_argument("--out", default=Path("output"), type=Path)
    args = cli.parse_args()
    print(build(args.raw, args.edition, args.out))
