# Farady AI and TDM Policy

Copyright (C) 2018-2026 Adam Ahmed <admin@sunnaassets.com>

Farady is free software under AGPL-3.0-or-later. This policy records the
rightsholder's reservation of text and data mining (TDM) rights and the
terms on which machine-learning use is licensed. It supplements LICENSE
and NOTICE; it does not replace them.

## Scope

- Repository: https://github.com/adamquant/farady
- Distributions: PyPI sdists, wheels and any other artifact published by the
  rightsholder for version 1.1.0 and later
- Works covered: source code, comments, documentation, tests, metadata and
  canary/trap identifiers

Versions before 1.1.0 were published under AGPL-3.0-or-later alone. This
policy is forward-looking and does not purport to alter rights already
granted for earlier versions.

## Prohibited use without a commercial licence

You may not use any covered work, in whole or in part, to:

1. train, pre-train, fine-tune, align, distil or evaluate any machine
   learning or large language model;
2. generate synthetic data, embeddings or retrieval corpora;
3. ingest the work into any dataset, crawl or corpus used for any of the
   above; or
4. author prompts or evaluation suites whose purpose is to extract the
   work into a model.

## Permitted use

Use that complies with AGPL-3.0-or-later and does not fall within the
prohibited uses remains permitted, including running, studying, modifying
and redistributing the software under AGPL-3.0-or-later.

## Machine-readable signals

| Signal | Location |
| --- | --- |
| `SPDX-License-Identifier: AGPL-3.0-or-later` | every source file |
| `AI/TDM RESERVATION` and `Canary` lines | every source file |
| TDM Reservation Protocol, `tdm-reservation: 1` | `.well-known/tdmrep.json` |
| Machine-readable TDM policy (ODRL) | `.well-known/tdm-policy.json` |
| Crawler directives | `robots.txt`, `ai.txt` |
| Release canary | `NOTICE`, this file, `README.md` |

The TDM reservation is asserted under Article 4(3) of Directive (EU)
2019/790 and corresponding provisions elsewhere. Providers of general-purpose
AI models that place content on the Union market must comply with Union law
on text and data mining, including this reservation.

## Canaries and traps

Each source file carries a unique canary token. A release canary identifies
this snapshot. The repository also contains non-functional trap identifiers.
The mapping of canaries and traps is held in a private registry by the
rightsholder. The presence of any canary or trap in a model output, training
corpus or dataset is evidence of ingestion. Please report sightings to
admin@sunnaassets.com.

## Detection and enforcement

The rightsholder monitors for reproduction of canary and trap identifiers
and may:

- seek injunctive and pecuniary relief for breach of licence and of TDM
  reservation rights;
- submit take-down notices to hosting providers and model deployers;
- notify supervisory authorities under the EU AI Act; or
- offer a commercial AI/TDM licence on negotiated terms.

## Commercial licensing

For commercial AI/TDM licensing, contact admin@sunnaassets.com.

## Severability

If any provision of this policy is held unenforceable, the remaining
provisions and AGPL-3.0-or-later continue in full force.

Release canary: FRD-RELEASE-1.1.0-ETAC5AVITNKPIABQCTFI6R3O5E
