# Phagocytosis: ForG contributions to microbial particle engulfment

- Review: 20261214T101109Z-phagocytosis-forg-particle-engulfment
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T09:00:16Z
- Finished UTC: 2026-12-14T10:11:09Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess separate ForG biochemical and particle-uptake contributions while preserving taxon, strain, assay and nutritional boundaries.

## Scope And Provenance

Whole record, all four nodes and three edges, one protein reference, two qualified examples, five new and two retained excerpts, discussions, history and derived products.

Selection: One whole microbial phenotype record; no node, edge or example sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3f6d48ba24c5ccaf0fdb8465fecd2a789348d185.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000627 | data/traits/physiology/phagocytosis.yaml | maintained | phagocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000627 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000627 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000627 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000627 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000627 | Ten native objects, actual publication receipts, five new and two retained excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000627 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000627 | One reviewed ForG reference with native proteome membership passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Microbial engulfment is distinct from nutritional strategy

identity: supported. Targets: traitmech:000627.

The unchanged definition requires particle enclosure and membrane-bound internalization by a microbial cell. It is distinct from host-cell uptake of microbes, bulk-fluid uptake, predator identity and nutritional assimilation. GO:0006911 is a process used in the graph, not a new exact mapping of the phenotype; GO:0006909 would add lysosomal-delivery scope.

### ForG contributes to actin polymerization; edge 0

graph: supported. Targets: traitmech:000627.

Purified ForG C-terminal fragments promote profilin-dependent elongation with rabbit actin and Dictyostelium profilin. Whole protein, fragments and cellular preparations are distinct. Weak nucleation, no-profilin slowing, construct differences and technical filament sampling remain explicit. GO:0030041 is an active biological process, not a molecular function.

### ForG contributes positively to particle engulfment; edge 1

graph: supported. Targets: traitmech:000627.

AX2-214 versus forG-null clone 10/JFL110 supports reduced but nonzero yeast-particle uptake. Original Figure 3G explicitly gives four independent experiments, with the null uptake rate reported as 55 percent of WT. Quenching, cold washing and protein-normalized fluorescence complement intracellular reporter imaging. Separate growth rescue does not supply a direct uptake-rescue experiment; accumulation is not an absolute ingestion flux.

### Observed particle internalization realizes the phenotype; edge 2

graph: supported. Targets: traitmech:000627.

Native uptake Methods and Figure 3E,G support a condition-qualified AX2-214 laboratory example. Yeast is prey and the subject is Dictyostelium, preserving the ontology taxon restriction. Cup images in Figure 7 support partial engulfment, not nutrient assimilation, lysosomal delivery or universal prevalence. The trait remains broader than this representative ForG branch.

### Cup actin and fragment activity do not isolate catalytic mediation

completeness: supported. Targets: traitmech:000627.

Twenty-five cup contours per line are technical structures with stage/size variation and contour resampling. Reduced basal F-actin is compatible with the biochemical findings but does not justify a selective polymerization-to-engulfment edge. Ras associations, truncated-probe localization and hypothesized Arp2/3 cooperation do not establish purified binding, full-length autoinhibition release or a complete universal mechanism.

### Choanoflagellate and coccolithophore evidence retain their own scope

evidence: supported. Targets: traitmech:000627.

Fresh Dayel XML supports collar-associated internalization without identifying collar-link proteins or a canonical strain. Its n=8 timings are events, not cultures. Koester native PDF supports high-exposure particle uptake in nonaxenic diploid RCC1456, retaining the original example and historical collection checks. Acidotropic staining alone is insufficient; BioParticles, labeled marine prey and inert beads are distinct. RCC1455 transcripts and G. huxleyi models in Figure 10 are not native protein evidence for RCC1456.

### Separate whole-protein identity and versioned reference

grounding: supported. Targets: traitmech:000627.

Reviewed Q1ZXK2 is the 1074-residue forG/DDB_G0277175 reference, entry 102/sequence 1, with native UP000002195 chromosome-2 membership and a passing focused live audit. Equality to the assay stocks or LN901451 is not established. Broader domain/fold matches and registry annotations do not provide an exact whole-protein class or independent functional replication. The generic node remains reviewed label-only.

### Original figures constrain interpretation without silently reconciling reporting differences

evidence: supported. Targets: traitmech:000627.

