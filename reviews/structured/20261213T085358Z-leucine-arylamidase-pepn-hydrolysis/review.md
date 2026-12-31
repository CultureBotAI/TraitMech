# Leucine arylamidase: representative bacterial PepN hydrolysis

- Review: 20261213T085358Z-leucine-arylamidase-pepn-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T07:56:31Z
- Finished UTC: 2026-12-13T08:53:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a representative microbial leucyl-arylamide reaction, its versioned Wg2 protein reference and diagnostic phenotype evidence. Keep chemical product interpretation, inferred annotations and source-access limits explicit.

## Scope And Provenance

Complete record, all seven nodes and six edges, protein and canonical examples, sources, discussions, history and affected products.

Selection: One microbial enzyme-activity record; no whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4ef3be1077473a9a89321c4ff9e85b360b990b1f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000143 | data/traits/physiology/leucine_arylamidase_activity.yaml | maintained | leucine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000143 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000143 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000143 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000143 | Rendered scientific fields agree; unchanged definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000143 | Fourteen objects, including one derived text extraction, and eleven exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000143 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000143 | Current P0C2T8 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular phenotype and molecular-function boundary

identity: supported. Targets: traitmech:000143.

The cellular enzyme-production definition remains separate from GO:0016285, a broad aminopeptidase function with EC 3.4.11.2 as a narrower match. The GO label does not assign alanine preference to Wg2. The obsolete leucyl-aminopeptidase class does not resolve the organism-level xref gap. PROPOSED status remains unchanged.

### Representative family member and measured substrate turnover

graph: supported. Targets: traitmech:000143.

Edge 0 connects the characterized Wg2 enzyme with aminopeptidase activity. Extracted Table 3 reports Leu-pNA activity at 24% of Lys-pNA. IPR034016 is a broad aminopeptidase N-type family; its unchecked mammalian narrative and family membership alone do not establish bacterial substrate specificity.

### Matched Wg2 reference and abstract-level gene linkage

evidence: supported. Targets: traitmech:000143.

P0C2T8 entry 68/sequence 1 is reviewed, 846 residues, taxon 1359 and protein-level evidence. Both native citations name Wg2; chain 2–846 reflects initiator-Met removal. There is no Proteomes cross-reference. The 1992 native abstract links an 846-residue gene product to recombinant activity without naming the assay substrate or measuring metal coordination. MG1363 A2RI32 is a separate reference. No raw sequence accession is assigned from the unexamined GenBank list.

### Exact substrate and inferred net products

graph: supported. Targets: traitmech:000143.

Edges 1–4 model neutral (2S) leucyl-p-nitroanilide and water yielding leucine zwitterion and 4-nitroaniline. Registry structures balance C12H19N3O4 with net charge zero on each side. The chromogenic assay supports cleavage, while explicit product structures, water input and protonation are chemical interpretations. Peptide TLC does not identify both arylamide products. The source calls the released chromophore p-nitroanilide; the graph explicitly normalizes the free amine. No stereoselectivity or API-substrate equivalence is claimed.

### Metal rescue and localization remain conditional

completeness: supported. Targets: traitmech:000143.

The source reports chelator-dependent Zn/Co rescue and proposes extracellular location and signal processing. These observations do not establish atomic metal geometry, an exclusive zinc requirement, cysteine catalysis or obligatory secretion. Current inferred ligand annotations and initiator-Met processing do not turn those proposals into demonstrated mechanisms. No such edges are added.

### Cellular production and diagnostic panels

graph: supported. Targets: traitmech:000143.

Edge 5 uses Wg2 cell-extract activity to support a representative cellular route. Native 2017 API ZYM results support WiKim39 positivity; current taxonomy confirms Companilactobacillus allii and its aliases. This does not identify a causal enzyme from reported genome accessions. The 2021 three-isolate panel was selected after urease screening; positivity does not establish secretion, PepN identity or environmental prevalence. Inconsistent nearest-relative labels and unrelated growth-temperature statements are not exported.

### Original evidence and derived extraction boundaries

evidence: supported. Targets: traitmech:000143.

