"""Create UTF-8 exports from original Unihan and WordNet archives. Python 3.10+."""
from argparse import ArgumentParser
from pathlib import Path
from zipfile import ZipFile
import json
import tarfile


def unihan(archive, output):
    with ZipFile(archive) as z, z.open("Unihan_Readings.txt") as stream:
        output.write("codepoint\tcharacter\tdefinition\n")
        for line in stream:
            if b"\tkDefinition\t" in line:
                cp, _, text = line.decode("utf-8").rstrip("\r\n").split("\t", 2)
                output.write(f"{cp}\t{chr(int(cp[2:], 16))}\t{text}\n")


def cow(archive, chinese, output):
    synsets = {}
    with tarfile.open(archive, "r:gz") as tar:
        for suffix in ("noun", "verb", "adj", "adv"):
            with tar.extractfile("WordNet-3.0/dict/data." + suffix) as stream:
                for line in stream:
                    if not line[:1].isdigit():
                        continue
                    head, gloss = line.decode("utf-8").strip().split("|", 1)
                    fields = head.split()
                    key = fields[0] + "-" + ("r" if suffix == "adv" else suffix[0])
                    words = fields[4:4 + 2 * int(fields[3], 16):2]
                    synsets[key] = ([word.replace("_", " ") for word in words], gloss.strip())
    with chinese.open(encoding="utf-8") as source:
        for line in source:
            if line.startswith("#") or not line.strip():
                continue
            sid, kind, word = line.rstrip("\n").split("\t", 2)
            if kind != "cmn:lemma":
                continue
            words, gloss = synsets[sid]
            record = {"word": word, "synset": sid, "english_lemmas": words, "gloss": gloss}
            output.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    u = subs.add_parser("unihan")
    u.add_argument("archive", type=Path)
    c = subs.add_parser("cow")
    c.add_argument("wordnet3", type=Path)
    c.add_argument("cmn_tab", type=Path)
    for sub in (u, c):
        sub.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.output.open("x", encoding="utf-8", newline="\n") as out:
        if args.command == "unihan":
            unihan(args.archive, out)
        else:
            cow(args.wordnet3, args.cmn_tab, out)
