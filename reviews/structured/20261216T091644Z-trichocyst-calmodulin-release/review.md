# Calmodulin and trichocyst discharge in Paramecium

- Review: 20261216T091644Z-trichocyst-calmodulin-release
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-15T20:29:51Z
- Finished UTC: 2026-12-16T09:16:44Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The cam1 comparison and recovery with wild-type CAM DNA link calmodulin to functional exocytotic sites and evoked discharge. The experiments leave open whether the assembly defect explains all of the change in secretion.

## Scope And Provenance

Complete trait record, four nodes, four edges, organism example, protein reference, all eight excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base aac90f6df216dca9e7563005d57a33e327f1af37.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000683 | data/traits/physiology/trichocyst_discharge.yaml | maintained | trichocyst discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000683 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000683 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000683 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000683 | Both rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000683 | The paired check verified 25 native files, one derived text extraction and 16 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000683 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000683 | The live reference check passed for UniProtKB:P07463. |
| live-abstract-snippets | failed | False | traitmech:000683 | Five excerpts matched abstracts and two came from full text. The service returned HTTP 503 for one reference. The original sources supplied all eight passages. |

## Scientific And Domain Assessments

### Evidence for external release

identity: supported. Targets: traitmech:000683.

Induced discharge in d4-2 supports the laboratory example. The comparison in P. caudatum separates a calcium response from successful expulsion. Fusion, extrusion and resealing can be distinguished. Calcium fluorescence or fusion alone therefore cannot substitute for cargo release.

### Calmodulin and assembly of functional sites

graph: supported. Targets: traitmech:000683.

The restrictive-temperature cam1 comparison shows fewer rosettes and deficient connecting material. Some control counts came from earlier work. Counts refer to membrane sites and cannot be interpreted as independent cultures. The phenotype varies with allele and temperature.

### Contribution to evoked discharge

graph: supported. Targets: traitmech:000683.

Table II reports recovery of both behavior and discharge in six surviving transformed clones. Eleven recovered neither. The rescue used wild-type CAM DNA. The experiment cannot identify a unique acute calcium sensor or demonstrate that purified calmodulin alone causes release.

### Why the order of assembly and release is inferred

graph: supported. Targets: traitmech:000683.

The temperature shifts, ultrastructure and genetic comparison together place functional site assembly upstream of external release. Figure 3 used ordinal fixed-cell scores, and growth phase influenced the time course. There was no independent manipulation of assembly that isolated its causal share. Successful extrusion supplies the phenotype.

### Calmodulin sequence and the d4-2 example

grounding: supported. Targets: traitmech:000683.

The reviewed 149-residue CAM sequence P07463 belongs to taxon 5888 and UP000000600. The mature chain omits the first residue, reconciling the two positions reported for the cam1 substitution. The 1990 paper provides the example. The 1993 study concerns stock 51 derivatives and cannot authenticate every clone by reference sequence.

### Limits of the Nd6 and Nd7 evidence

evidence: supported. Targets: traitmech:000683.

The Nd6 text extraction supports further review. Its cited UniProt accession is inactive. The 506-residue Nd7 entry lacks qualifying reference links. The supplementary comparison and archive inventories do not resolve these gaps. These findings do not exclude either protein biologically.

### Source coverage and record history

provenance: supported. Targets: traitmech:000683.

