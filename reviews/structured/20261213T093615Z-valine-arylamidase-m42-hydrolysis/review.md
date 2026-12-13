# Valine arylamidase: representative bacterial M42 hydrolysis

- Review: 20261213T093615Z-valine-arylamidase-m42-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T08:32:14Z
- Finished UTC: 2026-12-13T09:36:15Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the purified recombinant TmPep1050 valyl-arylamide reaction, its current protein and proteome reference, and separate diagnostic phenotype evidence. Preserve the registry-name discrepancy, conditional assay scope and inferred chemical products.

## Scope And Provenance

Complete record, seven nodes and six edges, protein and canonical examples, sources, discussions, history and affected products.

Selection: One microbial enzyme-activity record; no whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 86834ca447ba3ec1173017029d7a8f98efa77f19.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000144 | data/traits/physiology/valine_arylamidase_activity.yaml | maintained | valine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000144 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000144 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000144 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000144 | Rendered scientific fields agree; unchanged definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000144 | Sixteen native original objects and eleven exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000144 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000144 | Current Q9X0E0 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular phenotype and molecular-function boundary

identity: supported. Targets: traitmech:000144.

The retained definition describes cellular enzyme production. GO:0004177 is a broad aminopeptidase function with EC 3.4.11.1 as a narrower match; it is not an exact organism-level phenotype class. The external-xref gap and PROPOSED disposition remain unchanged.

### Representative M42 member and measured valyl reporter turnover

graph: supported. Targets: traitmech:000144.

Edge 0 assigns aminopeptidase function using the primary biochemical study. Table 2 reports TmPep1050 Val-pNA activity of 14.3 ± 1.8 µmol p-nitroaniline min−1 µmol enzyme−1, with SEM. Its Leu-pNA activity is higher. The table gives no replicate count; three independent experiments refers to Table 4 kinetics. Broad IPR008007 membership does not establish uniform valine specificity.

### Matched reference with explicit annotation discrepancy

evidence: supported. Targets: traitmech:000144.

Q9X0E0 entry 132/sequence 1 is an unreviewed 331-residue protein-level reference matching TM_1050 and PDB 3ISX in the primary paper. UP000008183 separately confirms MSB8 taxon 243274. The current submission name remains Endoglucanase, and the entry does not cite the 2012 biochemical paper. The primary assay controls function; raw genome and historical construct sequence were not independently authenticated. Later structural citations and inferred cofactor annotations are separate leads.

### Exact substrate and inferred net products

graph: supported. Targets: traitmech:000144.

Edges 1–4 model neutral (2S) valyl-p-nitroanilide plus water yielding valine zwitterion and 4-nitroaniline. The native registry structures balance C11H17N3O4 with zero net charge on each side. Reporter release is measured; free-valine structure, water input and product protonation are chemical interpretations. Separate carboxypeptidase assays do not quantify both arylamide products. No salt identity, D-Val selectivity or API substrate equivalence is inferred.

### Substrate-specific assay and mechanistic limits

completeness: supported. Targets: traitmech:000144.

Substrate profiling used 60°C, MOPS pH 7, 10% methanol and 2.5 mM Val-pNA. The Val-row table footnote does not independently specify its cobalt conditions. Metal, chelator, bestatin, pH and temperature measurements used the leucine reporter; Table 4 kinetics cover Leu, Ile and Met, not Val. No Val-specific metal response, obligatory oligomer, atomic mechanism, native secretion or proteasome pathway edge is added. The labeled Table 2 controls the reversed leucine enzyme/value order in the Discussion.

### Recombinant production and diagnostic isolate scope

graph: supported. Targets: traitmech:000144.

Edge 5 uses expression in E. coli followed by purified-enzyme turnover as a representative microbial biochemical route. It does not establish native MSB8 API ZYM positivity. Native 2022 Table 1 and the 2023 corrected G. harenae protologue support CPCC 101083 positivity and KCTC 62854; current taxonomy agrees. The WiKim39 comparison panel supports diagnostic positivity without identifying an M42 allele. Genome accessions do not supply that causal attribution.

### Native source inspection and rejected candidate boundaries

evidence: supported. Targets: traitmech:000144.

The 2012 native XML and original publisher PDF were inspected; PDF body text was read through Discussion and page 4 tables were visually checked. Other original figure pixels, supplements and coordinates remain uninspected. The 2022 selected methods and phenotype sections, complete corrigendum and 2017 API table were rechecked. The earlier PepN/Val-AMC candidate was excluded because its unreviewed example did not meet proteome/structure requirements; its valid substrate result was not transferred to M42.

