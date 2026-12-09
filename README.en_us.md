# Church History Network, c. 200–1530

[简体中文](README.md) | **English**

> Because AI was heavily involved in producing this content, much of the wording reads like AI writing. The author is correcting it by hand, entry by entry, and checking sources widely.

A searchable database of church history: it connects the **people, events, intellectual relations and reading history** of the Latin and Eastern churches between about 200 and 1530 into one network, and gives primary sources, scholarship and a reliability rating for every record.

> The content is in Chinese. The structure, field descriptions and controlled vocabularies are bilingual (Chinese / English).

## At a glance

| | count |
|---|---|
| people | 858 (843 with a Wikidata QID) |
| events | 845 |
| personal connections | 512 |
| topics | 119 (10 domains) |
| topic-based lines of intellectual transmission | 416 |
| positions | 667 (278 people, 113 topics) |
| evidence for transmission and positions | 1,073 (0 checked by a person) |
| event-to-event links | 875 |
| people in events | 1,011 |
| life and thought stages | 3,588 |
| itinerary points | 5,402 |
| works | 1,027 |
| group and institutional readers | 403 |
| reading records | 3,311 |
| records left by persons | 247 |
| scholarship entries | 3,018 |
| places | 1,486 |
| portraits | 897 (471 people) |

Five eras: Patristic (303–590) · Monastic (590–1050) · Reform and papal power (1050–1300) · Crisis (1300–1450) · Eve of the Reformation (1450–1517).

## Browse

Open the [GitHub Pages site](https://hirobumichen.github.io/Visualize_Theologian/), or `site/index.html` locally. Switch between the event network, the intellectual network and reading history; views include a timeline, genealogy (a mind map with an immersive reading mode), a between-traditions matrix, a map and a table. The intellectual network can be filtered by topic; a topic’s panel shows its definition, a comparison of positions and the lines of transmission. Under Settings (top right) the header can auto-hide and details can open in a popover.

**English interface (beta):** use the 中文 / English / 中 / EN switch at the top, or open [the English page](https://hirobumichen.github.io/Visualize_Theologian/site/?lang=en) directly. Names, titles, places, categories, relations and event titles are in English; biographies, accounts and source notes are still in Chinese (shown in gray). Most English forms are unreviewed AI drafts and are marked **MT**. Conventions and files: [docs/translation.md](docs/translation.md).

Local preview: run `python3 -m http.server` in the repository root, then open <http://localhost:8000/site/>.

## Data

| path | contents |
|---|---|
| `data/csv/` | 15 tables, UTF-8 CSV, English headers |
| `data/church_history.sqlite` | the same tables plus three views |
| `data/en/` | English names and labels (people, works, places, vocabulary, event titles) with review status |
| `data/portraits.csv` | portrait list with author, license and Commons link |
| `site/` | web page, page JSON and portrait images |
| `workspace/` | build sources, rulings and scripts |
| `docs/` | schema, vocabulary, method, portrait credits |

- Schema: [docs/schema.md](docs/schema.md)
- Vocabulary: [docs/vocabulary.md](docs/vocabulary.md)
- Method, use of AI and review: [docs/method.md](docs/method.md)
- Portrait credits: [docs/portraits.md](docs/portraits.md)
- English layer: [docs/translation.md](docs/translation.md)

Example query (SQLite): who read Boethius' *Consolation of Philosophy*

```sql
SELECT r.year, r.mode, COALESCE(p.name, rd.name) AS reader, r.source
FROM reading r
JOIN work w ON w.id = r.work
LEFT JOIN person p ON p.id = r.reader
LEFT JOIN reader rd ON rd.id = r.reader
WHERE w.title LIKE '%哲学的慰藉%'
ORDER BY r.year;
```

## Reliability

- Each record gives primary-source references (work and chapter) and scholarship where possible.
- Every record has a reliability rating in the field `certainty`. The stored values are in Chinese:

  | value in data | meaning |
  |---|---|
  | `确` | established |
  | `史料` | attested in sources |
  | `有争议` | disputed |
  | `推测` | conjectural |

- Two inline markers in the text flag references not yet checked against the original: `〔出处待核〕` (source to be verified) and `〔章次存疑〕` (chapter number uncertain).
- The intellectual network has three kinds of record: personal connections, topic-based lines of transmission (inherits, develops, revises, criticizes, cites) and each person’s positions. Similar positions do not imply influence; without evidence of reception, positions are only set side by side.
- Each piece of evidence for transmission and positions carries a verification status. **No record has yet been checked by a person.** “AI辅助核对” (AI-assisted check, 852 records) means an AI read the relevant passage of the original or a reliable translation and matched the content; it is not human verification. “仅完成出处定位” (reference located, 218 records) means only that the reference was found. See [docs/method.md](docs/method.md).
- Links are directed: `src → dst` means how dst treated src (teacher → pupil, criticised → critic).
- The data went through blind review and a three-round full review (about 2,500 rulings). Entries still lacking evidence after re-checking were deleted.

## Use of AI

The data was drafted by an AI system (Anthropic's Claude) under the editor's direction, and largely reviewed by independent AI sessions. Inclusion rules, naming conventions and decisions on doubtful entries were made by the editor. Errors remain possible; for any specific fact, rely on the sources cited. See [docs/method.md](docs/method.md).

## Related projects

This is a survey and index layer, not an exhaustive prosopography. Wikidata QIDs allow linking to specialist resources such as
[PASE](https://pase.ac.uk), [PBW](https://db.pbw.kcl.ac.uk), Germania Sacra, [RAG](https://rag.badw.de), [Cult of Saints in Late Antiquity](https://www.sds.ox.ac.uk/cult-saints-late-antiquity), [Syriaca.org](https://syriaca.org), [Mapping Manuscript Migrations](https://repository.upenn.edu/mss_sims/vol6/iss1/5), Schoenberg Database of Manuscripts, and [Clavis Clavium](https://about.brepolis.net/2025/03/12/clavis-clavium-has-been-updated/).

## Licenses

| item | license |
|---|---|
| data and docs | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see [LICENSE-DATA.md](LICENSE-DATA.md) |
| code (`workspace/gen/`, `site/index.html`) | MIT, see [LICENSE](LICENSE) |
| portraits | each keeps its Wikimedia Commons license, see [docs/portraits.md](docs/portraits.md) |
| base map | Natural Earth, public domain |
| Wikidata IDs | CC0 |

## How to cite

See [CITATION.cff](CITATION.cff). For example:

> Hirobumichen. *Church History Network, c. 200–1530* (《教会史网络（约 200–1530）》). Version 1.0, 2026. https://github.com/Hirobumichen/Visualize_Theologian

## Corrections and suggestions

Corrections and suggestions are welcome. Use the report link at the bottom of each record on the page, or open an [Issue](https://github.com/Hirobumichen/Visualize_Theologian/issues) with a template. Please include a source (chapter of the primary source, or page of the study). See [CONTRIBUTING.md](CONTRIBUTING.md), [known issues](docs/known-issues.md) and the [changelog](CHANGELOG.md).