Koester pages 1–14 and 17 and all ten main figures were read. Different sampling/error-bar descriptions for a reused time course, 10 versus 24 hour wording, TEM triplicate versus four-culture statements, the Figure 9 scale conflict and the overly broad treated-bead percentage statement remain recorded. Bead morphology does not chemically establish depolymerization; quota calculations do not measure assimilation. ForG fragment, labeling, dye and cross-reference discrepancies remain explicit. Supplements, movies and raw data are not relabelled as inspected.

### Verified originals, bounded excerpts and reproducible checks

provenance: supported. Targets: traitmech:000627.

Ten native objects represent three primary studies and four registry responses, with seven reused under exact verification. Five new excerpts verify literally; retained Dayel text and Koester page-1 pixels verify by distinct methods because PDF extraction changes the micrometre glyph. The rejected first-draft percentage excerpt remains in the private audit trail. Actual publication counts are {'pending': 9, 'shared': 1}; pending is not shared. Guarded writing, append-only history, maintained regeneration, exact-source QC and product checks passed. This is author self-review and PROPOSED status remains.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pone.0095577; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4012994/fullTextXML | supports | Native identifiers, title, scientific Abstract, Introduction, complete Results/Discussion/Methods, four main captions, two supplement captions and three movie descriptions read. Original figure pixels, supplementary TIFFs, movies and culture-provenance references were not newly inspected. Historical record figure checks retain their original scope. |
| source-2 | doi:10.1111/nph.20388; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fnph.20388 | supports | Native 17-page publisher PDF acquired through the Wiley TDM adapter. Scientific text and original rendered pages 1–14 and 17 were read, including all ten main figures, their captions, Methods, Results, Discussion and the supporting-information inventory. Reference pages 15–16, separate six supplemental figures, tables S1–S11, five videos, Figshare data and cited stock/sequence authorities were not newly inspected. |
| source-3 | source:ols:GO0006911-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0006911 | context_only | Native identifier, exact label, biological-process namespace, definition and active status read and compared with the pinned GO snapshot. |
| source-4 | doi:10.1073/pnas.1611024113; https://pmc.ncbi.nlm.nih.gov/articles/PMC5127317/ | supports | Native scientific Significance, Abstract, Introduction, all Results, Discussion, all SI Methods, seven main and eight supplementary captions, and Tables S1–S2 read. HTML figure pixels, original PDF, ten movies and raw experimental files have not yet been reviewed. Flattened formula typography is not a verified equation. |
| source-5 | source:pmc:PMC5127317-fig03-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/3c01c56567ef/pnas.1611024113fig03.jpg | supports | Original native JPEG visually inspected in full alongside its native caption and uptake Methods. |
| source-6 | source:pmc:PMC5127317-fig05-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/c8cdf69e2c55/pnas.1611024113fig05.jpg | supports | Original native JPEG visually inspected in full alongside its native caption and uptake Methods. |
| source-7 | source:pmc:PMC5127317-fig07-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/6d0a3fcb7ccc/pnas.1611024113fig07.jpg | supports | Original native JPEG visually inspected in full alongside its native caption and phagocytic cup Methods. |
| source-8 | source:uniprot:Q1ZXK2-json; https://rest.uniprot.org/uniprotkb/Q1ZXK2.json | context_only | Native accession, reviewed status, nomenclature, taxon, proteome, versions, sequence metadata, annotations, domains and relevant cross-references read. No experiment is independently replicated by a registry annotation; paper-deposited LN901451 sequence comparison remains pending. |
| source-9 | source:ols:GO0030041-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0030041 | context_only | Native identifier, exact label, biological-process namespace, definition and active status read and compared with the pinned GO snapshot. |
| source-10 | source:uniprot-taxonomy:44689-json; https://rest.uniprot.org/taxonomy/44689.json | context_only | Native UniProt taxonomy active identity, rank, parent, names and strain list read. This is not a fresh NCBI EFetch authority check or a stock authentication. |

## Limits And Additional Notes