### Verified originals and guarded exact-commit validation

provenance: supported. Targets: traitmech:000144.

Sixteen selected native objects and eleven revised exact evidence occurrences verify locally. Thirteen sources were newly registered and three existing objects reverified; Drive publication remains pending. The preliminary M42 snippet audit was retained and its findings corrected before curation. Guarded writer/history, maintained products, focused live protein audit and exact-source-commit QC passed. The preceding leucine CBORG probes returned budget errors; no fresh valine probe, paid call or independent sign-off is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.3389/fmicb.2022.1034816; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.3389%2Ffmicb.2022.1034816&amp;format=json&amp;resultType=core | supports | Native publication identity and complete indexed primary abstract read. The abstract supports the two type-strain identities but contains no valine-arylamidase result or enzyme mechanism. The indexed corrigendum must be inspected for the corrected G. harenae strain alias. |
| source-2 | doi:10.3389/fmicb.2022.1034816; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9659566/fullTextXML | supports | Native XML identity, abstract, Introduction, full Materials and methods, Table 1 including its caption, and complete G. harenae species description read. Other genomic Results, figure pixels, supplements and raw sequence files were not inspected. |
| source-3 | doi:10.3389/fmicb.2023.1285950; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.3389%2Ffmicb.2023.1285950&amp;format=json&amp;resultType=core | supports | Native correction metadata and the complete one-sentence indexed abstract read. This establishes the correction link, not its full scientific content. |
| source-4 | doi:10.3389/fmicb.2023.1285950; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10565564/fullTextXML | supports | Complete native correction body, corrected protologue, publisher note, article identity and license statement read. No original PDF or raw genomes inspected. |
| source-5 | source:uniprot-taxonomy:2498453-json; https://rest.uniprot.org/taxonomy/2498453.json | context_only | Native active species identity, lineage and strain aliases read. Registry protein/proteome counts are not treated as complete genomic-availability evidence. |
| source-6 | doi:10.1371/journal.pone.0050639; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3511314/fullTextXML | supports | Native identity/license, complete Methods assay and recombinant-production sections, Results identity and biochemical sections, and complete Tables 1–4 with captions/footnotes checked against the local PDF body text. Original Figure 1–3 pixels, supplements and structure coordinates were not inspected. |
| source-7 | doi:10.1371/journal.pone.0050639; https://journals.plos.org/plosone/article/file?id=10.1371%2Fjournal.pone.0050639&amp;type=printable | supports | Original publisher PDF body text read through Discussion and supporting-information captions using local extraction. Page 4 was rendered and visually inspected, including complete Tables 1 and 2, units and footnotes. XML resolves text-extraction micro/plus-minus glyphs. Other page pixels, supplements and cited full papers were not inspected. |
| source-8 | source:uniprot:Q9X0E0-json; https://rest.uniprot.org/uniprotkb/Q9X0E0.json | context_only | Native identity, audit versions, organism and strain aliases, complete sequence, locus, submission name, protein existence, all native citation metadata, family/cofactor comments and relevant Proteomes/PDB/InterPro/GO/EMBL cross-references read. Features, original structure coordinates and cited full papers are separate checks. |
| source-9 | source:uniprot-proteome:UP000008183-json; https://rest.uniprot.org/proteomes/UP000008183.json | context_only | Native proteome identity, taxonomy, strain aliases, components, assembly metadata, citation and completeness annotations read. Genome and BioSample objects were not acquired. |
| source-10 | source:interpro:IPR008007-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR008007/ | context_only | Native accession, family type, member signatures, hierarchy, description and cited-reference metadata read. Cited full papers were not independently inspected. |
| source-11 | source:ols:GO:0004177-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177 | context_only | Native active term, definition, exact/narrower-match annotations and cross-reference scope read. |
| source-12 | source:pubchem:CID7408190-properties-json; https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/7408190/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON | context_only | Complete native CID, molecular formula, charge, IUPAC name, InChI and InChIKey read. |
| source-13 | source:ols:CHEBI:57762-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57762 | context_only | Native active chemical identity, label, synonyms, formula, charge, InChI and structure strings read. |
| source-14 | doi:10.1099/ijsem.0.002327; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5845750/fullTextXML | supports | Native identity, API ZYM methods paragraph and complete Table 1 including caption rechecked for valine positivity. Earlier whole-body inspection is retained as prior scope, not repeated here. |
| source-15 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water accession, label, definition, formula, charge and standard InChI rechecked. |
| source-16 | source:ols:CHEBI:17064-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17064 | context_only | Native exact active term, label, formula, charge, definition and structural identifiers rechecked. |