The review checked eight excerpts against the original sources. The manifest covers 17 files, with 17 awaiting receipt verification. Both ciliate records have separate event histories and share a validated source revision. The author verified the generated pages and search entries against the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/EC.4.12.2129-2139.2005; https://journals.asm.org/doi/full/10.1128/ec.4.12.2129-2139.2005 — Publisher text extraction on Nd6 complementation and silencing | context_only | The experiments implicate Nd6 in discharge. They leave membrane localization and exchange-factor activity unresolved. The extracted text does not include a new inspection of the original figure images. |
| source-2 | source:uniprot:paramecium-nd6-query:json; https://rest.uniprot.org/uniprotkb/search — UniProt organism and gene query | context_only | The query returned an empty results array. A gene-name search alone cannot establish the absence of the protein. |
| source-3 | source:uniprot:Q7Z102-json; https://rest.uniprot.org/uniprotkb/Q7Z102.json — UniProt status of Q7Z102 | context_only | The inactive entry points to UniParc UPI00001A9930. It does not supply an active replacement accession for this graph. |
| source-4 | source:uniprot:UPI00001A9930-uniparc-json; https://rest.uniprot.org/uniparc/UPI00001A9930.json — UniParc UPI00001A9930, sequence and three cross-references | context_only | The 1,925-residue sequence has an active EMBL reference to CAD97691. The inspected cross-references do not include an active UniProt accession. |
| source-5 | source:uniprot:P90641-json; https://rest.uniprot.org/uniprotkb/P90641.json — UniProt P90641, sequence, citations and reference links | context_only | The unreviewed 506-residue sequence links to the original Nd7 paper. The entry lacks the reference proteome or experimental structure needed to qualify a protein example here. |
| source-6 | source:uniprot:UPI000007B4F2-uniparc-json; https://rest.uniprot.org/uniparc/UPI000007B4F2.json — UniParc sequence and four cross-references | context_only | The 506-residue sequence matches P90641 exactly. This match confirms sequence continuity and leaves the reference context unresolved. |
| source-7 | source:unige:10.1038-s41564-020-00854-z-supplement-pdf; https://access.archive-ouverte.unige.ch/access/metadata/44ca1fc1-d3e5-43b5-a978-625d559a0c63/download — Aquilini supplementary PDF, rendered pages 4–7, selected text and Table 1 | context_only | The table identifies the historical Nd6 and Nd7 accessions Q7Z102 and P90641. The associated discussion supplies identity leads. It cannot establish a new rescue experiment in Paramecium. |
| source-8 | source:pmc:PMC305714:cloud-listing:xml; https://pmc-oa-opendata.s3.amazonaws.com/ — Complete archive listing for PMC305714 | context_only | The queried bucket returned zero keys for this prefix. The listing says nothing about access through other archives. |
| source-9 | doi:10.1083/jcb.111.6.2527; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2116420/fullTextXML — Abstract, full article text from OCR, five captions and Table I | supports | The study names the d4-2 derivative of stock 51 and reports induced discharge under defined laboratory conditions. Membrane integrity matters when interpreting release at low calcium. This reading did not include original figure images. |
| source-10 | doi:10.1016/s0143-4160(98)90030-6; https://kops.uni-konstanz.de/server/api/core/bitstreams/31462909-2a39-4575-a4a4-aab79a7149e8/content — Twelve original pages, including Figures 1–11 and their captions | supports | Local stimulation produced release from a subset of trichocysts in the wild type. The tnd1 comparison separates a calcium signal from successful expulsion. Neither the signal nor membrane fusion alone establishes discharge. |
| source-11 | pmid:7684653; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — PubMed abstract, comparison of fusion and extrusion | supports | At low external calcium the authors observed slow extrusion after stimulation. The abstract distinguishes fusion, expulsion, resealing and later cell death. The full article falls outside this assessment. |
| source-12 | doi:10.1002/j.1460-2075.1993.tb06012.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1002%2Fj.1460-2075.1993.tb06012.x — All six original pages, Figures 1–3 and Tables I–III | supports | At the restrictive temperature cam1 showed impaired assembly of functional sites and poor discharge. Six of the 17 surviving transformed clones recovered both behavior and release with wild-type CAM DNA. The remaining eleven recovered neither. Table III includes earlier control counts, and Figure 3 reports ordinal classes. The temperature-shift results differ with growth phase. |
| source-13 | source:pmc:PMC413612:cloud-listing:xml; https://pmc-oa-opendata.s3.amazonaws.com/ — Complete archive listing for PMC413612 | context_only | The listing returned zero keys for this prefix. The six-page publisher PDF provided direct access to the calmodulin study. |
| source-14 | source:uniprot:Paramecium-tetraurelia-calmodulin-query-json; https://rest.uniprot.org/uniprotkb/search — UniProt calmodulin search for taxon 5888 | context_only | The query returned 63 records. P07463 was the reviewed CAM entry selected for a direct identity comparison. |
| source-15 | source:uniprot:P07463-json; https://rest.uniprot.org/uniprotkb/P07463.json — UniProt P07463, entry version 167 and sequence version 3 | context_only | The reviewed sequence has 149 residues and a mature chain spanning positions 2–149. The CAM1 variant S102F corresponds to the mature-protein numbering Ser101Phe. The entry cites earlier sequence genetics. The functional comparison comes from the 1993 study. |
| source-16 | source:ena:taxonomy:5888:json; https://www.ebi.ac.uk/ena/taxonomy/rest/tax-id/5888 — ENA taxonomic name and identifier | context_only | Taxon 5888 identifies Paramecium tetraurelia at species level. This assignment does not authenticate individual experimental clones. |
| source-17 | source:uniprot:proteome:UP000000600:json; https://rest.uniprot.org/proteomes/UP000000600.json — Reference proteome UP000000600 | context_only | The d4-2 proteome links the species to assembly GCA_000165425.1. The phenotype study and the reference assembly play different roles in the example. |