- The representative four-node/three-edge graph separates the ForG contribution to actin polymerization from its contribution to particle engulfment. It does not isolate biochemical mediation, establish universal ForG dependence, or equate engulfment with phagotrophic nutrition. GO:0006911 describes the measured engulfment process without the additional lysosomal-delivery scope of GO:0006909. The microbial subject is Dictyostelium, not ingested yeast or host immune cells. Definition, hierarchy, identifier and PROPOSED status remain unchanged.
- ForG evidence is native PMC HTML with complete scientific text, embedded SI Methods, fifteen captions and Tables S1–S2, plus original Figures 3, 5 and 7. Other figure pixels, ten movies and raw data were not inspected. An advertised PDF response was HTML and is not evidence. Original Figure 3F/G explicitly gives n=4 independent experiments; the earlier private first-pass n=3 assessment was corrected and retained as superseded provenance before the macropinocytosis commit. This phagocytosis graph uses the corrected count.
- Quantitative yeast uptake compares AX2-214 WT and forG-null clone 10/JFL110 following overnight HL5-C/glucose growth at 150 rpm, 2 million cells/mL and sixfold TRITC-yeast excess. Cooled Trypan Blue quenching, one cold PB wash and protein normalization support internalization. Qualitative GFP-coronin imaging uses different density, fivefold yeast excess in PB and 30 minutes. The null retains substantial uptake, with the reported uptake rate reaching 55 percent of WT. Fluorescence accumulation is not an absolute ingestion flux or nutritional assimilation measure. Suspension-growth rescue, bacterial plaque growth and bacterial clearance are separate endpoints, not direct yeast-uptake rescue.
- Purified tag-cleaved C-terminal ForG-3P and ForG-1P fragments, rabbit actin and Dictyostelium profilin I support profilin-dependent filament elongation. Full-length cellular protein is a different preparation. Weak nucleation, no-profilin slowing and unequal comparator doses remain explicit. Technical filaments from three movies and twenty-five cup contours per cell line are not independent culture replicates. Figure 7 basal F-actin reductions and resampled contours support a native phenotype, but no selective catalytic mediation test. Ras two-hybrid/BiFC and truncated localization probes do not directly measure purified binding or full-length autoinhibition release.
- Reviewed Q1ZXK2 is a 1074-residue forG/DDB_G0277175 reference, entry 102/sequence 1, with native UP000002195 chromosome-2 membership. The focused live protein check is separate from exact stock authentication. Equality to AX2-214/JFL110 and deposited LN901451 remains unverified after the selected ENA request timed out. Checked fold/domain annotations do not provide an exact taxon-agnostic whole-ForG identity. Source construct, pyrene-label, dye, inhibitor and cross-reference discrepancies remain unreconciled.
- The Dayel and King definition source was reacquired as native XML. Scientific text, four main captions, two supplementary captions and three movie descriptions were read; historical image inspections remain historical. Lateral prey motion does not exclude all motor contributions; collar-link composition is unresolved. The n=8 timings concern observed events, not independent cultures. Culture provenance references were not followed to add a canonical strain. Contact, collar retention and ingestion remain distinct.
- The Koester paper was acquired as a native 17-page Wiley PDF. Text and original pages 1–14 and 17, including all main Figures 1–10, were inspected; reference pages 15–16, separate Figures S1–S6, Tables S1–S11, five movies and Figshare data were not. The retained Summary snippet was visually verified on page 1; the micrometre glyph is corrupted in extracted text, so no whitespace-only automated match is claimed. The existing RCC1456 example and historical Roscoff/NCBI checks retain their dates and scope.
- Koester phenotype experiments use nonaxenic diploid RCC1456 under high particle exposure. pHrodo E. coli BioParticles, AO-labeled Synechococcus and enriched marine bacteria, and inert beads are distinct assays; some imaging follows EGTA decalcification. Three culture replicates, repeated time courses and per-cell observations are not interchangeable. Acidic vacuoles can occur without current feeding, so acidic staining alone is not ingestion. Figure 5h reuses the bead time course in Figure 2d, with differing SE/SD and sampling descriptions. Methods/Results differ on 24 h versus 10 h exposure and triplicate versus four-culture TEM sampling; Figure 9 scale-bar wording conflicts. Figure 2e does not support the blanket below-five-percent statement for every treated bead size. These discrepancies are not silently reconciled.
- Koester Figure 10 is a conceptual model based on RCC1455 transcripts and some G. huxleyi CCMP1516 gene models, not native protein perturbations in assayed RCC1456. Organelle colocalization, chloroplast material, altered bead profiles and inferred nutritional quotas do not identify a bead-degrading enzyme, chemically demonstrate polystyrene depolymerization or directly measure assimilation. No negative comparator phenotype or transferred molecular pathway is imported.
- Ten native objects represent three primary studies and four registry responses; the ForG HTML and three images are one study, not independent replications. Seven objects were reused with exact object/record/receipt verification. Five new excerpts total sixteen words; the two retained excerpts use native XML text and native PDF visual comparison respectively. A first private draft used an underspecified percentage excerpt; the snippet audit rejected it and the revised draft quotes the actual reduction statement. The failed draft audit remains preserved. Library status derives from actual receipts; pending is not shared and failed get does not prove remote absence. Bounded web discovery and retained CBORG budget failures do not establish exhaustive literature or correction/retraction clearance. No paid call, author contact, independent sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T101109Z-phagocytosis-forg-particle-engulfment
kind: record
repository: culturebotai/TraitMech
title: 'Phagocytosis: ForG contributions to microbial particle engulfment'
started_at: '2026-12-14T09:00:16Z'
finished_at: '2026-12-14T10:11:09Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Assess separate ForG biochemical and particle-uptake contributions while
  preserving taxon, strain, assay and nutritional boundaries.