The 2017 native XML body and both tables were read; the reused 2021 XML was rechecked for relevant methods, results and Table 2. The 1990 paper is a publisher-derived text extraction, with original PDF requests blocked and screenshot attempts yielding text only. The 1992 study remains native-abstract-level. Failed retrievals remain unselected; neither original pixels nor full genomic files are claimed inspected.

### Verified sources and guarded exact-commit validation

provenance: supported. Targets: traitmech:000143.

Fourteen objects comprise thirteen native originals and one derived extraction; eleven exact evidence occurrences verify locally. Twelve selected sources were registered after final lookup review and two existing sources reverified. Drive publication remains pending. Provider retrieval time for the derived extract and original water retrieval time remain unknown. Guarded writer/history, maintained products, focused live protein audit and exact-source-commit QC passed. Fresh CBORG Valency, Tavily and Context7 probes returned budget errors; sanitized outcomes are retained privately.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1099/ijsem.0.002327; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1099%2Fijsem.0.002327&amp;format=json&amp;resultType=core | supports | Native publication identity and complete indexed primary abstract read. The abstract supports WiKim39 type-strain identity and taxonomy at publication but does not report the leucine-arylamidase assay, protein identity or products. Full text is required for the existing phenotype quotation. |
| source-2 | doi:10.1099/ijsem.0.002327; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5845750/fullTextXML | supports | Native identity/license and complete body text, both tables and figure captions inspected, with the indexed abstract checked separately. Original figure pixels, supplementary material, raw genome sequences and full reference papers were not independently inspected. |
| source-3 | doi:10.1128/aem.56.2.526-532.1990; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Faem.56.2.526-532.1990&amp;format=json&amp;resultType=core | supports | Native publication identity and entire indexed primary abstract inspected. Full paper, figures and substrate table remain to be acquired; abstract does not directly report leucine-arylamide turnover. |
| source-4 | source:uniprot:P0C2T8-json; https://rest.uniprot.org/uniprotkb/P0C2T8.json | context_only | Native identity, audit, genes, complete sequence, protein existence, reference metadata, feature evidence, function/localization/cofactor annotations and cross-references inspected. |
| source-5 | source:uniprot-taxonomy:1847728-json; https://rest.uniprot.org/taxonomy/1847728.json | context_only | Complete native taxonomy JSON, current name, rank, activity, parent, synonyms, strain aliases and lineage inspected. |
| source-6 | source:pubmed:PMID1563625-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=1563625&amp;retmode=xml | supports | Native publication identity, complete primary abstract and GenBank cross-reference list inspected. Full article, original figures, genomic sequence files and recombinant-assay details were not inspected. |
| source-7 | source:interpro:IPR034016-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR034016/ | context_only | Native accession, family type, member signature, complete descriptive text and metadata inspected. |
| source-8 | source:pubchem:CID2733285-properties-json; https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/2733285/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON | context_only | Complete native property JSON inspected: CID, molecular formula, IUPAC name, InChI, InChIKey and formal charge. |
| source-9 | source:ols:GO:0016285-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016285 | context_only | Native exact term, active status, definition, synonyms, annotations, cross-references and available structural identifiers inspected. |
| source-10 | source:ols:CHEBI:57427-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57427 | context_only | Native exact term, active status, definition, synonyms, annotations, cross-references and available structural identifiers inspected. |
| source-11 | source:ols:CHEBI:17064-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17064 | context_only | Native exact term, active status, definition, synonyms, annotations, cross-references and available structural identifiers inspected. |
| source-12 | source:web:tan1990-wg2-publisher-pdf-text-extract; https://journals.asm.org/doi/pdf/10.1128/aem.56.2.526-532.1990 | supports | Publisher-derived body text through discussion, extracted tables and figure captions inspected. Original PDF, table/figure pixels and full cited papers were not acquired or inspected. Extracted units and typography are not treated as verified pixels. |
| source-13 | doi:10.1155/2021/8888641; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8286177/fullTextXML | supports | Native JATS identity and license, Methods 2.8, Results 3.1 including sampling and strain-assignment discrepancies, Results 3.3 and complete Table 2 reread for leucine arylamidase. No original figure pixels or raw sequences inspected. |
| source-14 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identity, label, definition, formula, charge and standard InChI read. Original acquisition timestamp and catalog provenance retained. |