## Limits And Additional Notes

- The 1993 paper reports genetic complementation of a conditional phenotype. Six of 17 surviving transformed cam1 clones recovered both discharge and behavior. The others recovered neither. This does not demonstrate sufficiency of purified calmodulin or identify the acute calcium sensor.
- Some wild-type controls came from earlier work. The 31 wild-type and 37 mutant sites in Table III are sampling units within the ultrastructural study. They do not count independent cultures. The time course used ordinal fixed-cell scoring and varied with growth phase.
- The reviewed P07463 reference includes the initiator methionine in precursor coordinates. The mature chain begins at residue 2. This explains Ser101Phe in the study and S102F in UniProt. The mapping leaves the sequences of individual clones unresolved.
- The 1990 study provides a laboratory example in d4-2. Its XML text was checked separately from the six original pages of the 1993 rescue study and the twelve original pages of the Klauke study. The P. caudatum fusion-only comparison cannot establish release.
- The Nd6 and Nd7 evidence has accession and assignment gaps. The Gogendeau text is a derived extraction with no original figure inspection. The Aquilini supplement provides context for identity. These comparisons do not exclude additional biological routes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T091644Z-trichocyst-calmodulin-release
kind: record
repository: culturebotai/TraitMech
title: Calmodulin and trichocyst discharge in Paramecium
started_at: '2026-12-15T20:29:51Z'
finished_at: '2026-12-16T09:16:44Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The cam1 comparison and recovery with wild-type CAM DNA link calmodulin to
  functional exocytotic sites and evoked discharge. The experiments leave open whether
  the assembly defect explains all of the change in secretion.
