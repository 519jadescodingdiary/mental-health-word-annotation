# How are mental-health words used? A pilot annotation study

Words like *depressed*, *depression*, *panic* and *anxious* have a clinical meaning, an everyday emotional meaning and meanings that have nothing to do with feelings (*depressed prices*, *the Great Depression*, *anxious to sign a deal*). This pilot asks two questions:

1. Can a short codebook separate these uses reliably?
2. Does a large language model (LLM) read them the same way as a human annotator?

## Design

| Step | What | Where |
|---|---|---|
| Items | 60 sentences, 15 per word, sampled with a fixed seed from two public corpora (Brown Corpus, Reuters-21578); proper names such as the surname *Panic* excluded | `scripts/01_sample_items.py`, `data/items.csv` |
| Codebook | 4 labels (CLINICAL, EVERYDAY, NONEMOTIONAL, UNCLEAR), 5 decision rules, confidence 1-3 | `codebook.md` |
| Annotation | Web interface in [Potato](https://github.com/davidjurgens/potato), target word in bold | `potato/config.yaml` |
| Re-test | 20 of the items (5 per word) re-annotated later in a new order, blind to the first answers | `potato_retest/` |
| LLM labels | Same codebook given to an LLM as the prompt | `scripts/03_llm_labels.py` |
| Analysis | Raw agreement, Cohen's kappa, Krippendorff's alpha, confusion tables, agreement per word, list of disagreements | `scripts/04_agreement.py` |

This is a single-annotator pilot. It measures **intra-annotator reliability** (the same person, twice) and **human-LLM agreement**. It does not measure agreement between different human annotators; adding a second annotator is the obvious next step and needs no code changes (each Potato user gets their own file).

## Results

Full output: `results/report.md` (pilot, codebook v1) and `results/report_v2.md` (codebook v2 round).

### Pilot (codebook v1, 60 items)

| Comparison | Items | Raw agreement | Cohen's kappa | Krippendorff's alpha |
|---|---|---|---|---|
| Same annotator, first pass vs. re-test | 20 | 70% | 0.45 | 0.45 |
| Human vs. LLM | 60 | 73% | 0.52 | 0.51 |

- *depressed* and *depression* were easy: 100% agreement in both comparisons.
- *anxious* was hardest: 33% human–LLM agreement. 9 of the 16 human–LLM disagreements were "anxious to + verb" (e.g. "anxious to help"), which I labelled EVERYDAY and the codebook rule labelled NON-EMOTIONAL.
- *panic* was unstable between EVERYDAY and CLINICAL, and between people panicking and organisations making hasty decisions.

### Codebook v2 round (anxious and panic, 30 items)

Changes are listed in the changelog at the end of `codebook.md` (v1 is kept as `codebook_v1.md`). I re-annotated the 30 items in a new random order, and the LLM labelled them again with the v2 codebook.

| Comparison (same 30 items) | Raw agreement | Cohen's kappa |
|---|---|---|
| Human vs. LLM, codebook v1 | 47% | 0.18 |
| Human vs. LLM, codebook v2 | 80% | 0.63 |

- Agreement rose to 80% for both *anxious* and *panic*.
- I changed 16 of my 30 labels under v2, mostly "anxious to" from EVERYDAY to NON-EMOTIONAL, and *panic* away from CLINICAL.
- Three of the six remaining disagreements are CLINICAL vs. EVERYDAY in research or case-report sentences ("highly anxious children", "Mrs. B."). The CLINICAL boundary is the next thing to fix.

Caveat: I had seen these sentences before, so part of any change may come from memory, not from the clearer rules. A second, independent annotator would be the proper test.

## Run it

```bash
pip install -r requirements.txt
bash scripts/00_get_corpora.sh          # downloads Brown and Reuters (NLTK data, from GitHub)
python scripts/01_sample_items.py       # writes data/items.csv and the Potato data files

# annotate all 60 items (open http://localhost:8000, log in with any name)
cd potato && potato start config.yaml -p 8000

# a few hours later, re-annotate the 20 re-test items (http://localhost:8001)
cd potato_retest && potato start config.yaml -p 8001

python scripts/02_collect_labels.py     # Potato logs -> labels/*.csv
python scripts/03_llm_labels.py --print-prompt > prompt.txt   # or set ANTHROPIC_API_KEY and pass --model
python scripts/04_agreement.py --human labels/potato__<name>.csv \
    --retest labels/potato_retest__<name>.csv --llm labels/llm.csv

# codebook v2 round: re-annotate the 30 anxious and panic items (http://localhost:8002)
cd potato_v2 && potato start config.yaml -p 8002
python scripts/02_collect_labels.py
python scripts/03_llm_labels.py --print-prompt --terms anxious panic > prompt_v2.txt   # save answer as labels/llm_v2.csv
python scripts/04_agreement.py --human labels/potato__<name>.csv --llm labels/llm.csv \
    --human-v2 labels/potato_v2__<name>.csv --llm-v2 labels/llm_v2.csv
```

## Data and ethics

All sentences come from published, public corpora (1961 American texts and 1987 news wire). No social-media posts, no personal data. Mental-health language is sensitive, so the study deliberately avoids text written by individuals about themselves.

## Files

```
codebook.md                 annotation rules (v2)
codebook_v1.md              annotation rules used in the pilot
data/items.csv              the 60 items with source and document id
potato/                     main annotation project (60 items)
potato_retest/              re-test project (20 items, new order)
potato_v2/                  codebook v2 round (30 anxious and panic items, new order)
scripts/00-04               the pipeline, in order
labels/                     one CSV per annotator and one for the LLM (created by the pipeline)
results/report.md           pilot agreement statistics and disagreements (created by the pipeline)
results/report_v2.md        codebook v2 comparison (created by the pipeline)
```