## Limits And Additional Notes

- Author self-review only; no independent or human sign-off, paid research, status promotion, PR or merge.
- The 2012 primary paper was acquired as native XML and publisher PDF. Its body text was read through Discussion; native Methods, biochemical Results and Tables 1–4 were checked. Original PDF page 4 was rendered and visually inspected, including Tables 1 and 2 and their units and footnotes. Other page pixels, original Figures 1–3, supplements, structure coordinates and cited full papers were not independently inspected. The first indexed-metadata acquisition failed with HTTP 503 and remains unselected.
- The selected enzyme was expressed in E. coli MC1061 and purified before assay. TM1050 and PDB 3ISX match current Q9X0E0 entry 132/sequence 1, a 331-residue unreviewed reference with protein-level evidence. Native UP000008183 independently confirms MSB8 taxon 243274 and strain aliases. Complete historical construct sequence, raw genome and BioSample records were not inspected. The entry still uses the submission name Endoglucanase and does not cite the 2012 biochemical paper; primary experiments control the functional interpretation.
- Table 2 reports TmPep1050 Val-pNA activity of 14.3 ± 1.8 µmol p-nitroaniline min−1 µmol enzyme−1, with SEM, below its Leu-pNA activity. The table does not give its replicate count. The three-independent-experiment statement concerns Table 4 kinetics, which cover Leu, Ile and Met, not Val. No Val-specific kinetic constant is assigned. The Discussion reverses the labeled enzyme/value order for the leucine activities, so Table 2 controls these values.
- The broad M42 family IPR008007 contains members with different functions and substrate preferences. Its member-signature names and unchecked description are not evidence for uniform valine specificity. GO:0004177 is a broad aminopeptidase function with EC 3.4.11.1 as a narrower match; the artificial arylamide assay branch does not turn it into an exact cellular-phenotype class.
- PubChem:7408190 defines neutral (2S) valyl-p-nitroanilide; CHEBI:57762 and CHEBI:17064 define valine zwitterion and free 4-nitroaniline. Net water input, explicit free-valine structure and product protonation are chemical interpretations. Reporter release does not independently quantify both products or prove D-Val selectivity, commercial salt identity, proton transport or API ZYM substrate equivalence. The carboxypeptidase amino-acid assays concern other substrates.
- Metal/EDTA, bestatin, pH and temperature measurements used the leucine reporter. Exact cobalt conditions for the Val row are not independently specified in that table footnote. No Val-specific metal response, exclusive physiological cofactor, obligatory oligomer state, catalytic-water geometry, native secretion, proteasome pathway, substrate uptake or growth-benefit edge is added. Later structural studies listed in UniProt remain uninspected leads.
- Native 2022 Table 1 and the corrected 2023 G. harenae protologue support CPCC 101083 API ZYM positivity and the KCTC 62854 alias. The 2022 protologue used KCTC 62853 incorrectly; its abstract already used the corrected number. Current taxonomy agrees with the corrigendum. The selected inspection of the 2022 source covers identity, Methods, Table 1 and the species description; unrelated genomic Results, figures and supplements are not claimed reviewed.
- The reused 2017 native XML was rechecked for API ZYM methods and complete Table 1 including its caption. WiKim39 and the comparison panel support diagnostic positivity, not identification of an M42 allele or equivalence to the purified recombinant assay. Reported genome accessions and unrelated growth-temperature inconsistencies do not supply that mechanism.
- The first S. thermophilus PepN candidate had direct low Val-AMC activity evidence, but Q9X9P5 lacks the proteome or qualifying experimental structure required for an unreviewed protein example. It was not applied. Its registered sources and private draft remain research context; none are silently reassigned to TmPep1050 or substituted for Val-pNA chemistry. PhTET3 was excluded because its table reports zero Val-AMC activity; 0.5 is the substrate concentration. The inspected Vibrio PepN table does not identify its valine reporter.
- Sixteen selected native objects and eleven exact evidence occurrences verify locally. Thirteen sources were registered after final lookup review and three reuses reverified. Drive publication remains pending, not shared. List-zero/get-one does not establish remote absence; lookup-at-fetch snapshots and failed retrievals remain distinct. The original water retrieval timestamp is unknown. No library pins, timeouts or allowlists were changed.
- Valency, Tavily and Context7 returned budget errors during the immediately preceding leucine research; no fresh valine probe or successful CBORG result is claimed. Web discovery, native public sources and the configured literature library supplied evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T093615Z-valine-arylamidase-m42-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Valine arylamidase: representative bacterial M42 hydrolysis'
started_at: '2026-12-13T08:32:14Z'
finished_at: '2026-12-13T09:36:15Z'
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
summary: Assess the purified recombinant TmPep1050 valyl-arylamide reaction, its current
  protein and proteome reference, and separate diagnostic phenotype evidence. Preserve
  the registry-name discrepancy, conditional assay scope and inferred chemical products.