source:
  git_revision: 3f6d48ba24c5ccaf0fdb8465fecd2a789348d185
  state: git_commit
  inputs:
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: d8f795dfc476a12304154dca2c8351d3dc0bd05e83accd18a4268dfff65d25a8
    role: context
  - path: app/dashboard/priority.json
    sha256: c2fd71d0f7e95059903a7a1ad3484addc80f6d83b066dfbaa611ab2e15ad6e86
    role: context
  - path: app/discussions/data.js
    sha256: 03d9c8eed67c47be8ca167b1798868b95424094d64ff0b0413bde4ee477d0b67
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/phagocytosis/2026-12-14T094828Z-codex-76c9d8.yaml
    sha256: bcde4ac3af583c62b038c95cc26461727f933217f70d38c12dc88e74fe437ee2
    role: context
  - path: pages/browse.html
    sha256: bb32d41f9ea4029942e5b08ed5d875d8a5bb62c7452cde56986297fed3ba684e
    role: context
  - path: pages/category/physiology.html
    sha256: ae7512dc3bc05e6fa425fceb39c812096f0f7723098fa63f46fd4d2abf1d8d55
    role: context
  - path: pages/data/traits.json
    sha256: 901e4eaa19e3bd9497865022bf39ed609e9cbcbdb63696a4e812fee4721c1776
    role: context
  - path: pages/traits/physiology/phagocytosis.html
    sha256: 5fc52c27fe5993d638ede6e50eddcdf0c1ea4717e76ae593249523a161782616
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: bbd8895c75f140d76b879b688f33e7a4d1046911805071852f06e7f60bea88e0
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1d2fd40a0702e18875e643e965ff91d8e12e087179b1006f071b0ba2c3716be0
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 83e8e55d493ab31f99bb949730b6e526f97897a2c49a5077058c19d95bc8165c
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ede94a6419d9702023dacc9ba73bbc3e8a097612acb92c3efb3598f7854d4ee7
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 251fd89a4c0a2eb326b47e70289ac783be0087fc3336d2265eef897e5339eed8
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 747f7c3833a39794f01d2c3355861e41d5db900e6be12b4e08a4b1fd65732b89
    role: context
  - path: research/phagocytosis-causal-research-2026-12-14.md
    sha256: c9bb340722b91189879526ed9e2cf77a3ac93c31a32ad998d4458a68bd1bea92
    role: context
  - path: research/phagocytosis-causal-sources-2026-12-14.json
    sha256: ed3a1d7fed73fe99ec14364e4c46d056d4abad8cf2cc00811b2d1a16acd060e6
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000627
  path: data/traits/physiology/phagocytosis.yaml
  label: phagocytosis
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, all four nodes and three edges, one protein reference,
    two qualified examples, five new and two retained excerpts, discussions, history
    and derived products.
  selection: One whole microbial phenotype record; no node, edge or example sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000627
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Historical authority checks
    reason: Existing RCC collection, NCBI taxonomy and historical Dayel image checks
      retain their original scope. Fresh native source text does not revalidate those
      authorities.
  - target: Uninspected source material
    reason: Original ForG Figures 3, 5 and 7 and Koester main Figures 1–10 were read.
      Other ForG pixels, Koester reference pages 15–16, separate supplements, movies,
      raw data and exact stock/cDNA sequences remain outside current scope.
  - target: Universal or transferred mechanisms
    reason: No ForG transfer to RCC1456 or choanoflagellates, exact stock authentication,
      universal machinery, isolated catalytic mediation or nutritional assimilation
      rate is asserted.
  - target: Comprehensive surveillance
    reason: Bounded web discovery and retained CBORG quota failures do not establish
      exhaustive literature or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000627
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000627
  command: uv run --offline python .temp/causal-20261210/inspect_phago_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000627
  command: uv run --offline python .temp/causal-20261210/verify_phago_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Ten native objects, actual publication receipts, five new and two retained
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000627
  command: uv run --offline python .temp/causal-20261210/verify_phago_sources.py verify
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000627
  command: uv run --offline python .temp/causal-20261210/check_phago_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed ForG reference with native proteome membership passed the
    live audit with explicit historical construct limits.
  target_ids:
  - traitmech:000627
  command: uv run --offline python .temp/causal-20261210/run_phago_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pone.0095577
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4012994/fullTextXML
  accessed_at: '2026-12-14T09:46:45.110071Z'
  support: supports
  summary: Native identifiers, title, scientific Abstract, Introduction, complete
    Results/Discussion/Methods, four main captions, two supplement captions and three
    movie descriptions read. Original figure pixels, supplementary TIFFs, movies and
    culture-provenance references were not newly inspected. Historical record figure
    checks retain their original scope.
  snapshot_sha256: f5f5ba6af340017e0abc992f2c092c78a0d5c4a635587b625816ec701922cc04
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/nph.20388
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fnph.20388
  accessed_at: '2026-12-14T09:46:45.170988Z'
  support: supports
  summary: Native 17-page publisher PDF acquired through the Wiley TDM adapter. Scientific
    text and original rendered pages 1–14 and 17 were read, including all ten main
    figures, their captions, Methods, Results, Discussion and the supporting-information
    inventory. Reference pages 15–16, separate six supplemental figures, tables S1–S11,
    five videos, Figshare data and cited stock/sequence authorities were not newly
    inspected.
  snapshot_sha256: 9fb5207e691f84092b270ee5e09819fd305652576a3323a2bc52049ef740f656
