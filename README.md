# The Sanātana Dharma Compendium

**A Scripture and Practice Bible of Hinduism** — the Veda, the Upaniṣads, the Epics and the Bhagavad Gītā, the Purāṇas, Bhakti, the Āgamas and Tantras, Yoga, Vedānta and Dharma, with a **365-Day Guided Daily Path** and a **Practice Reference Manual**.

First edition, 2027. Dedicated to the public domain under **CC0 1.0 Universal** (see [LICENSE](LICENSE)). Sanātana Dharma Compendium Contributors.

> सत्यं वद । धर्मं चर ॥ — *satyaṃ vada · dharmaṃ cara* — "Speak the truth. Practise dharma." (Taittirīya Upaniṣad 1.11)

## What is in this archive

| Path | Contents |
|---|---|
| [parts/](parts/) | The whole compendium as 33 Markdown files (00 Front Matter, Books 1–31, 32 Back Matter). Every verse, section, practice and glossary term has an HTML anchor, and every cross-reference is a working link. |
| [assets/](assets/) | Three CC0 diagrams (SVG): the streams of scripture and lineage, the families of the divine, and a schematic map of sacred India. |
| [data/compendium.json](data/compendium.json) | Every record of every book with its fields and reference ID, the resolved cross-reference table, the 365-day path, the 60 mantras and the glossary. |
| [data/compendium.db](data/compendium.db) | SQLite database with an FTS5 full-text index (diacritic-insensitive) and the tables "books", "records", "verses", "xrefs", "daily_path", "mantras", "glossary" and "meta". |
| [query.py](query.py) | A small command-line reader for the database (Python 3, standard library only). |

The print-ready, tablet-friendly **PDF** (with clickable contents, bookmarks and cross-references) and the **EPUB 3** edition are built from the same sources and published alongside this archive.

## Contents

| Part | Books |
|---|---|
| Front Matter | How to use the compendium, Sanskrit pronunciation, note on restored passages, timeline, the six darśanas, introductions to the nine Parts |
| I · Śruti I: The Veda | 1 Ṛg Veda · 2 Sāma Veda · 3 Yajur Veda (Vājasaneyi) · 4 Atharva Veda |
| II · Śruti II: The Upaniṣads | 5 The thirteen Principal Upaniṣads · 6 Yoga and Renunciation Upaniṣads |
| III · Itihāsa: The Epics | 7 Mahābhārata · 8 Bhagavad Gītā (complete, 700 verses) · 9 Rāmāyaṇa |
| IV · Purāṇa and Bhakti | 10 Bhāgavata tradition · 11 Viṣṇu Purāṇa · 12 Nārada Bhakti Sūtras · 13 Kabīr and Rāmakṛṣṇa |
| V · Śaiva and Śākta | 14 Śiva · 15 Devī Māhātmya · 16 Devī Bhāgavata and Devī Gītā · 17 Tantra (Mahānirvāṇa, Ṣaṭ-cakra-nirūpaṇa, Lalitā Sahasranāma, Hymns to the Goddess) · 18 Vijñāna Bhairava (112 dhāraṇās) |
| VI · Yoga | 19 Sāṅkhya · 20 Yoga Sūtras · 21 Haṭha Yoga Pradīpikā · 22 Gheraṇḍa Saṃhitā · 23 Śiva Saṃhitā |
| VII · Vedānta | 24 Brahma Sūtras · 25 Vivekacūḍāmaṇi |
| VIII · Dharma and Daily Life | 26 Laws of Manu · 27 Śāṅkhāyana Gṛhya Sūtra · 28 Garuḍa Purāṇa · 29 Sacred Geography |
| **★ IX · The Practice Guide** | **30 The 365-Day Guided Daily Path · 31 The Practice Reference Manual** |
| Back Matter | Diagrams · Glossary (840 terms) · Index of the 60 mantras · 2027 Festival Calendar · Mahābhārata concordance (Ganguli / Critical Edition) · CC0 license and the provenance of all 67 sources |

**By the numbers:** about 1.59 million words · 15,814 verse records (54 restored verses that Victorian translators had cut, bowdlerised or left in Latin) · 578 chapters · 365 days · 320 practice entries · 60 core mantras · 453 Devanagari mantra and hymn blocks · 840 glossary terms · 3,088 cross-references, all resolved.

## Reference IDs

The same ID addresses a passage in every format: a link in the PDF and EPUB, an anchor in the Markdown, a key in the JSON and SQLite.

| Reference | Meaning | ID |
|---|---|---|
| RV 10.129.1 | Ṛg Veda 10.129.1, the Hymn of Creation | rv-10-129-1 |
| BG 2.47 | Bhagavad Gītā 2.47 | bg-2-47 |
| PG-D W12.3 | Daily Path, week 12, day 3 | pgd-w12-d03 |
| PG-R §M-14 | Reference Manual, mantra 14 | pgr-m-14 |

## Using query.py

    python3 query.py day 1              # today's step on the 365-day path
    python3 query.py ref "BG 2.47"      # any verse, section or practice
    python3 query.py search prāṇāyāma   # full-text search; "pranayama" works too
    python3 query.py mantra 2           # the Gāyatrī, in Devanagari, IAST and English
    python3 query.py glossary kundalini # glossary lookup, diacritics optional

Or open the database directly:

    sqlite3 data/compendium.db "SELECT anchor, snippet(fts,3,'[',']','…',12) FROM fts WHERE fts MATCH 'turiya' LIMIT 5;"

## Sources and license

The historical translations were published before 1931 and are in the public domain in the United States. Censored passages were restored from the Sanskrit or from literal translations and are marked ⟨restored⟩, each with a note. New translations, all editorial matter, the Practice Guide, the glossary, the diagrams and the back matter are dedicated to the public domain under CC0 1.0. The full list of sources, with translators, dates, public-domain status and the digital archives they came from, is in the Back Matter ([parts/32-back-matter.md](parts/32-back-matter.md#bm-license)).

The practice material records tradition and offers a guide to gentle practice. It is not medical or psychological advice; read the cautions in each Reference Manual entry before attempting breath retention, cleansing or kuṇḍalinī practices.
