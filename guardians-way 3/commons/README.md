# How harms were found: a library of algorithmic investigations

Most of what we know about harmful algorithms, we know because someone went looking. A journalist filed a freedom of information request. A frontline worker noticed the same families being flagged again and again. A group of parents asked why the school's system treated their children differently.

This folder collects those investigations. It does not only record *that* a harm happened. It records *how* it was found, so that community groups, small organizations and journalists can learn the methods and use them on the systems that touch their own lives.

**Status:** draft, December 2026. 39 cases. Anything marked `[to check]` still needs to be confirmed against the source.

## How this differs from other databases

- **Incident databases** (the AI Incident Database, the AIAAIC Repository) record that a harm happened.
- **Algorithm registers** (government registers, Eticas Foundation's OASI) record which systems exist, often in the operator's own words.
- **This library** records the investigation itself: who looked, which methods they used, what evidence they found and what changed afterwards. Where those other databases have an entry, a case here can link to it.

## What counts as an investigation

A case belongs here when a person or group outside the organization running the system (journalists, an NGO, researchers, the people affected, their lawyers) gathered evidence about a real, deployed system and published what they found. Opinion pieces, general research on bias and company announcements stay in the resource library, not here.

## Fields

| Field | What it holds |
|---|---|
| `id` | A short, stable identifier |
| `case` | The name the investigation is known by |
| `system` | What the system does |
| `operator` | Who runs it |
| `country`, `sector` | Where, and in which area of life |
| `year_reported` | When the investigation was published |
| `harm` | Who was harmed, and how, in plain words |
| `investigated_by` | Who did the investigation |
| `investigator_type` | Journalists, NGO, researchers, people affected, lawyers, parliament |
| `methods` | How the evidence was gathered (see the list below) |
| `outcome` | What changed afterwards, if anything |
| `sources` | Links, separated by a vertical bar |
| `status` | Draft, checked, or a seed entry with a full risk assessment |

## Methods used so far

These are the building blocks a community group can learn and reuse:

- **Freedom of information and right to information requests**: asking the operator for documents, data or code.
- **Statistical analysis of outcome data**: checking who is flagged, denied or scored, and comparing groups.
- **Access to the model or source code**, then testing or reconstructing it.
- **Black-box testing**: feeding the system test cases and watching what comes out.
- **Interviews** with the people affected and with frontline workers.
- **Technical review of an app** or its components.
- **Whistleblower and internal documents.**
- **Legal challenge**: using the courts to get information or stop a system.
- **Benchmark audits**: building a fair test set and measuring performance across groups.

Each method will link to a step in the kit, so that the story of how a harm was found becomes a test someone else can run.

## How to contribute

Open an issue or a pull request with a new case or a correction. Please add at least one source that anyone can open without logging in, and write the summary in your own words rather than copying the article.

## Licence

The descriptions in this folder are shared under CC BY-SA 4.0, like the rest of the written material in this repository. The linked articles and reports belong to their authors.
