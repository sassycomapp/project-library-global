---
title: "spec-search-lexicon"
doc-id: "mb-5968d66d"
updated: "2026-12-31"
type: specification
tags: ["documents"]
aliases: ["mb-5968d66d"]
---
# How to Word a Search

GBrain finds a document by the words in its text and by their meaning. A search worded as the documents are worded puts the right document at the top. This document gives the method and the words. The Librarian reads it before every search; so does any agent that searches GBrain.

## The method

1. **Know the document's name or `doc-id`?** Do not search. Open the file. `python3 /mnt/c/mybizz/scripts/map-links.py mb-xxxxxxxx` gives the file of a `doc-id`, and the documents linked to it.
2. **Replace the everyday words** with the documents' words, from the table below. Keep an everyday word that the documents use too.
3. **Search with 3 to 8 words that name the subject**, not with a whole question: `refund cancellation booking policy`, not "what happens when somebody wants their money back".
4. **Name the types wanted** in `types`, from the table "Types". The result is then a real document, with its own text and address. GBrain also holds `atom` and `concept` pages: short summaries that its Dream Cycle made from some of the documents. They can be older than the document they came from, so they are never quoted as a source.
5. **Use the tool `search`.** The tool `query` is not used: it pays an outside AI to reword the question, which this document does at no cost.
6. **Open the file** that the result names. GBrain only leads to it.
7. **Nothing useful found?** Search once more with other words from the same row. Then search without `types`, which also searches the summaries; a summary is a lead, and the document it came from is opened and confirmed. Then follow the links with `map-links.py`. Then state that no source was found.

## The words

The words on the right are in the order of how many documents hold them.

| Said in everyday words | Words the documents use |
|---|---|
| two-step login | second factor; two-factor; TOTP |
| log in, get in | sign in |
| who may do what | role; permission; RBAC |
| look and feel, style | theme; palette; Material 3 |
| colours | colour; palette |
| pop-up | alert; dialog |
| small help text | tooltip |
| help button | help video |
| undo, go back | restore; rollback |
| safe copy | backup; recovery |
| parcel, delivery | shipping; courier; shipment |
| disputed card payment | dispute; chargeback |
| money back | refund |
| bill | invoice |
| monthly payment | subscription; plan |
| diary | availability; calendar |
| appointment | booking; appointment |
| did not turn up | cancellation; no-show |
| message sent beforehand | reminder; notification |
| newsletter | campaign; marketing email; newsletter |
| star rating | review; testimonial |
| shop | store; checkout |
| shop's list of goods | store; inventory |
| basket | checkout; cart |
| what is in stock | inventory; stock |
| coupon, special offer | discount; voucher |
| customer wants to be deleted | GDPR; erasure |
| how long data is kept | retention |
| private details | privacy; personal data |
| keys and passwords of services | secret; vault; credential; API key |
| hackers | threat; attack |
| watching for errors | monitoring; error log; observability |
| crash, being down | incident; outage |
| slow | performance; latency |
| going live | release; deployment |
| the client's own copy of the app | client instance; clone |
| the data tables | table; schema; migration |
| what things are called | glossary; nomenclature |
| other languages | locale; language; translation |
| name of a screen part, element name | component name; prefix |
| text alternative for a picture | alt_text; Image |
| telephone answering | voice; telephone |
| chatbot | assistant; AI assist |
| pictures | image; media |
| where files are kept | R2; bucket |
| web page | website; landing page |
| job, piece of work | ticket; issue |
| sign-off | approval; gate; planned stop |
| how it is proved | test; acceptance criteria |
| the second brain | GBrain |
| the rules engine | Cupcake; policy |
| the link checker | commit hook; `mb-doc-check` |

A word is added when a search fails because of its wording. The right-hand word must be one the documents hold, counted in the files or in GBrain's index, never guessed.

## Types

The types, and the folders they come from, are set in [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md).

| The question is about | `types` |
|---|---|
| What must be obeyed (the rules of one feature, such as sign-in, are in its `feature` documents) | `policy`, `specification`, `standard`, `security-rule`, `decision`, `feature` |
| What a feature does, and how it is tested | `feature`, `test` |
| How Anvil works | `manual-page` |
| How PDLF works | `step`, `system`, `procedure` |
| One project | `project`, `ticket`, `feature`, with the project's source in `source_id` |
| Prices, plans, clients, publicity | `business`, `marketing` |
| What was discussed, decided, done or planned earlier | `record`, `decision` |
| Anything, when the kind of document is not known | `policy`, `specification`, `standard`, `security-rule`, `decision`, `feature`, `test`, `manual-page`, `step`, `system`, `procedure`, `project`, `ticket`, `business`, `marketing`, `template`, `record` |

## Links

- **Governs:** [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md) (types, tags and names).
- **Uses:** [[[mybizz-config-docs:gbrain/gbrain-reference]]](C:/mybizz/mybizz-config-docs/gbrain/gbrain-reference.md) (the search commands); [[[default:specifications-global/glossary]]](C:/dev/project-library-global/specifications-global/GLOSSARY.md) (the business terms); [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md) (common names).
- **Topics:** documents.