## Limits And Additional Notes

- Author self-review only; no independent or human sign-off, paid research, status promotion, PR or merge.
- The 1990 Wg2 purification paper was inspected as publisher-derived PDF text. Native PDF requests returned access errors and the PMC HTML response was a browser challenge. The attempted web screenshots supplied text handles only. Original PDF and table/figure pixels were not acquired or inspected; extracted typography and units are not verified against page pixels.
- The 1992 Wg2 sequence paper was read through a native PubMed primary abstract, after two Europe PMC requests timed out. Full methods, original figures and genomic sequence files were not inspected. The indexed GenBank list is not used to assign a specific coding sequence without a separate identity chain.
- Native current P0C2T8 entry 68/sequence 1 is a reviewed 846-residue PepN/Lap reference with protein-level evidence and taxon 1359. Both native citations name Wg2. Initiator-Met removal gives chain 2–846; current active-site and metal-ligand annotations include inference. No Proteomes cross-reference is present, and no genome or exact historical construct identity is invented. MG1363 A2RI32 and its distinct genetic studies are not substituted.
- The graph represents one leucyl-arylamide branch of a broad aminopeptidase function. GO:0016285 has a narrower match to EC 3.4.11.2 and is not an exact organism-level trait equivalent. Its general alanine-preference wording does not override Wg2 substrate measurements. The retained ontology gap is consistent with obsolete GO:0004178 and its broader suggested replacements.
- IPR034016 is a broad aminopeptidase N-type family, not a substrate-specific identity. Its description is unchecked and includes mammalian topology, immunity and receptor roles. Those claims are not transferred to the bacterial example.
- PubChem2733285 defines a neutral (2S) leucyl-p-nitroanilide parent; ChEBI:57427 and CHEBI:17064 define leucine zwitterion and 4-nitroaniline. Water input and explicit product structures are a balanced net chemistry interpretation. Chromogenic turnover is not independent structural quantification of both arylamide products, enantioselectivity, acid-base speciation or proton transport; peptide TLC is a different assay. The primary extracted text calls the chromophore p-nitroanilide, while the graph explicitly identifies the interpreted free amine.
- Metal-rescue, reactive-thiol and localization observations remain source-conditional. No direct atomic coordination, exclusive zinc requirement, cysteine catalytic intermediate, obligatory extracellular location, signal peptide, nutrient uptake or growth-benefit edge is added.
- The 2017 assay paper was inspected as native XML, including both tables and body text. Its growth-temperature statements are internally inconsistent and are not exported. Current taxonomy 1847728 confirms the Companilactobacillus allii name and WiKim39 aliases. The reported genome accessions do not identify a causal arylamidase allele.
- The reused 2021 native XML was rechecked for isolate selection, assay methods, relevant results and Table 2. Three urease-selected isolates are not a prevalence sample. API ZYM positivity does not establish secretion, PepN identity, complete alleles or equivalence to the purified Wg2 substrate assay. Inconsistent nearest-relative labels are not resolved by assuming exact stock identity.
- Fourteen selected objects comprise thirteen native originals and one derived extraction. Twelve sources were registered after final lookup review; soil XML and water were reverified without reimport. Eleven exact evidence occurrences were checked with at most 25 quoted words per paper. Original snapshots and lookup-at-fetch states are preserved; list-zero/get-one is not proof of remote absence. Drive publication remains pending, not shared. No library pins, timeouts or allowlists were changed.
- Fresh CBORG Valency, Tavily and Context7 calls returned budget errors, retained privately with personal information removed. Web discovery, native public registry/primary-text APIs and the configured literature library supplied evidence. The exact-identifier local-Zotero/OpenAlex lookup for the 1990 paper yielded no usable acquired PDF; this is not an exhaustive full-text-absence claim.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T085358Z-leucine-arylamidase-pepn-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Leucine arylamidase: representative bacterial PepN hydrolysis'
started_at: '2026-12-13T07:56:31Z'
finished_at: '2026-12-13T08:53:58Z'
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
summary: Assess a representative microbial leucyl-arylamide reaction, its versioned
  Wg2 protein reference and diagnostic phenotype evidence. Keep chemical product interpretation,
  inferred annotations and source-access limits explicit.