source:
  git_revision: 86834ca447ba3ec1173017029d7a8f98efa77f19
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
    role: context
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
    sha256: b4d82af466f87b1c4dfe26c473fa57b755a442f6a8fd1aca218706f54bd888ac
    role: context
  - path: app/dashboard/priority.json
    sha256: 3b810cbd5c01f6d65d3640b85b5a2ba17294642bea976c2f8dea5ef52da17960
    role: context
  - path: app/discussions/data.js
    sha256: 992fdcea87601533a57bd0841d3459654d65951deeed8490ed1331d8bb4951de
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/valine_arylamidase_activity.yaml
    sha256: 285a67a225912d9e5856a459e1717fad69b104bce2f43e4a6e1c674c43305506
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/valine_arylamidase_activity/2026-12-13T091647Z-codex-5eaa0d.yaml
    sha256: 928f0aaa2ec14ff27f73afb188f9520d6052c782f76b174d9f5c7953eae4923d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 917cea72777ea1177cc8e1e86931f36b43e3600690afa380506cf1704f0ae872
    role: context
  - path: pages/category/physiology.html
    sha256: f15f1da244222ce960ac516330ef2391018f4d49263e03b670c7f0fd1b798bf7
    role: context
  - path: pages/data/traits.json
    sha256: 78333d0f2efcd98d15159cedcfb9d5df144a7fc4444f16ebe91cbc75516594e7
    role: context
  - path: pages/traits/physiology/valine_arylamidase_activity.html
    sha256: eabe4c76fddc1c5f5ff6c1e2639e6c563f38c190d2f7b5e87cbe874f4cae0698
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: af2aba412b48d1c59aad696a5b21e6995f8cbffb6bafc4178909b61571be6931
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e5db4fc772d82c9789c83f6b115377ee28f634c66cbc8279f5fb32ad7e0bcf68
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0a5f424eb3f22b6b3049a8c257b0e2da768d02f555220e8091c4370322d6075a
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a2bfe8f7235719c2d486988ecd8249cc358ebb4e399b5eca510b8a7958b1ba17
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 7e22404cb98ca828e80dab6e4f23e8fe9b21c8e1294db9a22440e7eb8f88b436
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: d67a862726c30679f2d0b955c2a342100af1d23c4873cdcdfbd17f12585746b9
    role: context
  - path: research/valine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: a2fa4eef5408ca014a28acb0e7411b18e6e6492bcb21f4a365148d22b7b68d66
    role: context
  - path: research/valine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: ee23a71e1398bab82e0e6cecb444364fb7cd4dcdb1f0c70c86331caab74fb8c2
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
- target_id: traitmech:000144
  path: data/traits/physiology/valine_arylamidase_activity.yaml
  label: valine arylamidase activity
  kind: maintained
  ownership_note: Guarded record curation with append-only history and maintained
    products. Identifier, definition, parent, external-xref gap and PROPOSED disposition
    retained.