- evidence_id: source-3
  kind: database
  reference: source:ols:GO0006911-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0006911
  accessed_at: '2026-12-14T09:46:45.171880Z'
  support: context_only
  summary: Native identifier, exact label, biological-process namespace, definition
    and active status read and compared with the pinned GO snapshot.
  snapshot_sha256: a98d4f6d144ff411132bda3808abf12d82b1d43053ca91ef790371cf327446cc
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1073/pnas.1611024113
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5127317/
  accessed_at: '2026-12-14T09:46:45.174200Z'
  support: supports
  summary: Native scientific Significance, Abstract, Introduction, all Results, Discussion,
    all SI Methods, seven main and eight supplementary captions, and Tables S1–S2
    read. HTML figure pixels, original PDF, ten movies and raw experimental files
    have not yet been reviewed. Flattened formula typography is not a verified equation.
  snapshot_sha256: 19e84337dcc9dc9815b085067111f6842159d381b8902651b54d5fe9f9bb11b8
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:PMC5127317-fig03-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/3c01c56567ef/pnas.1611024113fig03.jpg
  accessed_at: '2026-12-14T09:46:45.175373Z'
  support: supports
  summary: Original native JPEG visually inspected in full alongside its native caption
    and uptake Methods.
  snapshot_sha256: 9ef7489b4f7c806cfb16ad28e38e89c498c2729bd3d12b617f7459b04c01dfff
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:PMC5127317-fig05-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/c8cdf69e2c55/pnas.1611024113fig05.jpg
  accessed_at: '2026-12-14T09:46:45.176487Z'
  support: supports
  summary: Original native JPEG visually inspected in full alongside its native caption
    and uptake Methods.
  snapshot_sha256: 7407a89e467190ccfbc508d115b2eabe7953012049b2f40dad699d9e0bfa2d4b
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:PMC5127317-fig07-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/6d0a3fcb7ccc/pnas.1611024113fig07.jpg
  accessed_at: '2026-12-14T09:46:45.177353Z'
  support: supports
  summary: Original native JPEG visually inspected in full alongside its native caption
    and phagocytic cup Methods.
  snapshot_sha256: 0d3011f759cb0c0d58d04325746524c05d7999365f1324bad0cc27619d784bbc