source:
  git_revision: 4ef3be1077473a9a89321c4ff9e85b360b990b1f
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
    sha256: e75fa817aa322d1777b2d53a4739769e754af54f8ab913a3e9affa3b01902f40
    role: context
  - path: app/dashboard/priority.json
    sha256: bebced7bb4256a264a890d5d3db42b7b7d9a832d6d1281df979d34b889b21e01
    role: context
  - path: app/discussions/data.js
    sha256: 19c7d74fe4f23ebdcbf0f1f00c9177219946e455e6ebfa9a6bd23cd4ad5f3c66
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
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
  - path: history/records/leucine_arylamidase_activity/2026-12-13T083214Z-codex-74eef1.yaml
    sha256: 95b3981e359ade61f2fdc9ff4360d554d78ffaa4074bd15f8c875094d44ed61f
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 7e58de1860957381f97b41ec439d3941bb3767685bdb0b7c8b5c44c6b400ffed
    role: context
  - path: pages/category/physiology.html
    sha256: fdd1b39fc85f76b45e93afbc0c41e5d62d444d0527bcb025b2e3098a2c9ac449
    role: context
  - path: pages/data/traits.json
    sha256: 3ca0a9b2d5494ec5f1cdf8b143d48162475de9c1c857071de7a22760ca664f41
    role: context
  - path: pages/traits/physiology/leucine_arylamidase_activity.html
    sha256: b340f070f82eea9406b021da3bb99893c2b17512e305095d71fef81059ad2f8b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e8a10920f039d513d41e627142140a12eb3f5196da7e37c72ac0844cca950f8a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 608228e08e7790469f77c167271a9e6698467a676f7ebd6f52b54c489efe044d
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 51c7edcc9998422a69d8ddfd41aad868d6cb336bd88889c2c9b6ef144078d97b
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
    sha256: 4d341b29af209e40765227e2706d8acc20f7119f82800fd469f84dab3b82717f
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c654c7fb286efddedf6f6a4249539234a662870c577e262048809e7ddf89383a
    role: context
  - path: research/acid_phosphatase_activity-causal-sources-2026-12-12.json
    sha256: 5fd95bf71d587e98884319e55e69487fe04ef8e715f57eae25d2cc6430ed95df
    role: context
  - path: research/alkaline_phosphatase_activity-causal-sources-2026-12-13.json
    sha256: 441117d8f1a401ec1b9c54aac6544e44e5701cc32ae641652c0db60fe0faed46
    role: context
  - path: research/leucine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 7e2ce9aa4ca35d127273e190d23e0539cad725330c37885b7858f6dc26348dba
    role: context
  - path: research/leucine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: b309afe0524a1245304b2ccb27a69d08e29c27415d97bd9842e9133186c1c84a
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
- target_id: traitmech:000143
  path: data/traits/physiology/leucine_arylamidase_activity.yaml
  label: leucine arylamidase activity
  kind: maintained
  ownership_note: Guarded record curation with append-only history and maintained
    products. Identifier, definition, parent, external-xref gap and PROPOSED disposition
    retained.
