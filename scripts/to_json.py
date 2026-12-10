"""
Write the JSON release of one edition of Open English Wordnet: the YAML files
in src/yaml, converted to JSON.

  --names exclude   the core edition: the name files are left out
  --names merged    the plus edition: names are ordinary nouns (`-n` ids,
                    `noun.*` files), as in the XML, WNDB and RDF releases
"""
import argparse
import json
import os
import re
from glob import glob

import yaml

# Relations that, in the name files, are the inverse of one on the common side
# (see `names_layout` in FORMAT.md)
INVERSE_SYNSET_RELS = {
    "hyponym": "hypernym",
    "instance_hyponym": "instance_hypernym",
    "holonym": "meronym",
    "holo_location": "mero_location",
    "holo_member": "mero_member",
    "holo_part": "mero_part",
    "holo_portion": "mero_portion",
    "holo_substance": "mero_substance",
    "has_domain_region": "domain_region",
    "has_domain_topic": "domain_topic",
    "is_exemplified_by": "exemplifies",
    "is_caused_by": "causes",
    "is_entailed_by": "entails",
}
INVERSE_SENSE_RELS = {
    "has_domain_region": "domain_region",
    "has_domain_topic": "domain_topic",
    "is_exemplified_by": "exemplifies",
}
# Symmetric relations, which may be written only on the name end
SYMMETRIC_SYNSET_RELS = ["also", "attribute", "similar"]
SYMMETRIC_SENSE_RELS = ["also", "antonym", "derivation", "similar"]


def load(folder):
    files = {}
    for path in glob(os.path.join(folder, "*.yaml")):
        with open(path, encoding="utf-8") as inp:
            files[os.path.basename(path)[:-len(".yaml")]] = yaml.load(
                inp, Loader=yaml.CSafeLoader) or {}
    return files


def is_name_file(name):
    return name.startswith("name.") or (
        name.startswith("entries-") and name.endswith("-name"))


def add(props, rel, target):
    if target not in props.setdefault(rel, []):
        props[rel].append(target)


def merge_names(files):
    """Turn the names into ordinary nouns"""
    common_synsets, common_senses, name_senses = {}, {}, []
    for name, data in files.items():
        if name.startswith("entries-"):
            for entry in data.values():
                for props in entry.values():
                    for sense in props["sense"]:
                        if name.endswith("-name"):
                            name_senses.append(sense)
                        else:
                            common_senses[sense["id"]] = sense
        elif name != "frames" and not name.startswith("name."):
            common_synsets.update(data)

    # Move the relations stored on the name end back to the common end
    for name, data in files.items():
        if not name.startswith("name."):
            continue
        for synset_id, props in data.items():
            for rel, inverse in INVERSE_SYNSET_RELS.items():
                kept = []
                for target in props.pop(rel, []):
                    if target in common_synsets:
                        add(common_synsets[target], inverse, synset_id)
                    else:
                        kept.append(target)
                if kept:
                    props[rel] = kept
            for rel in SYMMETRIC_SYNSET_RELS:
                for target in props.get(rel, []):
                    if target in common_synsets:
                        add(common_synsets[target], rel, synset_id)
    for sense in name_senses:
        for rel in SYMMETRIC_SENSE_RELS:
            for target in sense.get(rel, []):
                if target in common_senses:
                    add(common_senses[target], rel, sense["id"])
        for rel in list(sense):
            if rel.startswith("is_") and rel.endswith("_of"):
                forward = rel[3:-3]
            elif rel in INVERSE_SENSE_RELS:
                forward = INVERSE_SENSE_RELS[rel]
            else:
                continue
            kept = []
            for source in sense.pop(rel):
                if source in common_senses:
                    add(common_senses[source], forward, sense["id"])
                else:
                    kept.append(source)
            if kept:
                sense[rel] = kept

    # Merge the name files into the noun files
    for name in sorted(n for n in files if n.startswith("name.")):
        noun = files.setdefault("noun." + name[len("name."):], {})
        for synset_id, props in files.pop(name).items():
            props["partOfSpeech"] = "n"
            noun[synset_id] = props
    for name in sorted(n for n in files if is_name_file(n)):
        entries = files.setdefault(name[:-len("-name")].lower(), {})
        for lemma, entry in files.pop(name).items():
            for pos, props in entry.items():
                # `e` becomes `n`, keeping any heteronym number (`e-1`)
                pos = "n" + pos[1:]
                target = entries.setdefault(lemma, {})
                if pos not in target:
                    target[pos] = props
                    continue
                target[pos]["sense"].extend(props["sense"])
                for key in ("form", "pronunciation"):
                    for value in props.get(key, []):
                        add(target[pos], key, value)

    # Rename the `-e` ids
    name_id = re.compile(r"^(\d{8})-e$")

    def rename(value):
        if isinstance(value, str):
            return name_id.sub(r"\1-n", value)
        if isinstance(value, list):
            return [rename(v) for v in value]
        if isinstance(value, dict):
            return {rename(k): rename(v) for k, v in value.items()}
        return value

    return {name: rename(data) for name, data in files.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--names", choices=["exclude", "merged"],
                        required=True)
    parser.add_argument("--input", default="src/yaml")
    parser.add_argument("--output", required=True,
                        help="Folder to write the JSON files to")
    args = parser.parse_args()

    files = load(args.input)
    if args.names == "exclude":
        files = {n: d for n, d in files.items() if not is_name_file(n)}
    else:
        files = merge_names(files)

    os.makedirs(args.output, exist_ok=True)
    for name, data in files.items():
        with open(os.path.join(args.output, name + ".json"), "w",
                  encoding="utf-8") as outp:
            json.dump(data, outp, ensure_ascii=False)


if __name__ == "__main__":
    main()