scope:
  description: Complete record, seven nodes and six edges, protein and canonical examples,
    sources, discussions, history and affected products.
  selection: One microbial enzyme-activity record; no whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000144
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Other 2012 PDF page pixels and original figures, supplementary files,
      structure coordinates, complete historical construct and raw genome sequences,
      and later structural papers.
  - target: Unestablished physiology
    reason: Val-specific kinetics or metal responses, universal family specificity,
      obligatory oligomer state, native secretion, proteasome pathway, exact API reagent
      equivalence, uptake and growth benefit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000144
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000144
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000144
  command: uv run --offline python .temp/causal-20261210/inspect_valine_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; unchanged definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000144
  command: uv run --offline python .temp/causal-20261210/verify_valine_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Sixteen native original objects and eleven exact evidence occurrences verify
    locally; publication remains pending.
  target_ids:
  - traitmech:000144
  command: uv run --offline python .temp/causal-20261210/verify_valine_sources_v4.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000144
  command: uv run --offline python .temp/causal-20261210/check_valine_candidate_v4.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current Q9X0E0 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000144
  command: uv run --offline python .temp/causal-20261210/run_valine_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.3389/fmicb.2022.1034816
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.3389%2Ffmicb.2022.1034816&format=json&resultType=core
  accessed_at: '2026-12-13T08:36:37.600675Z'
  support: supports
  summary: Native publication identity and complete indexed primary abstract read.
    The abstract supports the two type-strain identities but contains no valine-arylamidase
    result or enzyme mechanism. The indexed corrigendum must be inspected for the
    corrected G. harenae strain alias.
  snapshot_sha256: 2c743e950bd2b9c84d9e3568aff6936edb15b47efb4d3cc575866100cc725927
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.3389/fmicb.2022.1034816
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9659566/fullTextXML
  accessed_at: '2026-12-13T08:41:01.999242Z'
  support: supports
  summary: Native XML identity, abstract, Introduction, full Materials and methods,
    Table 1 including its caption, and complete G. harenae species description read.
    Other genomic Results, figure pixels, supplements and raw sequence files were
    not inspected.
  snapshot_sha256: ac8c89d26aad4351a18632210a0bbe99ef62f1c448b9b7df4ff5827c35ec7290
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.3389/fmicb.2023.1285950
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.3389%2Ffmicb.2023.1285950&format=json&resultType=core
  accessed_at: '2026-12-13T08:41:02.005816Z'
  support: supports
  summary: Native correction metadata and the complete one-sentence indexed abstract
    read. This establishes the correction link, not its full scientific content.
  snapshot_sha256: 5a300d491a101d97882a0ec5a1ed31ce025878364965e7d991f689b6d3fda821
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.3389/fmicb.2023.1285950
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10565564/fullTextXML
  accessed_at: '2026-12-13T08:43:30.323800Z'
  support: supports
  summary: Complete native correction body, corrected protologue, publisher note,
    article identity and license statement read. No original PDF or raw genomes inspected.
  snapshot_sha256: 5cf73933c9f4b368a4b926329c3c11a46a2c1a13e2b1a2fc210f704ab4fb07fa
- evidence_id: source-5
  kind: database
  reference: source:uniprot-taxonomy:2498453-json
  locator: https://rest.uniprot.org/taxonomy/2498453.json
  accessed_at: '2026-12-13T08:46:21.152805Z'
  support: context_only
  summary: Native active species identity, lineage and strain aliases read. Registry
    protein/proteome counts are not treated as complete genomic-availability evidence.
  snapshot_sha256: d352b98967999e82cce4548fcccc9a61fef61ec70ec9855baf62b8e64f84dc1d
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1371/journal.pone.0050639
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3511314/fullTextXML
  accessed_at: '2026-12-13T09:01:34.967525Z'
  support: supports
  summary: Native identity/license, complete Methods assay and recombinant-production
    sections, Results identity and biochemical sections, and complete Tables 1–4 with
    captions/footnotes checked against the local PDF body text. Original Figure 1–3
    pixels, supplements and structure coordinates were not inspected.
  snapshot_sha256: ef562827fbaf42ace5135ec9999bd0cca55a5a30e6e7f2b53f812859c7b5ae85
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1371/journal.pone.0050639
  locator: https://journals.plos.org/plosone/article/file?id=10.1371%2Fjournal.pone.0050639&type=printable
  accessed_at: '2026-12-13T09:01:34.967525Z'
  support: supports
  summary: Original publisher PDF body text read through Discussion and supporting-information
    captions using local extraction. Page 4 was rendered and visually inspected, including
    complete Tables 1 and 2, units and footnotes. XML resolves text-extraction micro/plus-minus
    glyphs. Other page pixels, supplements and cited full papers were not inspected.
  snapshot_sha256: 92e2a14bab7d0e8a43048899ad8b1ca41bee219785b34d91ccf93aaed45038f9
- evidence_id: source-8
  kind: database
  reference: source:uniprot:Q9X0E0-json
  locator: https://rest.uniprot.org/uniprotkb/Q9X0E0.json
  accessed_at: '2026-12-13T08:58:07.318357Z'
  support: context_only
  summary: Native identity, audit versions, organism and strain aliases, complete
    sequence, locus, submission name, protein existence, all native citation metadata,
    family/cofactor comments and relevant Proteomes/PDB/InterPro/GO/EMBL cross-references
    read. Features, original structure coordinates and cited full papers are separate
    checks.
  snapshot_sha256: a82a95121cea7cdcfc094a3327194df647b416e135037bb99d85663bcb468d7e