scope:
  description: Complete record, all seven nodes and six edges, protein and canonical
    examples, sources, discussions, history and affected products.
  selection: One microbial enzyme-activity record; no whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000143
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Original 1990 PDF and figure/table pixels, full 1992 article and raw genomic
      sequence files, exact causal enzyme sequences in diagnostic isolates.
  - target: Unestablished physiology
    reason: Universal family specificity, obligatory secretion, atomic metal coordination,
      exact API substrate equivalence, nutrient uptake and growth benefit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000143
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000143
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000143
  command: uv run --offline python .temp/causal-20261210/inspect_leucine_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; unchanged definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000143
  command: uv run --offline python .temp/causal-20261210/verify_leucine_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fourteen objects, including one derived text extraction, and eleven exact
    evidence occurrences verify locally; publication remains pending.
  target_ids:
  - traitmech:000143
  command: uv run --offline python .temp/causal-20261210/verify_leucine_sources_v2.py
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
  - traitmech:000143
  command: uv run --offline python .temp/causal-20261210/check_leucine_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current P0C2T8 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000143
  command: uv run --offline python .temp/causal-20261210/run_leucine_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1099/ijsem.0.002327
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1099%2Fijsem.0.002327&format=json&resultType=core
  accessed_at: '2026-12-13T08:01:03.206523Z'
  support: supports
  summary: Native publication identity and complete indexed primary abstract read.
    The abstract supports WiKim39 type-strain identity and taxonomy at publication
    but does not report the leucine-arylamidase assay, protein identity or products.
    Full text is required for the existing phenotype quotation.
  snapshot_sha256: 31b39fac1bdae2fc9221f2fa0a50b16179d56f106075b74337d8695a7428ed15
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1099/ijsem.0.002327
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5845750/fullTextXML
  accessed_at: '2026-12-13T08:04:34.346367Z'
  support: supports
  summary: Native identity/license and complete body text, both tables and figure
    captions inspected, with the indexed abstract checked separately. Original figure
    pixels, supplementary material, raw genome sequences and full reference papers
    were not independently inspected.
  snapshot_sha256: 16cfa7c4d72bef29896f627f73f5d2026aae0d58b7c9d6bbaeee39cd49b5ea86
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/aem.56.2.526-532.1990
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Faem.56.2.526-532.1990&format=json&resultType=core
  accessed_at: '2026-12-13T08:04:34.348620Z'
  support: supports
  summary: Native publication identity and entire indexed primary abstract inspected.
    Full paper, figures and substrate table remain to be acquired; abstract does not
    directly report leucine-arylamide turnover.
  snapshot_sha256: 79c42dccfe1b851a0e90ae236b3895f1d7775a6376c2908122b34e7b42804e17
- evidence_id: source-4
  kind: database
  reference: source:uniprot:P0C2T8-json
  locator: https://rest.uniprot.org/uniprotkb/P0C2T8.json
  accessed_at: '2026-12-13T08:12:05.673234Z'
  support: context_only
  summary: Native identity, audit, genes, complete sequence, protein existence, reference
    metadata, feature evidence, function/localization/cofactor annotations and cross-references
    inspected.
  snapshot_sha256: fdefbeaaf48ba93dc2a7ca8cff0d6d79b6779eb1a7cd56bf0fe967b7d12747b3
- evidence_id: source-5
  kind: database
  reference: source:uniprot-taxonomy:1847728-json
  locator: https://rest.uniprot.org/taxonomy/1847728.json
  accessed_at: '2026-12-13T08:12:05.675246Z'
  support: context_only
  summary: Complete native taxonomy JSON, current name, rank, activity, parent, synonyms,
    strain aliases and lineage inspected.
  snapshot_sha256: 2421c22f7c997a29ed76719708d13d2c3865dbda26bcac8fc2263644c994b792
- evidence_id: source-6
  kind: primary_source
  reference: source:pubmed:PMID1563625-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=1563625&retmode=xml
  accessed_at: '2026-12-13T08:15:06.482722Z'
  support: supports
  summary: Native publication identity, complete primary abstract and GenBank cross-reference
    list inspected. Full article, original figures, genomic sequence files and recombinant-assay
    details were not inspected.
  snapshot_sha256: 9249fa628c29aafd19931ff0beb792509ef719ad585d2b817dc96db1095e5d9c
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR034016-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR034016/
  accessed_at: '2026-12-13T08:17:22.587689Z'
  support: context_only
  summary: Native accession, family type, member signature, complete descriptive text
    and metadata inspected.
  snapshot_sha256: cfcf2033b2fbc63082d6fe0eae4046446110027a63eaa93294ec45ffd4113b9d
- evidence_id: source-8
  kind: database
  reference: source:pubchem:CID2733285-properties-json
  locator: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/2733285/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON
  accessed_at: '2026-12-13T08:17:22.590040Z'
  support: context_only
  summary: 'Complete native property JSON inspected: CID, molecular formula, IUPAC
    name, InChI, InChIKey and formal charge.'
  snapshot_sha256: f513a49bb520417154e459ba7acaa02eaad44fe60c09cbfcd39dabe35049c118
