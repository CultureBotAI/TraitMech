# EVADES Bacterial Defense And Viral/MGE Anti-Defense Traits (v612)

## Context And Scope

Propose **32 microbiology classes** (`METPO:1068900`–`METPO:1068931`) lifting local
TraitMech identifiers `traitmech:000736`–`traitmech:000767` (`PROPOSED`, `CLASS`)
derived from the EVADES reconciliation of issue [#2109](https://github.com/CultureBotAI/TraitMech/issues/2109)
(*EVADES: Encyclopedia of bacterial virus anti-defense systems*, Murtazalieva et al.,
*Protein Science* 2027, `DOI:10.1002/pro.70888`, `PMID:43136244`, `PMC13836300`).

Rather than ingesting EVADES's 268 individual protein/ORF rows as TraitRecords (which
belong to protein-level catalogs, not organism/MGE traits), this cohort lifts two
complementary sets of reusable microbiology traits:

1. **Six missing prokaryotic defense and genomics classes** (`METPO:1068900`–`METPO:1068905`,
   lifting `traitmech:000736`–`traitmech:000741`): `toxin-antitoxin system`,
   `Phd-Doc system`, `LsoAB system`, `O-antigen-mediated phage resistance`,
   `Lon-mediated antiviral defense`, and `RecBCD-mediated phage defense`.
2. **Twenty-six viral and mobile-genetic-element anti-defense classes**
   (`METPO:1068906`–`METPO:1068931`, lifting `traitmech:000742`–`traitmech:000767`):
   the umbrella class `anti-defense system`, eight mechanistic-strategy and
   multicomponent classes (`phage DNA modification anti-defense`,
   `host-defense signaling-molecule depletion or sequestration anti-defense`,
   `host-defense post-translational inactivation anti-defense`,
   `co-injected DNA-shielding anti-defense`, `anti-PrrC tRNA repair system`,
   `NAD+ reconstitution anti-defense system`, `phage tRNA replenishment anti-defense`,
   `broad-spectrum anti-defense system`), and seventeen multi-source target-family
   classes (`anti-CRISPR system`, `anti-restriction-modification system`,
   `anti-CBASS system`, `anti-Thoeris system`, `anti-toxin-antitoxin system`,
   `anti-BREX system`, `anti-Gabija system`, `anti-Retron system`,
   `anti-RecBCD system`, `anti-SOS response system`, `anti-Pycsar system`,
   `anti-DSR system`, `anti-Lon counter-defense system`, `anti-RexAB system`,
   `anti-dGTPase system`, `anti-SpbK system`, and `anti-OLD exonuclease system`).

Every proposed class is backed by at least two independent peer-reviewed journal
publications with verbatim contiguous source quotes verified against PubMed /
Europe PMC. Single-study, preprint-only, paywalled-only, and uncharacterized
unknown-MoA EVADES entries (such as `TerI`/`anti-TerI`, `anti-Gasdermin`,
`anti-Zorya`, `anti-Hachiman`, `anti-Dnd`, `anti-Avs`, `anti-Druantia`, `DRT`,
`Septu`, `AbiH`, `AbiU`, `NLR/bNACHT`, `Tmn`, `hhe`, `Sir2+HerA`, `Ugi`, and
`Gnarl1-3`) are documented and deferred in
[reports/evades_2026_reconciliation.md](../../reports/evades_2026_reconciliation.md).
(`anti-RexAB system`, `traitmech:000764`, is admitted despite EVADES labeling
`rIIA`/`rIIB` molecular MoA as `unknown`, because classical multi-study
peer-reviewed genetics establishes T4 `rIIA`/`rIIB` counter-exclusion of lambda
RexAB.)

| Scope | Classes | Predicates | Enum Lifts |
|---|---:|---:|---:|
| A: EVADES microbiology traits (`traitmech:000736`–`traitmech:000767`) | 32 | 0 | 0 |
| B: causal predicates | 0 | 0 | 0 |
| C: schema enums | 0 | 0 | 0 |

## Hierarchy Decisions

- **`toxin-antitoxin system` (`METPO:1068900`)** is placed directly under active
  METPO `quality` (`METPO:1000188`), matching `phage defense system` and `mobile
  genetic element`, because toxin-antitoxin modules mediate plasmid maintenance,
  growth arrest, and antiphage abortive infection rather than exclusively phage
  defense. `Phd-Doc system` (`METPO:1068901`) and `LsoAB system` (`METPO:1068902`)
  are placed under `METPO:1068900`.
- **`O-antigen-mediated phage resistance` (`METPO:1068903`)**,
  **`Lon-mediated antiviral defense` (`METPO:1068904`)**, and
  **`RecBCD-mediated phage defense` (`METPO:1068905`)** are placed under active
  METPO `phenotype` (`METPO:1000059`), matching `antibiotic resistance` and
  `bacterial flagellar filament internalization`, because they represent physiological
  defense functions of bacterial envelope glycans and conserved housekeeping cellular
  machinery rather than dedicated defense-island loci.