- evidence_id: source-9
  kind: database
  reference: source:uniprot-proteome:UP000008183-json
  locator: https://rest.uniprot.org/proteomes/UP000008183.json
  accessed_at: '2026-12-13T09:01:34.967525Z'
  support: context_only
  summary: Native proteome identity, taxonomy, strain aliases, components, assembly
    metadata, citation and completeness annotations read. Genome and BioSample objects
    were not acquired.
  snapshot_sha256: 550782d08cd245094b969981a8f8ffbd14caeda1227833e090813072d5ac87e6
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR008007-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR008007/
  accessed_at: '2026-12-13T09:01:34.967525Z'
  support: context_only
  summary: Native accession, family type, member signatures, hierarchy, description
    and cited-reference metadata read. Cited full papers were not independently inspected.
  snapshot_sha256: fdf035cc24f7528e8a2beb0e9fcf47e5be0b8785df2d09d3f5779b22ae629bc6
- evidence_id: source-11
  kind: database
  reference: source:ols:GO:0004177-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177
  accessed_at: '2026-12-13T09:01:34.967525Z'
  support: context_only
  summary: Native active term, definition, exact/narrower-match annotations and cross-reference
    scope read.
  snapshot_sha256: 61b8c055c6409d97031fc35187adff238bd9155561a4a4e8355f62af11b23605
- evidence_id: source-12
  kind: database
  reference: source:pubchem:CID7408190-properties-json
  locator: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/7408190/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON
  accessed_at: '2026-12-13T09:01:34.967525Z'
  support: context_only
  summary: Complete native CID, molecular formula, charge, IUPAC name, InChI and InChIKey
    read.
  snapshot_sha256: 160ef7a6f9539c3b9e84ac59d5aea40d687bc48eacd59a909af6620f344c18b3
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI:57762-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57762
  accessed_at: '2026-12-13T08:46:21.155222Z'
  support: context_only
  summary: Native active chemical identity, label, synonyms, formula, charge, InChI
    and structure strings read.
  snapshot_sha256: 910ed01883edbaa4cc6176eaf3408021cbf0fcc2ced175d923607f321849f2d7
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1099/ijsem.0.002327
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5845750/fullTextXML
  accessed_at: '2026-12-13T08:49:05.057395Z'
  support: supports
  summary: Native identity, API ZYM methods paragraph and complete Table 1 including
    caption rechecked for valine positivity. Earlier whole-body inspection is retained
    as prior scope, not repeated here.
  snapshot_sha256: 16cfa7c4d72bef29896f627f73f5d2026aae0d58b7c9d6bbaeee39cd49b5ea86
- evidence_id: source-15
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T08:49:05.057395Z'
  support: context_only
  summary: Native water accession, label, definition, formula, charge and standard
    InChI rechecked.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI:17064-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17064
  accessed_at: '2026-12-13T09:00:11.581993Z'
  support: context_only
  summary: Native exact active term, label, formula, charge, definition and structural
    identifiers rechecked.
  snapshot_sha256: 81a91307e2ec25be14d8068188d5d630f7900de3accdec6027eecd56a35ad50a
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular phenotype and molecular-function boundary
  outcome: supported
  summary: The retained definition describes cellular enzyme production. GO:0004177
    is a broad aminopeptidase function with EC 3.4.11.1 as a narrower match; it is
    not an exact organism-level phenotype class. The external-xref gap and PROPOSED
    disposition remain unchanged.
  target_ids:
  - traitmech:000144
  evidence_ids:
  - source-11
  - source-2
- assessment_id: protein-function
  area: graph
  topic: Representative M42 member and measured valyl reporter turnover
  outcome: supported
  summary: Edge 0 assigns aminopeptidase function using the primary biochemical study.
    Table 2 reports TmPep1050 Val-pNA activity of 14.3 ± 1.8 µmol p-nitroaniline min−1
    µmol enzyme−1, with SEM. Its Leu-pNA activity is higher. The table gives no replicate
    count; three independent experiments refers to Table 4 kinetics. Broad IPR008007
    membership does not establish uniform valine specificity.
  target_ids:
  - traitmech:000144
  evidence_ids:
  - source-6
  - source-7
  - source-10
- assessment_id: sequence
  area: evidence
  topic: Matched reference with explicit annotation discrepancy
  outcome: supported
  summary: Q9X0E0 entry 132/sequence 1 is an unreviewed 331-residue protein-level
    reference matching TM_1050 and PDB 3ISX in the primary paper. UP000008183 separately
    confirms MSB8 taxon 243274. The current submission name remains Endoglucanase,
    and the entry does not cite the 2012 biochemical paper. The primary assay controls
    function; raw genome and historical construct sequence were not independently
    authenticated. Later structural citations and inferred cofactor annotations are
    separate leads.
  target_ids:
  - traitmech:000144
  evidence_ids:
  - source-8
  - source-9
  - source-6