- evidence_id: source-8
  kind: database
  reference: source:uniprot:Q1ZXK2-json
  locator: https://rest.uniprot.org/uniprotkb/Q1ZXK2.json
  accessed_at: '2026-12-14T09:46:45.178188Z'
  support: context_only
  summary: Native accession, reviewed status, nomenclature, taxon, proteome, versions,
    sequence metadata, annotations, domains and relevant cross-references read. No
    experiment is independently replicated by a registry annotation; paper-deposited
    LN901451 sequence comparison remains pending.
  snapshot_sha256: 672d7c5f9965f45180d66af64d869b8b789ea72f24d5a687c51ebe8f7d20cf99
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0030041-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0030041
  accessed_at: '2026-12-14T09:46:45.178924Z'
  support: context_only
  summary: Native identifier, exact label, biological-process namespace, definition
    and active status read and compared with the pinned GO snapshot.
  snapshot_sha256: 77ead0c2cb7b235b307593d077bd9d21a30a6add08026808acf2082d59522844
- evidence_id: source-10
  kind: database
  reference: source:uniprot-taxonomy:44689-json
  locator: https://rest.uniprot.org/taxonomy/44689.json
  accessed_at: '2026-12-14T09:46:45.179669Z'
  support: context_only
  summary: Native UniProt taxonomy active identity, rank, parent, names and strain
    list read. This is not a fresh NCBI EFetch authority check or a stock authentication.
  snapshot_sha256: 56a9b648c9dc96841cf803e274d65992920ae5e2c9102d6452aea475dd716fa3
assessments:
- assessment_id: identity
  area: identity
  topic: Microbial engulfment is distinct from nutritional strategy
  outcome: supported
  summary: The unchanged definition requires particle enclosure and membrane-bound
    internalization by a microbial cell. It is distinct from host-cell uptake of microbes,
    bulk-fluid uptake, predator identity and nutritional assimilation. GO:0006911
    is a process used in the graph, not a new exact mapping of the phenotype; GO:0006909
    would add lysosomal-delivery scope.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: actin-assembly
  area: graph
  topic: ForG contributes to actin polymerization; edge 0
  outcome: supported
  summary: Purified ForG C-terminal fragments promote profilin-dependent elongation
    with rabbit actin and Dictyostelium profilin. Whole protein, fragments and cellular
    preparations are distinct. Weak nucleation, no-profilin slowing, construct differences
    and technical filament sampling remain explicit. GO:0030041 is an active biological
    process, not a molecular function.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - source-4
  - source-6
  - source-9
- assessment_id: particle-uptake
  area: graph
  topic: ForG contributes positively to particle engulfment; edge 1
  outcome: supported
  summary: AX2-214 versus forG-null clone 10/JFL110 supports reduced but nonzero yeast-particle
    uptake. Original Figure 3G explicitly gives four independent experiments, with
    the null uptake rate reported as 55 percent of WT. Quenching, cold washing and
    protein-normalized fluorescence complement intracellular reporter imaging. Separate
    growth rescue does not supply a direct uptake-rescue experiment; accumulation
    is not an absolute ingestion flux.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - source-4
  - source-5
- assessment_id: phenotype-edge
  area: graph
  topic: Observed particle internalization realizes the phenotype; edge 2
  outcome: supported
  summary: Native uptake Methods and Figure 3E,G support a condition-qualified AX2-214
    laboratory example. Yeast is prey and the subject is Dictyostelium, preserving
    the ontology taxon restriction. Cup images in Figure 7 support partial engulfment,
    not nutrient assimilation, lysosomal delivery or universal prevalence. The trait
    remains broader than this representative ForG branch.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - source-4
  - source-5
  - source-7
  - source-3
  - source-10
- assessment_id: mediation
  area: completeness
  topic: Cup actin and fragment activity do not isolate catalytic mediation
  outcome: supported
  summary: Twenty-five cup contours per line are technical structures with stage/size
    variation and contour resampling. Reduced basal F-actin is compatible with the
    biochemical findings but does not justify a selective polymerization-to-engulfment
    edge. Ras associations, truncated-probe localization and hypothesized Arp2/3 cooperation
    do not establish purified binding, full-length autoinhibition release or a complete
    universal mechanism.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - source-4
  - source-6
  - source-7
