---
title: "report-testing"
updated: "2026-12-25"
doc-id: "mb-b95b054b"
type: record
aliases: ["mb-b95b054b"]
---
# Testing report

**Verdict: documents are checked; no app behaviour is proven, because nothing is built.**

Tests written and not run: 1,647. None counts as passed. The per-project numbers below overlap, because projects share features.

## Shared library

- Full: 49 of 49 shared features read; standards, decisions, specifications, security and test documents read.
- Full: links, all documents; schema, 187 tables; 955 rules, each with a written test.
- Full: the test runtime and templates, 9 of 9 tests on a throwaway app. The code checker caught every planted fault.
- Partial: Cupcake rules, two of 11 faults checked. Email stand-in not tried with Amazon's library.
- Secrets: the only hits are Anvil's own example files. **Confidence: MEDIUM**, because each document was read once.

## Mybizz-CS

- Full: 53 of 53 features; 3 of 3 apps validate; 1,153 tests written, not run.
- Code checker, passed / failed / to review / not applicable (46 checks): App 1 35/5/2/4, App 2 34/4/0/8, App 3 34/4/0/8.
- Not tested: App 1's earlier tests. One needs a library that is not installed; one needs the private settings file and creates users.
- Secrets: none in history. App 1 has two local files with key-like text, both kept out of GitHub.
- **Confidence: MEDIUM**, because the earlier code is replaced by a new run.

## Mybizz-FDA

- Full: 28 of 28 features; 3 of 3 apps validate; 625 tests written, not run.
- Code checker, passed / failed / to review / not applicable (46 checks): App 1 32/7/0/7, App 2 34/4/0/8, App 3 34/4/0/8.
- Not tested: anything that needs built code or an outside company.
- Secrets: none.
- **Confidence: MEDIUM**, because nothing is built.

## Mybizz-Subs

- Full: 53 of 53 features; 3 of 3 apps validate; 1,194 tests written, not run.
- Code checker, passed / failed / to review / not applicable (46 checks): App 1 34/5/0/7, App 2 34/4/0/8, App 3 34/4/0/8.
- Not tested: anything that needs built code or an outside company.
- Secrets: none.
- **Confidence: MEDIUM**, because nothing is built.

## Mybizz-Ecom

- Full: 59 of 59 features; 3 of 3 apps validate; 1,250 tests written, not run.
- Code checker, passed / failed / to review / not applicable (46 checks): App 1 33/6/0/7, App 2 35/3/0/8, App 3 34/4/0/8.
- Not tested: anything that needs built code or an outside company.
- Secrets: none now. The library's history holds example keys from removed third-party documents.
- **Confidence: MEDIUM**, because nothing is built.

## Mybizz-Mgmt

- Full: 18 of 18 features; 1 of 1 app validates; 314 tests written, not run.
- Code checker, passed / failed / to review / not applicable (46 checks): 33/6/0/7.
- Not tested: anything that needs built code or an outside company.
- Secrets: none.
- **Confidence: MEDIUM**, because its scope changes after the four products.

## Code checker failures

All are in starter files or earlier code: standard tables missing, one package without a fixed version, sign-in settings, untranslated words, and in Mybizz-CS App 1 two money tables linked to bookings.