- assessment_id: chemistry
  area: graph
  topic: Exact substrate and inferred net products
  outcome: supported
  summary: Edges 1–4 model neutral (2S) valyl-p-nitroanilide plus water yielding valine
    zwitterion and 4-nitroaniline. The native registry structures balance C11H17N3O4
    with zero net charge on each side. Reporter release is measured; free-valine structure,
    water input and product protonation are chemical interpretations. Separate carboxypeptidase
    assays do not quantify both arylamide products. No salt identity, D-Val selectivity
    or API substrate equivalence is inferred.
  target_ids:
  - traitmech:000144
  evidence_ids:
  - source-6
  - source-12
  - source-13
  - source-16
  - source-15
- assessment_id: conditional-observations
  area: completeness
  topic: Substrate-specific assay and mechanistic limits
  outcome: supported
  summary: Substrate profiling used 60°C, MOPS pH 7, 10% methanol and 2.5 mM Val-pNA.
    The Val-row table footnote does not independently specify its cobalt conditions.
    Metal, chelator, bestatin, pH and temperature measurements used the leucine reporter;
    Table 4 kinetics cover Leu, Ile and Met, not Val. No Val-specific metal response,
    obligatory oligomer, atomic mechanism, native secretion or proteasome pathway
    edge is added. The labeled Table 2 controls the reversed leucine enzyme/value
    order in the Discussion.
  target_ids:
  - traitmech:000144
  evidence_ids:
  - source-6
  - source-7
- assessment_id: phenotype
  area: graph
  topic: Recombinant production and diagnostic isolate scope
  outcome: supported
  summary: Edge 5 uses expression in E. coli followed by purified-enzyme turnover
    as a representative microbial biochemical route. It does not establish native
    MSB8 API ZYM positivity. Native 2022 Table 1 and the 2023 corrected G. harenae
    protologue support CPCC 101083 positivity and KCTC 62854; current taxonomy agrees.
    The WiKim39 comparison panel supports diagnostic positivity without identifying
    an M42 allele. Genome accessions do not supply that causal attribution.
  target_ids:
  - traitmech:000144
  evidence_ids:
  - source-6
  - source-2
  - source-4
  - source-5
  - source-14
- assessment_id: source-scope
  area: evidence
  topic: Native source inspection and rejected candidate boundaries
  outcome: supported
  summary: The 2012 native XML and original publisher PDF were inspected; PDF body
    text was read through Discussion and page 4 tables were visually checked. Other
    original figure pixels, supplements and coordinates remain uninspected. The 2022
    selected methods and phenotype sections, complete corrigendum and 2017 API table
    were rechecked. The earlier PepN/Val-AMC candidate was excluded because its unreviewed
    example did not meet proteome/structure requirements; its valid substrate result
    was not transferred to M42.
  target_ids:
  - traitmech:000144
  evidence_ids:
  - source-6
  - source-7
  - source-2
  - source-4
  - source-14
- assessment_id: provenance
  area: provenance
  topic: Verified originals and guarded exact-commit validation
  outcome: supported
  summary: Sixteen selected native objects and eleven revised exact evidence occurrences
    verify locally. Thirteen sources were newly registered and three existing objects
    reverified; Drive publication remains pending. The preliminary M42 snippet audit
    was retained and its findings corrected before curation. Guarded writer/history,
    maintained products, focused live protein audit and exact-source-commit QC passed.
    The preceding leucine CBORG probes returned budget errors; no fresh valine probe,
    paid call or independent sign-off is claimed.
  target_ids:
  - traitmech:000144
  evidence_ids:
  - source-7
  - source-8
  - source-9
  - source-14
  - source-15
findings: []
actions: []
links:
- research/valine_arylamidase_activity-causal-sources-2026-12-13.json
- research/valine_arylamidase_activity-causal-research-2026-12-13.md
- history/records/valine_arylamidase_activity/2026-12-13T091647Z-codex-5eaa0d.yaml
limitations:
- Author self-review only; no independent or human sign-off, paid research, status
  promotion, PR or merge.