- assessment_id: retained-phenotypes
  area: evidence
  topic: Choanoflagellate and coccolithophore evidence retain their own scope
  outcome: supported
  summary: Fresh Dayel XML supports collar-associated internalization without identifying
    collar-link proteins or a canonical strain. Its n=8 timings are events, not cultures.
    Koester native PDF supports high-exposure particle uptake in nonaxenic diploid
    RCC1456, retaining the original example and historical collection checks. Acidotropic
    staining alone is insufficient; BioParticles, labeled marine prey and inert beads
    are distinct. RCC1455 transcripts and G. huxleyi models in Figure 10 are not native
    protein evidence for RCC1456.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - source-1
  - source-2
- assessment_id: grounding
  area: grounding
  topic: Separate whole-protein identity and versioned reference
  outcome: supported
  summary: Reviewed Q1ZXK2 is the 1074-residue forG/DDB_G0277175 reference, entry
    102/sequence 1, with native UP000002195 chromosome-2 membership and a passing
    focused live audit. Equality to the assay stocks or LN901451 is not established.
    Broader domain/fold matches and registry annotations do not provide an exact whole-protein
    class or independent functional replication. The generic node remains reviewed
    label-only.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - source-8
  - source-9
  - source-3
  - source-10
- assessment_id: sampling-and-discrepancies
  area: evidence
  topic: Original figures constrain interpretation without silently reconciling reporting
    differences
  outcome: supported
  summary: Koester pages 1–14 and 17 and all ten main figures were read. Different
    sampling/error-bar descriptions for a reused time course, 10 versus 24 hour wording,
    TEM triplicate versus four-culture statements, the Figure 9 scale conflict and
    the overly broad treated-bead percentage statement remain recorded. Bead morphology
    does not chemically establish depolymerization; quota calculations do not measure
    assimilation. ForG fragment, labeling, dye and cross-reference discrepancies remain
    explicit. Supplements, movies and raw data are not relabelled as inspected.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - source-2
  - source-4
  - source-5
  - source-6
  - source-7
- assessment_id: provenance
  area: provenance
  topic: Verified originals, bounded excerpts and reproducible checks
  outcome: supported
  summary: 'Ten native objects represent three primary studies and four registry responses,
    with seven reused under exact verification. Five new excerpts verify literally;
    retained Dayel text and Koester page-1 pixels verify by distinct methods because
    PDF extraction changes the micrometre glyph. The rejected first-draft percentage
    excerpt remains in the private audit trail. Actual publication counts are {''pending'':
    9, ''shared'': 1}; pending is not shared. Guarded writing, append-only history,
    maintained regeneration, exact-source QC and product checks passed. This is author
    self-review and PROPOSED status remains.'
  target_ids:
  - traitmech:000627
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
findings: []
actions: []
links:
- research/phagocytosis-causal-sources-2026-12-14.json
- research/phagocytosis-causal-research-2026-12-14.md
- history/records/phagocytosis/2026-12-14T094828Z-codex-76c9d8.yaml
limitations:
- The representative four-node/three-edge graph separates the ForG contribution to
  actin polymerization from its contribution to particle engulfment. It does not isolate
  biochemical mediation, establish universal ForG dependence, or equate engulfment
  with phagotrophic nutrition. GO:0006911 describes the measured engulfment process
  without the additional lysosomal-delivery scope of GO:0006909. The microbial subject
  is Dictyostelium, not ingested yeast or host immune cells. Definition, hierarchy,
  identifier and PROPOSED status remain unchanged.
- ForG evidence is native PMC HTML with complete scientific text, embedded SI Methods,
  fifteen captions and Tables S1–S2, plus original Figures 3, 5 and 7. Other figure
  pixels, ten movies and raw data were not inspected. An advertised PDF response was
  HTML and is not evidence. Original Figure 3F/G explicitly gives n=4 independent
  experiments; the earlier private first-pass n=3 assessment was corrected and retained
  as superseded provenance before the macropinocytosis commit. This phagocytosis graph
  uses the corrected count.
- Quantitative yeast uptake compares AX2-214 WT and forG-null clone 10/JFL110 following
  overnight HL5-C/glucose growth at 150 rpm, 2 million cells/mL and sixfold TRITC-yeast
  excess. Cooled Trypan Blue quenching, one cold PB wash and protein normalization
  support internalization. Qualitative GFP-coronin imaging uses different density,
  fivefold yeast excess in PB and 30 minutes. The null retains substantial uptake,
  with the reported uptake rate reaching 55 percent of WT. Fluorescence accumulation
  is not an absolute ingestion flux or nutritional assimilation measure. Suspension-growth
  rescue, bacterial plaque growth and bacterial clearance are separate endpoints,
  not direct yeast-uptake rescue.