source:
  git_revision: aac90f6df216dca9e7563005d57a33e327f1af37
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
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
    sha256: cc0bd749e443fa52b2b45ea021d75d7ffb92c35f33e3276395c778bd372e1c36
    role: context
  - path: app/dashboard/priority.json
    sha256: 839c048dab29456a5cef3d381316c72aa8e1b616676157faebaf0e372d517990
    role: context
  - path: app/discussions/data.js
    sha256: 0d38bec41fa7737a311de9a9edc5c29f0da4b0c8f42f99714ec3ea21edf7f71e
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
    role: context
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 01fa93d47af8678cb058c0b4e4218978b7efc8c487bd2ce4c8ca29aa36038bd4
    role: context
  - path: data/traits/physiology/trichocyst_discharge.yaml
    sha256: 07e3269ebc5e33b0ad6fd4d459d0c6796d1f6ade3d6e6bc8b560cb50daffdb7b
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/mucocyst_discharge/2026-10-08T172018Z-codex-b36772.yaml
    sha256: f979e2ff457a3c413a619451c591eb2a84edfc7ccf84070981159ebf2b5fc434
    role: context
  - path: history/records/trichocyst_discharge/2026-12-16T075803Z-codex-dee983.yaml
    sha256: 9b5c14c87ab08d5fec0c8d04410616268f39aa331ae906f7d78edb9aa2c47ce9
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 46aa0bd0a65d0fc949b6f4923c3438f7ac72efc77654d0a82cd3c581497906f6
    role: context
  - path: pages/category/physiology.html
    sha256: c893774274b50e3edd1c712b8e1390c27b0dd79df0c0a1fe99c11129800ed9d0
    role: context
  - path: pages/data/traits.json
    sha256: 9d37d24db8c8768b53337dfe719f53a9e872ae20d6366a1faa3f0659988f2ad5
    role: context
  - path: pages/traits/physiology/trichocyst_discharge.html
    sha256: b18c0fcb553fd6f3302ecd92b80a8dbc7a87ac417b2b07ac428264277d54e86b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1de8f82c858b5407b54f0e717fac0843b5afc42687f092d651dd7224e3aac968
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 2ff03ad4ce5567b6eb11aaa645928113366d353a6f8762258c7f0fa5fb594bf5
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0728b2a905a4ad1fd5a2cd132ac075b59d96a3d81e23ae8796ddafcdf35071ae
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 6fde396c7e1ce32964ec305a548d10d8ee6d3053510b1cd12a0e40373291df4f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9846beb33468eeeb226e8db3630787191023385cb0f34740fccc8e983813996e
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 0101694bbae7b278fa53eaacf5b2ccfd4f3423ec40fb72c13da686980492eb13
    role: context
  - path: research/exocytosis-causal-sources-2026-12-15.json
    sha256: 0ce1f821c34c1fd88c652cfb528ef282e2afd06f70962263791e617d5161341e
    role: context
  - path: research/trichocyst_discharge-causal-research-2026-12-15.md
    sha256: bec363a3d24a12218a11215eab07f19f0211ca4cebb022df6e9cf1c3cc714487
    role: context
  - path: research/trichocyst_discharge-causal-sources-2026-12-15.json
    sha256: d6a56a1c3fe5aed3d8e1d49c7e0128063cbc21fb5756408d31ddb00c4176dbc6
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_mucocyst_discharge_trait.py
    sha256: ffb421f69590013c6626a04424c53f6c144c4236de91d93f111ce0c8513c0791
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
- kind: maintained
  path: data/traits/physiology/trichocyst_discharge.yaml
  target_id: traitmech:000683
  label: trichocyst discharge
  ownership_note: Authorized microbial graph curation. Preserve cargo release as the
    endpoint, distinguish docking and fusion-only responses, and verify protein identity
    and taxon-specific perturbations.
scope:
  description: Complete trait record, four nodes, four edges, organism example, protein
    reference, all eight excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000683
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The early discharge paper was checked in XML. The slow extrusion comparison
      used an abstract. The alternative Nd6 article was available as a text extraction.
      The complete six-page calmodulin paper and twelve-page Klauke paper were inspected
      visually.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000683
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000683
  command: uv run --offline python .temp/causal-20261210/inspect_paired_final_v1.py
    extrusomes v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Both rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000683
  command: uv run --offline python .temp/causal-20261210/verify_extrusomes_products_v1.py
    extrusomes v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 25 native files, one derived text extraction
    and 16 excerpt occurrences across the two records.
  target_ids:
  - traitmech:000683
  command: uv run --offline python .temp/causal-20261210/verify_extrusome_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000683
  command: uv run --offline python .temp/causal-20261210/check_paired_mechanisms_v1.py
    extrusomes check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P07463.
  target_ids:
  - traitmech:000683
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/tricho-canary --out .temp/causal-20261210/tricho-canary-uniprot.tsv
    --accession P07463
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: live-abstract-snippets
  status: failed
  required: false
  summary: Five excerpts matched abstracts and two came from full text. The service
    returned HTTP 503 for one reference. The original sources supplied all eight passages.
  target_ids:
  - traitmech:000683
  command: just verify-snippets --record .temp/causal-20261210/tricho-record-draft.yaml
    --out .temp/causal-20261210/tricho-live-snippets.tsv --delay 3
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/EC.4.12.2129-2139.2005
  locator: https://journals.asm.org/doi/full/10.1128/ec.4.12.2129-2139.2005 — Publisher
    text extraction on Nd6 complementation and silencing
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The experiments implicate Nd6 in discharge. They leave membrane localization
    and exchange-factor activity unresolved. The extracted text does not include a
    new inspection of the original figure images.
  snapshot_sha256: ddc527a7ea781b6516a77c4543b688aa11ac045be71542af22882d5b855342b9