- evidence_id: source-9
  kind: database
  reference: source:ols:GO:0016285-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016285
  accessed_at: '2026-12-13T08:17:22.591336Z'
  support: context_only
  summary: Native exact term, active status, definition, synonyms, annotations, cross-references
    and available structural identifiers inspected.
  snapshot_sha256: 83e99a9afe223809d27756f9bd2fe39a00c0207e773a73225175188a61dc0379
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI:57427-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57427
  accessed_at: '2026-12-13T08:17:22.592328Z'
  support: context_only
  summary: Native exact term, active status, definition, synonyms, annotations, cross-references
    and available structural identifiers inspected.
  snapshot_sha256: 3a81cc8c706ef339cc948766b37ff0baa6fc66f92a96a414d59ff60853cd7ac9
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI:17064-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17064
  accessed_at: '2026-12-13T08:17:22.593755Z'
  support: context_only
  summary: Native exact term, active status, definition, synonyms, annotations, cross-references
    and available structural identifiers inspected.
  snapshot_sha256: 81a91307e2ec25be14d8068188d5d630f7900de3accdec6027eecd56a35ad50a
- evidence_id: source-12
  kind: primary_source
  reference: source:web:tan1990-wg2-publisher-pdf-text-extract
  locator: https://journals.asm.org/doi/pdf/10.1128/aem.56.2.526-532.1990
  accessed_at: '2026-12-13T08:17:22.596055Z'
  support: supports
  summary: Publisher-derived body text through discussion, extracted tables and figure
    captions inspected. Original PDF, table/figure pixels and full cited papers were
    not acquired or inspected. Extracted units and typography are not treated as verified
    pixels.
  snapshot_sha256: 1c4a1fb050d6dcd086f60b9de8ac9d11f84a69c4673524c7852c669ec37ad2a4
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1155/2021/8888641
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8286177/fullTextXML
  accessed_at: '2026-12-13T07:59:53.366435Z'
  support: supports
  summary: Native JATS identity and license, Methods 2.8, Results 3.1 including sampling
    and strain-assignment discrepancies, Results 3.3 and complete Table 2 reread for
    leucine arylamidase. No original figure pixels or raw sequences inspected.
  snapshot_sha256: 233c3e19323c48ff662ae8b0a73996106c27a0e6f6a0aaef0b69a1ab227eb1fc
- evidence_id: source-14
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T08:18:18.398347Z'
  support: context_only
  summary: Native water identity, label, definition, formula, charge and standard
    InChI read. Original acquisition timestamp and catalog provenance retained.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular phenotype and molecular-function boundary
  outcome: supported
  summary: The cellular enzyme-production definition remains separate from GO:0016285,
    a broad aminopeptidase function with EC 3.4.11.2 as a narrower match. The GO label
    does not assign alanine preference to Wg2. The obsolete leucyl-aminopeptidase
    class does not resolve the organism-level xref gap. PROPOSED status remains unchanged.
  target_ids:
  - traitmech:000143
  evidence_ids:
  - source-9
  - source-2
- assessment_id: protein-function
  area: graph
  topic: Representative family member and measured substrate turnover
  outcome: supported
  summary: Edge 0 connects the characterized Wg2 enzyme with aminopeptidase activity.
    Extracted Table 3 reports Leu-pNA activity at 24% of Lys-pNA. IPR034016 is a broad
    aminopeptidase N-type family; its unchecked mammalian narrative and family membership
    alone do not establish bacterial substrate specificity.
  target_ids:
  - traitmech:000143
  evidence_ids:
  - source-12
  - source-7
  - source-4