- **`anti-defense system` (`METPO:1068906`)** is placed directly under active METPO
  `quality` (`METPO:1000188`), paralleling `phage defense system` (`traitmech:000209`,
  proposed `METPO:1016300` in v86) and `mobile genetic element` (`traitmech:000089`).
  All 25 strategy and target-family anti-defense subclasses
  (`METPO:1068907`–`METPO:1068931`) have `SC % = METPO:1068906`.
- **Non-disjoint axes:** Mechanistic-strategy anti-defense classes and target-family
  anti-defense classes are complementary, non-disjoint classifications; no pairwise
  disjointness axioms are asserted.
- **No deprecated METPO reactivation:** Ignored-and-hidden searches across
  `data/raw/metpo.owl` confirmed no active exact equivalents exist; obsolete terms
  (`METPO:1000237` obsolete phage defense, `METPO:1000165` obsolete interaction with
  a phage, `METPO:1000266` obsolete resistance mechanism, `METPO:1000309` obsolete
  toxin) are neither reactivated nor asserted as exact xrefs.

## ID Space, Subset, And Reservation Evidence

- **Local TraitMech IDs:** `traitmech:000736` through `traitmech:000767` (32 new IDs,
  continuing after live max `traitmech:000735` on `origin/main`).
- **METPO placeholder block:** Cohort `proposals/metpo_traitmech_v612/` reserves
  `METPO:1068900`–`METPO:1068999` (continuing after `proposals/metpo_traitmech_v611/`
  block `METPO:1068800`–`METPO:1068899`), populating `METPO:1068900`–`METPO:1068931`
  (32 classes; `METPO:1068932`–`METPO:1068999` remain unused buffer within this cohort).
- **Subset tag:** `metpo_traitmech_2026_12`.
- **Reservation check (`2026-12-10`):** Verified live against `origin/main`
  (`664f5de69dcfc2125e84653a9ca1ebd835436b36`), all 25 open/draft PRs in
  `CultureBotAI/TraitMech`, and all active local worktrees including ignored and
  hidden files (`data/raw/metpo.owl`, `data/traits/`, `proposals/`, `history/`,
  `reports/`, `docs/`). Zero competing reservations existed for `traitmech:000736+`,
  `metpo_traitmech_v612+`, or `METPO:1068900+`. Remote reservations are refreshed
  again immediately before pushing.

## Files And Verification

| Artifact | Content |
|---|---|
| `metpo_proposal_classes_robot.tsv` | 32 proposed classes using canonical 11-column ROBOT template headers |
| `proposal.md` | Context, scope, hierarchy decisions, reservation evidence, verification, and upstream plan |
| Properties & SSSOM TSVs | Omitted (0 new causal predicates; 0 equivalent external ontology mappings) |

Pre-submission verification commands:

```bash
just verify-proposal metpo_traitmech_v612
just audit-proposal-coverage
just robot-validate-proposal metpo_traitmech_v612
```

Additionally inspect the compiled OWL artifact with `rdflib` to confirm exact
`https://w3id.org/metpo/` IRI expansion, `IAO:0000115` / `IAO:0000119` annotations,
parent `rdfs:subClassOf` axioms, and zero ELK unsatisfiable classes.

## Upstream Path And Round-Trip Plan

1. Submit `proposals/metpo_traitmech_v612/` upstream to `berkeleybop/metpo` via a
   separate issue/PR after TraitMech curation review.
2. Placeholder `METPO:1068900`–`METPO:1068931` identifiers are **not** released;
   upstream METPO maintainers may assign final `METPO:` IDs upon acceptance.
3. Once an upstream METPO release includes the accepted terms:
   - update the pinned `data/raw/metpo.owl` via `just refresh-metpo`,
   - migrate `traitmech:000736`–`traitmech:000767` to their released `METPO:` CURIEs
     (retaining prior `traitmech:` identifiers in `curation_history` and `xrefs` for
     traceability),
   - record the migration in `history/`, and regenerate all derived reports and pages.

## Change Log

- `2026-12-10`, `v612`: Initial proposal lifting 32 EVADES-reconciled microbiology
  traits (`traitmech:000736`–`traitmech:000767` -> `METPO:1068900`–`METPO:1068931`).
- `2026-12-11`, `v612` (PR #2110 review remediation): Restricted `IAO:0000119`
  (`definition_source`) to explicit definition-supporting sources, removed/downgraded
  unattested `oboInOwl:hasExactSynonym` entries so only source-attested exact
  synonyms are exported, and documented the `anti-RexAB` genetic-evidence admission
  rationale.