- Purified tag-cleaved C-terminal ForG-3P and ForG-1P fragments, rabbit actin and
  Dictyostelium profilin I support profilin-dependent filament elongation. Full-length
  cellular protein is a different preparation. Weak nucleation, no-profilin slowing
  and unequal comparator doses remain explicit. Technical filaments from three movies
  and twenty-five cup contours per cell line are not independent culture replicates.
  Figure 7 basal F-actin reductions and resampled contours support a native phenotype,
  but no selective catalytic mediation test. Ras two-hybrid/BiFC and truncated localization
  probes do not directly measure purified binding or full-length autoinhibition release.
- Reviewed Q1ZXK2 is a 1074-residue forG/DDB_G0277175 reference, entry 102/sequence
  1, with native UP000002195 chromosome-2 membership. The focused live protein check
  is separate from exact stock authentication. Equality to AX2-214/JFL110 and deposited
  LN901451 remains unverified after the selected ENA request timed out. Checked fold/domain
  annotations do not provide an exact taxon-agnostic whole-ForG identity. Source construct,
  pyrene-label, dye, inhibitor and cross-reference discrepancies remain unreconciled.
- The Dayel and King definition source was reacquired as native XML. Scientific text,
  four main captions, two supplementary captions and three movie descriptions were
  read; historical image inspections remain historical. Lateral prey motion does not
  exclude all motor contributions; collar-link composition is unresolved. The n=8
  timings concern observed events, not independent cultures. Culture provenance references
  were not followed to add a canonical strain. Contact, collar retention and ingestion
  remain distinct.
- The Koester paper was acquired as a native 17-page Wiley PDF. Text and original
  pages 1–14 and 17, including all main Figures 1–10, were inspected; reference pages
  15–16, separate Figures S1–S6, Tables S1–S11, five movies and Figshare data were
  not. The retained Summary snippet was visually verified on page 1; the micrometre
  glyph is corrupted in extracted text, so no whitespace-only automated match is claimed.
  The existing RCC1456 example and historical Roscoff/NCBI checks retain their dates
  and scope.
- Koester phenotype experiments use nonaxenic diploid RCC1456 under high particle
  exposure. pHrodo E. coli BioParticles, AO-labeled Synechococcus and enriched marine
  bacteria, and inert beads are distinct assays; some imaging follows EGTA decalcification.
  Three culture replicates, repeated time courses and per-cell observations are not
  interchangeable. Acidic vacuoles can occur without current feeding, so acidic staining
  alone is not ingestion. Figure 5h reuses the bead time course in Figure 2d, with
  differing SE/SD and sampling descriptions. Methods/Results differ on 24 h versus
  10 h exposure and triplicate versus four-culture TEM sampling; Figure 9 scale-bar
  wording conflicts. Figure 2e does not support the blanket below-five-percent statement
  for every treated bead size. These discrepancies are not silently reconciled.
- Koester Figure 10 is a conceptual model based on RCC1455 transcripts and some G.
  huxleyi CCMP1516 gene models, not native protein perturbations in assayed RCC1456.
  Organelle colocalization, chloroplast material, altered bead profiles and inferred
  nutritional quotas do not identify a bead-degrading enzyme, chemically demonstrate
  polystyrene depolymerization or directly measure assimilation. No negative comparator
  phenotype or transferred molecular pathway is imported.
- Ten native objects represent three primary studies and four registry responses;
  the ForG HTML and three images are one study, not independent replications. Seven
  objects were reused with exact object/record/receipt verification. Five new excerpts
  total sixteen words; the two retained excerpts use native XML text and native PDF
  visual comparison respectively. A first private draft used an underspecified percentage
  excerpt; the snippet audit rejected it and the revised draft quotes the actual reduction
  statement. The failed draft audit remains preserved. Library status derives from
  actual receipts; pending is not shared and failed get does not prove remote absence.
  Bounded web discovery and retained CBORG budget failures do not establish exhaustive
  literature or correction/retraction clearance. No paid call, author contact, independent
  sign-off, PR or merge is claimed.
tags:
- microbiology
- phagocytosis
- amoebae
- coccolithophores
- ForG
- primary-evidence
```
