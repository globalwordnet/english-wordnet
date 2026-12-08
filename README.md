# Open English Wordnet

Open English Wordnet is a lexical network of the English language grouping words into synsets and linking them according
to relationships such as hypernymy, antonymy and meronymy. It is intended to be used in natural language processing 
applications and provides deep lexical information about the English language as a graph.

Open English Wordnet is a fork of the [Princeton WordNet](https://wordnet.princeton.edu/) developed under
an open source methodology. The quality and veracity of the resource may differ from the Princeton 
Wordnet and we welcome contributions. Contributions to this wordnet may eventually be incorporated into
future releases of Princeton WordNet. Correspondance to previous versions and wordnets in other language is provided
through the [Collaborative Interlingual Index (CILI)](https://github.com/globalwordnet/cili). The Open English Wordnet is available as individual files in [GWN-LMF](http://globalwordnet.github.io/schemas/) format.

Since the 2025 release, Open English Wordnet is also released along with [Open English Namenet](https://github.com/globalwordnet/english-namenet),
which contains a very large number of entries derived from [Wikidata](https://wikidata.org). As such there are three versions of the wordnet available

* **Open English Wordnet**: A wordnet of the common nouns, verbs, adjectives and adverbs.
* **Open English Wordnet Plus**: Also contains a selection of proper nouns from Open English Namenet that have been manually validated. 
    This is based on those in Princeton WordNet 3.1 as well as additional entries added by the Open English Wordnet team.
    These names are maintained in this repository in the `name.*` files and are marked with the part of speech `e`.
* **Open English Namenet**: The full set of proper nouns from Open English Namenet.

## Releases

Open English Wordnet is released through the [Open English Wordnet website](https://en-word.net/). The versions released are

* **2026 Edition** (Released 11th December 2026). [(LMF)](https://en-word.net/static/english-wordnet-2026.xml.gz)
[(JSON)](https://en-word.net/static/english-wordnet-2026-json.zip)
[(RDF)](https://en-word.net/static/english-wordnet-2026.ttl.gz)
[(WNDB)](https://en-word.net/static/english-wordnet-2026.zip)
* **2026 Plus** (Released 11th December 2026). [(LMF)](https://en-word.net/static/english-wordnet-2026-plus.xml.gz)
[(JSON)](https://en-word.net/static/english-wordnet-2026-plus-json.zip)
[(RDF)](https://en-word.net/static/english-wordnet-2026-plus.ttl.gz)
[(WNDB)](https://en-word.net/static/english-wordnet-2026-plus.zip)
* **2025 Edition** (Released 31st December 2025). [(LMF)](https://en-word.net/static/english-wordnet-2025.xml.gz)
[(JSON)](https://en-word.net/static/english-wordnet-2025-json.zip)
[(RDF)](https://en-word.net/static/english-wordnet-2025.ttl.gz)
[(WNDB)](https://en-word.net/static/english-wordnet-2025.zip)
* **2025 Plus** (Released 31st December 2025). [(LMF)](https://en-word.net/static/english-wordnet-2025-plus.xml.gz)
[(JSON)](https://en-word.net/static/english-wordnet-2025-plus-json.zip)
[(RDF)](https://en-word.net/static/english-wordnet-2025-plus.ttl.gz)
[(WNDB)](https://en-word.net/static/english-wordnet-2025-plus.zip)
* **2024 Edition** (Released 1st November 2024). [(LMF)](https://en-word.net/static/english-wordnet-2024.xml.gz)
[(RDF)](https://en-word.net/static/english-wordnet-2024.ttl.gz)
[(WNDB)](https://en-word.net/static/english-wordnet-2024.zip)
* **2023 Edition** (Released 31st October 2023). [(LMF)](https://en-word.net/static/english-wordnet-2023.xml.gz)
[(RDF)](https://en-word.net/static/english-wordnet-2023.ttl.gz)
[(WNDB)](https://en-word.net/static/english-wordnet-2023.zip)
* **2022 Edition** (Released 31st December 2022). [(LMF)](https://en-word.net/static/english-wordnet-2022.xml.gz)
[(RDF)](https://en-word.net/static/english-wordnet-2022.ttl.gz)
[(WNDB)](https://en-word.net/static/english-wordnet-2022.zip)
* **2021 Edition** (Released 9th November 2021). [(LMF)](https://en-word.net/static/english-wordnet-2021.xml.gz)
[(RDF)](https://en-word.net/static/english-wordnet-2021.ttl.gz)
[(WNDB)](https://en-word.net/static/english-wordnet-2021.zip)
* **2020 Edition** (Released 17th April 2020). [(LMF)](https://en-word.net/static/english-wordnet-2020.xml.gz)
[(RDF)](https://en-word.net/static/english-wordnet-2020.ttl.gz)
[(WNDB)](https://en-word.net/static/english-wordnet-2020.zip)
* **2019 Edition** (Released 17th April 2019). [(LMF)](https://en-word.net/static/english-wordnet-2019.xml.gz)
[(RDF)](https://en-word.net/static/english-wordnet-2019.ttl.gz)
[(WNDB)](https://en-word.net/static/english-wordnet-2019.zip)

The size of each resource is as follows

| Edition | Words   | Synsets | Relations |
|---------|---------|---------|-----------|
| 2026+   | 161,925 | 120,579 | 412,661   |
| 2025+   | 161,875 | 120,564 | 419,226   |
| 2024    | 161,705 | 120,630 | 419,168   |
| 2023    | 161,338 | 120,135 | 415,905   |
| 2022    | 161,221 | 120,068 | 386,437   |
| 2021    | 163,161 | 120,039 | 384,505   |
| 2020    | 163,079 | 120,052 | 385,211   |
| 2019    | 160,051 | 117,791 | 378,201   |
| Princeton 3.1 | 159,015 | 117,791 | 378,203 | 

The size of the core resources are as follows

| Edition | Words   | Synsets | Relations |
|---------|---------|---------|-----------|
| 2026    | 136,018 | 107,535 | 348,517   |
| 2025    | 135,969 | 107,519 | 355,064   |

## Usage

### Web interface

The easiest way to explore Open English Wordnet is through the web interface at **<https://en-word.net/>**. You can search for words, browse synsets, and navigate the relation graph without installing anything.

### JSON API

Open English Wordnet also provides a JSON API for programmatic access, documented at **<https://en-word.net/api/docs>**.

### Python (`wn` library)

[`wn`](https://wn.readthedocs.io/en/latest/) is a Python library for working with wordnets programmatically. Install it with pip:

```bash
pip install wn
```

Then download and query Open English Wordnet:

```python
import wn

wn.download("oewn:2025+")

oewn = wn.Wordnet("oewn:2025+")

# look up a word
for synset in oewn.synsets("bank"):
    print(synset.definition())

# find hypernyms
word = oewn.words("dog")[0]
for synset in word.synsets():
    for hypernym in synset.hypernyms():
        print(hypernym.lemmas())
```

Full documentation is at <https://wn.readthedocs.io/en/latest/>.

### Building from source

To compile the YAML source files into a single LMF XML file:

    python scripts/from_yaml.py

This will create a file at `wn.xml` that contains the complete wordnet.

Further conversions are available through the converter [here](http://server1.nlp.insight-centre.org/gwn-converter/).

## Changes

We welcome changes, to make a change please read our [contributing guidelines](CONTRIBUTING.md) 
and make a pull request.

Open English Wordnet is a high-quality resource that acts as a gold-standard for natural language processing,
as such we cannot accept any automatically generated results that have not been manually validated.

Please be aware that we use the [Global WordNet Association LMF](https://globalwordnet.github.io/schemas/) and please read the guidelines for using the [format](FORMAT.md)

## License

Open English Wordnet is released under [CC-BY 4.0](LICENSE.md)

## References

The canonical citation for English Wordnet is:

* John P. McCrae, Alexandre Rademaker, Francis Bond, Ewa Rudnicka and Christiane Fellbaum (2019) [English WordNet 2019 – An Open-Source WordNet for English](https://aclanthology.org/2019.gwc-1.31/). In *Proceedings of the 10th Global WordNet Conference – GWC 2019*, Wrocław

More recent papers describing it include:

* John Philip McCrae, Alexandre Rademaker, Ewa Rudnicka, Francis Bond (2020)
[English WordNet 2020: Improving and Extending a WordNet for English using an Open-Source Methodology](https://aclanthology.org/2020.mmw-1.3/). In *Proceedings of the LREC 2020 Workshop on Multimodal Wordnets (MMW2020)*, Marseille

* John P. McCrae, Michael Wayne Goodman, Francis Bond, Alexandre Rademaker, Ewa Rudnicka, Luis Morgado Da Costa (2020) [The GlobalWordNet Formats: Updates for 2020](https://aclanthology.org/2021.gwc-1.11/). In *Proceedings of the 11th Global Wordnet Conference (GWC2021)*, University of South Africa (UNISA)

It incorporates material from:

* Christiane Fellbaum, editor (1998) *WordNet: An Electronic Lexical Database*. The MIT Press, Cambridge, MA.
* Merrick Choo Yeu Herng and Francis Bond (2021) [Taboo wordnet](https://aclanthology.org/2021.gwc-1.5/). In *Proceedings of the 11th Global Wordnet Conference (GWC2021)*, University of South Africa (UNISA).


## Contributors

* John P. **McCrae**
* Alexandre **Rademaker**
* Ewa **Rudnicka**
* Bernard **Bou**
* Daiki **Nomura**
* David **Cillessen**
* Ciara **O'Loughlin**
* Cathal **McGovern**
* Francis **Bond**
* Eric **Kafe**
* Michael Wayne **Goodman**
* Merrick **Choo** Yeu Herng
* Enejda **Nasaj**