- assessment_id: sequence
  area: evidence
  topic: Matched Wg2 reference and abstract-level gene linkage
  outcome: supported
  summary: P0C2T8 entry 68/sequence 1 is reviewed, 846 residues, taxon 1359 and protein-level
    evidence. Both native citations name Wg2; chain 2–846 reflects initiator-Met removal.
    There is no Proteomes cross-reference. The 1992 native abstract links an 846-residue
    gene product to recombinant activity without naming the assay substrate or measuring
    metal coordination. MG1363 A2RI32 is a separate reference. No raw sequence accession
    is assigned from the unexamined GenBank list.
  target_ids:
  - traitmech:000143
  evidence_ids:
  - source-4
  - source-6
- assessment_id: chemistry
  area: graph
  topic: Exact substrate and inferred net products
  outcome: supported
  summary: Edges 1–4 model neutral (2S) leucyl-p-nitroanilide and water yielding leucine
    zwitterion and 4-nitroaniline. Registry structures balance C12H19N3O4 with net
    charge zero on each side. The chromogenic assay supports cleavage, while explicit
    product structures, water input and protonation are chemical interpretations.
    Peptide TLC does not identify both arylamide products. The source calls the released
    chromophore p-nitroanilide; the graph explicitly normalizes the free amine. No
    stereoselectivity or API-substrate equivalence is claimed.
  target_ids:
  - traitmech:000143
  evidence_ids:
  - source-12
  - source-8
  - source-10
  - source-11
  - source-14
- assessment_id: conditional-observations
  area: completeness
  topic: Metal rescue and localization remain conditional
  outcome: supported
  summary: The source reports chelator-dependent Zn/Co rescue and proposes extracellular
    location and signal processing. These observations do not establish atomic metal
    geometry, an exclusive zinc requirement, cysteine catalysis or obligatory secretion.
    Current inferred ligand annotations and initiator-Met processing do not turn those
    proposals into demonstrated mechanisms. No such edges are added.
  target_ids:
  - traitmech:000143
  evidence_ids:
  - source-12
  - source-4
- assessment_id: phenotype
  area: graph
  topic: Cellular production and diagnostic panels
  outcome: supported
  summary: Edge 5 uses Wg2 cell-extract activity to support a representative cellular
    route. Native 2017 API ZYM results support WiKim39 positivity; current taxonomy
    confirms Companilactobacillus allii and its aliases. This does not identify a
    causal enzyme from reported genome accessions. The 2021 three-isolate panel was
    selected after urease screening; positivity does not establish secretion, PepN
    identity or environmental prevalence. Inconsistent nearest-relative labels and
    unrelated growth-temperature statements are not exported.
  target_ids:
  - traitmech:000143
  evidence_ids:
  - source-12
  - source-2
  - source-5
  - source-13
- assessment_id: source-scope
  area: evidence
  topic: Original evidence and derived extraction boundaries
  outcome: supported
  summary: The 2017 native XML body and both tables were read; the reused 2021 XML
    was rechecked for relevant methods, results and Table 2. The 1990 paper is a publisher-derived
    text extraction, with original PDF requests blocked and screenshot attempts yielding
    text only. The 1992 study remains native-abstract-level. Failed retrievals remain
    unselected; neither original pixels nor full genomic files are claimed inspected.
  target_ids:
  - traitmech:000143
  evidence_ids:
  - source-2
  - source-13
  - source-3
  - source-12
  - source-6
- assessment_id: provenance
  area: provenance
  topic: Verified sources and guarded exact-commit validation
  outcome: supported
  summary: Fourteen objects comprise thirteen native originals and one derived extraction;
    eleven exact evidence occurrences verify locally. Twelve selected sources were
    registered after final lookup review and two existing sources reverified. Drive
    publication remains pending. Provider retrieval time for the derived extract and
    original water retrieval time remain unknown. Guarded writer/history, maintained
    products, focused live protein audit and exact-source-commit QC passed. Fresh
    CBORG Valency, Tavily and Context7 probes returned budget errors; sanitized outcomes
    are retained privately.
  target_ids:
  - traitmech:000143
  evidence_ids:
  - source-12
  - source-4
  - source-13
  - source-14
findings: []
actions: []
links:
- research/leucine_arylamidase_activity-causal-sources-2026-12-13.json
- research/leucine_arylamidase_activity-causal-research-2026-12-13.md
- history/records/leucine_arylamidase_activity/2026-12-13T083214Z-codex-74eef1.yaml
limitations:
- Author self-review only; no independent or human sign-off, paid research, status
  promotion, PR or merge.