- evidence_id: source-2
  kind: database
  reference: source:uniprot:paramecium-nd6-query:json
  locator: https://rest.uniprot.org/uniprotkb/search — UniProt organism and gene query
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The query returned an empty results array. A gene-name search alone cannot
    establish the absence of the protein.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-3
  kind: database
  reference: source:uniprot:Q7Z102-json
  locator: https://rest.uniprot.org/uniprotkb/Q7Z102.json — UniProt status of Q7Z102
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The inactive entry points to UniParc UPI00001A9930. It does not supply
    an active replacement accession for this graph.
  snapshot_sha256: 4f70459e93523c2a77fed4883a658ce7ca6f6d4b4b68c2f1a04873d81bcc5907
- evidence_id: source-4
  kind: database
  reference: source:uniprot:UPI00001A9930-uniparc-json
  locator: https://rest.uniprot.org/uniparc/UPI00001A9930.json — UniParc UPI00001A9930,
    sequence and three cross-references
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The 1,925-residue sequence has an active EMBL reference to CAD97691. The
    inspected cross-references do not include an active UniProt accession.
  snapshot_sha256: 6f4dfb2cd577dccfc0290efcbe336da7016ae0a3fd3b569a3ae06a32ea3d4e92
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P90641-json
  locator: https://rest.uniprot.org/uniprotkb/P90641.json — UniProt P90641, sequence,
    citations and reference links
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The unreviewed 506-residue sequence links to the original Nd7 paper. The
    entry lacks the reference proteome or experimental structure needed to qualify
    a protein example here.
  snapshot_sha256: e0b02283f32562a44e4c2a775e48b8436e2d18a06f0135aec88aa530a1fb5a55
- evidence_id: source-6
  kind: database
  reference: source:uniprot:UPI000007B4F2-uniparc-json
  locator: https://rest.uniprot.org/uniparc/UPI000007B4F2.json — UniParc sequence
    and four cross-references
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The 506-residue sequence matches P90641 exactly. This match confirms sequence
    continuity and leaves the reference context unresolved.
  snapshot_sha256: 1da57d4a1df820ef6b59741f03cac2e923cc7bb8c510562d105e9ef61ac408ba
- evidence_id: source-7
  kind: primary_source
  reference: source:unige:10.1038-s41564-020-00854-z-supplement-pdf
  locator: https://access.archive-ouverte.unige.ch/access/metadata/44ca1fc1-d3e5-43b5-a978-625d559a0c63/download
    — Aquilini supplementary PDF, rendered pages 4–7, selected text and Table 1
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The table identifies the historical Nd6 and Nd7 accessions Q7Z102 and P90641.
    The associated discussion supplies identity leads. It cannot establish a new rescue
    experiment in Paramecium.
  snapshot_sha256: 18e656734f294cdcb0689b24117c3f4f0748b8b921fed66c9063b5659234cada