- The 2012 primary paper was acquired as native XML and publisher PDF. Its body text
  was read through Discussion; native Methods, biochemical Results and Tables 1–4
  were checked. Original PDF page 4 was rendered and visually inspected, including
  Tables 1 and 2 and their units and footnotes. Other page pixels, original Figures
  1–3, supplements, structure coordinates and cited full papers were not independently
  inspected. The first indexed-metadata acquisition failed with HTTP 503 and remains
  unselected.
- The selected enzyme was expressed in E. coli MC1061 and purified before assay. TM1050
  and PDB 3ISX match current Q9X0E0 entry 132/sequence 1, a 331-residue unreviewed
  reference with protein-level evidence. Native UP000008183 independently confirms
  MSB8 taxon 243274 and strain aliases. Complete historical construct sequence, raw
  genome and BioSample records were not inspected. The entry still uses the submission
  name Endoglucanase and does not cite the 2012 biochemical paper; primary experiments
  control the functional interpretation.
- Table 2 reports TmPep1050 Val-pNA activity of 14.3 ± 1.8 µmol p-nitroaniline min−1
  µmol enzyme−1, with SEM, below its Leu-pNA activity. The table does not give its
  replicate count. The three-independent-experiment statement concerns Table 4 kinetics,
  which cover Leu, Ile and Met, not Val. No Val-specific kinetic constant is assigned.
  The Discussion reverses the labeled enzyme/value order for the leucine activities,
  so Table 2 controls these values.
- The broad M42 family IPR008007 contains members with different functions and substrate
  preferences. Its member-signature names and unchecked description are not evidence
  for uniform valine specificity. GO:0004177 is a broad aminopeptidase function with
  EC 3.4.11.1 as a narrower match; the artificial arylamide assay branch does not
  turn it into an exact cellular-phenotype class.
- PubChem:7408190 defines neutral (2S) valyl-p-nitroanilide; CHEBI:57762 and CHEBI:17064
  define valine zwitterion and free 4-nitroaniline. Net water input, explicit free-valine
  structure and product protonation are chemical interpretations. Reporter release
  does not independently quantify both products or prove D-Val selectivity, commercial
  salt identity, proton transport or API ZYM substrate equivalence. The carboxypeptidase
  amino-acid assays concern other substrates.
- Metal/EDTA, bestatin, pH and temperature measurements used the leucine reporter.
  Exact cobalt conditions for the Val row are not independently specified in that
  table footnote. No Val-specific metal response, exclusive physiological cofactor,
  obligatory oligomer state, catalytic-water geometry, native secretion, proteasome
  pathway, substrate uptake or growth-benefit edge is added. Later structural studies
  listed in UniProt remain uninspected leads.
- Native 2022 Table 1 and the corrected 2023 G. harenae protologue support CPCC 101083
  API ZYM positivity and the KCTC 62854 alias. The 2022 protologue used KCTC 62853
  incorrectly; its abstract already used the corrected number. Current taxonomy agrees
  with the corrigendum. The selected inspection of the 2022 source covers identity,
  Methods, Table 1 and the species description; unrelated genomic Results, figures
  and supplements are not claimed reviewed.
- The reused 2017 native XML was rechecked for API ZYM methods and complete Table
  1 including its caption. WiKim39 and the comparison panel support diagnostic positivity,
  not identification of an M42 allele or equivalence to the purified recombinant assay.
  Reported genome accessions and unrelated growth-temperature inconsistencies do not
  supply that mechanism.
- The first S. thermophilus PepN candidate had direct low Val-AMC activity evidence,
  but Q9X9P5 lacks the proteome or qualifying experimental structure required for
  an unreviewed protein example. It was not applied. Its registered sources and private
  draft remain research context; none are silently reassigned to TmPep1050 or substituted
  for Val-pNA chemistry. PhTET3 was excluded because its table reports zero Val-AMC
  activity; 0.5 is the substrate concentration. The inspected Vibrio PepN table does
  not identify its valine reporter.
- Sixteen selected native objects and eleven exact evidence occurrences verify locally.
  Thirteen sources were registered after final lookup review and three reuses reverified.
  Drive publication remains pending, not shared. List-zero/get-one does not establish
  remote absence; lookup-at-fetch snapshots and failed retrievals remain distinct.
  The original water retrieval timestamp is unknown. No library pins, timeouts or
  allowlists were changed.
- Valency, Tavily and Context7 returned budget errors during the immediately preceding
  leucine research; no fresh valine probe or successful CBORG result is claimed. Web
  discovery, native public sources and the configured literature library supplied
  evidence.
tags:
- microbiology
- valine-arylamidase
- aminopeptidase
- hydrolysis
```