- The 1990 Wg2 purification paper was inspected as publisher-derived PDF text. Native
  PDF requests returned access errors and the PMC HTML response was a browser challenge.
  The attempted web screenshots supplied text handles only. Original PDF and table/figure
  pixels were not acquired or inspected; extracted typography and units are not verified
  against page pixels.
- The 1992 Wg2 sequence paper was read through a native PubMed primary abstract, after
  two Europe PMC requests timed out. Full methods, original figures and genomic sequence
  files were not inspected. The indexed GenBank list is not used to assign a specific
  coding sequence without a separate identity chain.
- Native current P0C2T8 entry 68/sequence 1 is a reviewed 846-residue PepN/Lap reference
  with protein-level evidence and taxon 1359. Both native citations name Wg2. Initiator-Met
  removal gives chain 2–846; current active-site and metal-ligand annotations include
  inference. No Proteomes cross-reference is present, and no genome or exact historical
  construct identity is invented. MG1363 A2RI32 and its distinct genetic studies are
  not substituted.
- The graph represents one leucyl-arylamide branch of a broad aminopeptidase function.
  GO:0016285 has a narrower match to EC 3.4.11.2 and is not an exact organism-level
  trait equivalent. Its general alanine-preference wording does not override Wg2 substrate
  measurements. The retained ontology gap is consistent with obsolete GO:0004178 and
  its broader suggested replacements.
- IPR034016 is a broad aminopeptidase N-type family, not a substrate-specific identity.
  Its description is unchecked and includes mammalian topology, immunity and receptor
  roles. Those claims are not transferred to the bacterial example.
- PubChem2733285 defines a neutral (2S) leucyl-p-nitroanilide parent; ChEBI:57427
  and CHEBI:17064 define leucine zwitterion and 4-nitroaniline. Water input and explicit
  product structures are a balanced net chemistry interpretation. Chromogenic turnover
  is not independent structural quantification of both arylamide products, enantioselectivity,
  acid-base speciation or proton transport; peptide TLC is a different assay. The
  primary extracted text calls the chromophore p-nitroanilide, while the graph explicitly
  identifies the interpreted free amine.
- Metal-rescue, reactive-thiol and localization observations remain source-conditional.
  No direct atomic coordination, exclusive zinc requirement, cysteine catalytic intermediate,
  obligatory extracellular location, signal peptide, nutrient uptake or growth-benefit
  edge is added.
- The 2017 assay paper was inspected as native XML, including both tables and body
  text. Its growth-temperature statements are internally inconsistent and are not
  exported. Current taxonomy 1847728 confirms the Companilactobacillus allii name
  and WiKim39 aliases. The reported genome accessions do not identify a causal arylamidase
  allele.
- The reused 2021 native XML was rechecked for isolate selection, assay methods, relevant
  results and Table 2. Three urease-selected isolates are not a prevalence sample.
  API ZYM positivity does not establish secretion, PepN identity, complete alleles
  or equivalence to the purified Wg2 substrate assay. Inconsistent nearest-relative
  labels are not resolved by assuming exact stock identity.
- Fourteen selected objects comprise thirteen native originals and one derived extraction.
  Twelve sources were registered after final lookup review; soil XML and water were
  reverified without reimport. Eleven exact evidence occurrences were checked with
  at most 25 quoted words per paper. Original snapshots and lookup-at-fetch states
  are preserved; list-zero/get-one is not proof of remote absence. Drive publication
  remains pending, not shared. No library pins, timeouts or allowlists were changed.
- Fresh CBORG Valency, Tavily and Context7 calls returned budget errors, retained
  privately with personal information removed. Web discovery, native public registry/primary-text
  APIs and the configured literature library supplied evidence. The exact-identifier
  local-Zotero/OpenAlex lookup for the 1990 paper yielded no usable acquired PDF;
  this is not an exhaustive full-text-absence claim.
tags:
- microbiology
- leucine-arylamidase
- aminopeptidase
- hydrolysis
```