- evidence_id: source-8
  kind: authority
  reference: source:pmc:PMC305714:cloud-listing:xml
  locator: https://pmc-oa-opendata.s3.amazonaws.com/ — Complete archive listing for
    PMC305714
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The queried bucket returned zero keys for this prefix. The listing says
    nothing about access through other archives.
  snapshot_sha256: 28752040d73487c0e0eabe88f9212abf3f6e25a8d1976b32ab50446ce065b6a7
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1083/jcb.111.6.2527
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2116420/fullTextXML
    — Abstract, full article text from OCR, five captions and Table I
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: supports
  summary: The study names the d4-2 derivative of stock 51 and reports induced discharge
    under defined laboratory conditions. Membrane integrity matters when interpreting
    release at low calcium. This reading did not include original figure images.
  snapshot_sha256: 65d639fe5d431ef8e6db5c1f558af34840b80247a13bd8073a85115d995d3ad1
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1016/s0143-4160(98)90030-6
  locator: https://kops.uni-konstanz.de/server/api/core/bitstreams/31462909-2a39-4575-a4a4-aab79a7149e8/content
    — Twelve original pages, including Figures 1–11 and their captions
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: supports
  summary: Local stimulation produced release from a subset of trichocysts in the
    wild type. The tnd1 comparison separates a calcium signal from successful expulsion.
    Neither the signal nor membrane fusion alone establishes discharge.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: source-11
  kind: primary_source
  reference: pmid:7684653
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — PubMed abstract,
    comparison of fusion and extrusion
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: supports
  summary: At low external calcium the authors observed slow extrusion after stimulation.
    The abstract distinguishes fusion, expulsion, resealing and later cell death.
    The full article falls outside this assessment.
  snapshot_sha256: 1773e536b9661f1b7df754e923d13ad57b9053d566547065eb4289a6e874cc42
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1002/j.1460-2075.1993.tb06012.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1002%2Fj.1460-2075.1993.tb06012.x
    — All six original pages, Figures 1–3 and Tables I–III
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: supports
  summary: At the restrictive temperature cam1 showed impaired assembly of functional
    sites and poor discharge. Six of the 17 surviving transformed clones recovered
    both behavior and release with wild-type CAM DNA. The remaining eleven recovered
    neither. Table III includes earlier control counts, and Figure 3 reports ordinal
    classes. The temperature-shift results differ with growth phase.
  snapshot_sha256: 7ca5c401b16e2347d783a1e33898a529e77ddc3f007a517a85a3375570506e8a
- evidence_id: source-13
  kind: authority
  reference: source:pmc:PMC413612:cloud-listing:xml
  locator: https://pmc-oa-opendata.s3.amazonaws.com/ — Complete archive listing for
    PMC413612
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The listing returned zero keys for this prefix. The six-page publisher
    PDF provided direct access to the calmodulin study.
  snapshot_sha256: 6e82391a02649ee443dc24d5cd8a7cde4c3ac2fb0864fa111805a74fc9bb2be2
- evidence_id: source-14
  kind: database
  reference: source:uniprot:Paramecium-tetraurelia-calmodulin-query-json
  locator: https://rest.uniprot.org/uniprotkb/search — UniProt calmodulin search for
    taxon 5888
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The query returned 63 records. P07463 was the reviewed CAM entry selected
    for a direct identity comparison.
  snapshot_sha256: 649e7d85bc7ead08c95f4c8546cf27c92880886606579772e5ea844cfda58af9
- evidence_id: source-15
  kind: database
  reference: source:uniprot:P07463-json
  locator: https://rest.uniprot.org/uniprotkb/P07463.json — UniProt P07463, entry
    version 167 and sequence version 3
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The reviewed sequence has 149 residues and a mature chain spanning positions
    2–149. The CAM1 variant S102F corresponds to the mature-protein numbering Ser101Phe.
    The entry cites earlier sequence genetics. The functional comparison comes from
    the 1993 study.
  snapshot_sha256: 31b14351b8c253f0c067d9daed661d0e995097548b568dc030772833ab0a37ae
- evidence_id: source-16
  kind: database
  reference: source:ena:taxonomy:5888:json
  locator: https://www.ebi.ac.uk/ena/taxonomy/rest/tax-id/5888 — ENA taxonomic name
    and identifier
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: Taxon 5888 identifies Paramecium tetraurelia at species level. This assignment
    does not authenticate individual experimental clones.
  snapshot_sha256: 32e2fd3cdbcb32e6fab085f51738111a1d695a8e8a1159e754fb8c601d413a3c
- evidence_id: source-17
  kind: database
  reference: source:uniprot:proteome:UP000000600:json
  locator: https://rest.uniprot.org/proteomes/UP000000600.json — Reference proteome
    UP000000600
  accessed_at: '2026-12-16T07:55:58.008905Z'
  support: context_only
  summary: The d4-2 proteome links the species to assembly GCA_000165425.1. The phenotype
    study and the reference assembly play different roles in the example.
  snapshot_sha256: 6af0e65744c2010377515cf85d5b39edd723efa9767328ebff66eac7d346bbca
assessments:
- assessment_id: endpoint
  area: identity
  topic: Evidence for external release
  outcome: supported
  summary: Induced discharge in d4-2 supports the laboratory example. The comparison
    in P. caudatum separates a calcium response from successful expulsion. Fusion,
    extrusion and resealing can be distinguished. Calcium fluorescence or fusion alone
    therefore cannot substitute for cargo release.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - source-9
  - source-10
  - source-11
- assessment_id: sites
  area: graph
  topic: Calmodulin and assembly of functional sites
  outcome: supported
  summary: The restrictive-temperature cam1 comparison shows fewer rosettes and deficient
    connecting material. Some control counts came from earlier work. Counts refer
    to membrane sites and cannot be interpreted as independent cultures. The phenotype
    varies with allele and temperature.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - source-12
- assessment_id: release
  area: graph
  topic: Contribution to evoked discharge
  outcome: supported
  summary: Table II reports recovery of both behavior and discharge in six surviving
    transformed clones. Eleven recovered neither. The rescue used wild-type CAM DNA.
    The experiment cannot identify a unique acute calcium sensor or demonstrate that
    purified calmodulin alone causes release.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - source-12
- assessment_id: order
  area: graph
  topic: Why the order of assembly and release is inferred
  outcome: supported
  summary: The temperature shifts, ultrastructure and genetic comparison together
    place functional site assembly upstream of external release. Figure 3 used ordinal
    fixed-cell scores, and growth phase influenced the time course. There was no independent
    manipulation of assembly that isolated its causal share. Successful extrusion
    supplies the phenotype.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - source-12
  - source-10
- assessment_id: reference
  area: grounding
  topic: Calmodulin sequence and the d4-2 example
  outcome: supported
  summary: The reviewed 149-residue CAM sequence P07463 belongs to taxon 5888 and
    UP000000600. The mature chain omits the first residue, reconciling the two positions
    reported for the cam1 substitution. The 1990 paper provides the example. The 1993
    study concerns stock 51 derivatives and cannot authenticate every clone by reference
    sequence.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - source-14
  - source-15
  - source-16
  - source-17
  - source-9
  - source-12
- assessment_id: alternative
  area: evidence
  topic: Limits of the Nd6 and Nd7 evidence
  outcome: supported
  summary: The Nd6 text extraction supports further review. Its cited UniProt accession
    is inactive. The 506-residue Nd7 entry lacks qualifying reference links. The supplementary
    comparison and archive inventories do not resolve these gaps. These findings do
    not exclude either protein biologically.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - source-1
  - source-7
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-8
  - source-13
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: The review checked eight excerpts against the original sources. The manifest
    covers 17 files, with 17 awaiting receipt verification. Both ciliate records have
    separate event histories and share a validated source revision. The author verified
    the generated pages and search entries against the written records.
  target_ids:
  - traitmech:000683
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
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
findings: []
actions: []
links:
- research/trichocyst_discharge-causal-sources-2026-12-15.json
- research/trichocyst_discharge-causal-research-2026-12-15.md
- history/records/trichocyst_discharge/2026-12-16T075803Z-codex-dee983.yaml
limitations:
- The 1993 paper reports genetic complementation of a conditional phenotype. Six of
  17 surviving transformed cam1 clones recovered both discharge and behavior. The
  others recovered neither. This does not demonstrate sufficiency of purified calmodulin
  or identify the acute calcium sensor.
- Some wild-type controls came from earlier work. The 31 wild-type and 37 mutant sites
  in Table III are sampling units within the ultrastructural study. They do not count
  independent cultures. The time course used ordinal fixed-cell scoring and varied
  with growth phase.
- The reviewed P07463 reference includes the initiator methionine in precursor coordinates.
  The mature chain begins at residue 2. This explains Ser101Phe in the study and S102F
  in UniProt. The mapping leaves the sequences of individual clones unresolved.
- The 1990 study provides a laboratory example in d4-2. Its XML text was checked separately
  from the six original pages of the 1993 rescue study and the twelve original pages
  of the Klauke study. The P. caudatum fusion-only comparison cannot establish release.
- The Nd6 and Nd7 evidence has accession and assignment gaps. The Gogendeau text is
  a derived extraction with no original figure inspection. The Aquilini supplement
  provides context for identity. These comparisons do not exclude additional biological
  routes.
tags:
- microbiology
- exocytosis
- paramecium
- primary-evidence
```
