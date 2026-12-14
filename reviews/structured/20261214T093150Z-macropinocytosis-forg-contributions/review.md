# Macropinocytosis: ForG actin-assembly and fluid-uptake contributions

- Review: 20261214T093150Z-macropinocytosis-forg-contributions
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T08:10:12Z
- Finished UTC: 2026-12-14T09:31:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess separate ForG biochemical and cellular contributions without assigning exclusive actin-mediated causality to fluid uptake.

## Scope And Provenance

Whole record and every four-node/three-edge graph element, one protein reference, two qualified canonical examples, five new and two retained excerpts, discussions, history and products assessed.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dcb9c12a0823adb6e1c479bc5ae6d47c41a3d2c4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000634 | data/traits/physiology/macropinocytosis.yaml | maintained | macropinocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000634 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000634 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000634 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000634 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000634 | Eleven native objects, actual publication receipts, five new and two retained excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000634 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000634 | One reviewed ForG reference with verified native proteome membership passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Bulk-fluid uptake distinct from neighboring capabilities

identity: supported. Targets: traitmech:000634.

The unchanged definition requires ruffle-associated bulk-fluid internalization without a fixed diameter cutoff, uptake rate, nutritional sufficiency or universal ForG dependency. GO:0044351 is a biological process used in the mechanism, not an exact ontology mapping of the broader phenotype record. The current Williams abstract and reused NF1 native text support context while preserving the older definition-source inspection scope.

### ForG contributes positively to actin polymerization; edge 0

graph: supported. Targets: traitmech:000634.

Native Figure 5 and embedded biochemical Methods support profilin-dependent filament elongation by purified C-terminal 3P/1P fragments, not purified full-length protein. Rabbit actin, Dictyostelium profilin, construct bounds, weak nucleation, negative/no-profilin behavior and unequal ForE comparator doses remain explicit. Technical filaments from three movies are not independent cultures, and apparent capping-competition affinity is not native affinity or force. Active GO:0030041 is a biological process rather than a molecular function.

### Whole ForG contributes positively to fluid uptake; edge 1

graph: supported. Targets: traitmech:000634.

AX2-214 versus forG-null JFL110 uptake measurements support a positive contribution with substantial residual uptake. Figure 3F reports four independent experiments; its internalized tracer accumulation is distinct from absolute volume, isolated exocytosis and the growth-rescue curves in Figure 3B. The graph keeps this edge separate from purified-fragment polymerization because catalytic mediation was not isolated. Localization, overexpression and growth rescue do not replace direct uptake evidence.

### Observed macropinocytosis realizes the phenotype; edge 2

graph: supported. Targets: traitmech:000634.

Native captions, uptake Methods, reporter imaging and WT/null dextran measurements jointly support ruffle-associated fluid internalization. Reporter localization alone does not show a dependency. The new AX2-214 laboratory example is condition-qualified; it remains distinct from the retained DdB parental example and AX4 genome reference. NF1 background and species taxonomy do not establish universal uptake or authenticate an exact stock.

### Particle-cup architecture and Ras regulation do not complete the fluid-uptake mechanism

completeness: supported. Targets: traitmech:000634.

Figure 7 measures yeast-particle phagocytic cups, with twenty-five technical cup contours per line and fixed-stage variation. These measurements are not transferred quantitatively to fluid cups. RasB loss has little fluid-uptake effect despite a particle phenotype. Slowly maturing BiFC and yeast two-hybrid differ from purified binding and release of autoinhibition, which were not obtained. Arp2/3 cooperation and lipid targeting remain qualified models.

### Whole-protein identity, active processes and a separate genome reference

grounding: supported. Targets: traitmech:000634.

Reviewed Q1ZXK2 is the 1074-residue forG/DDB_G0277175 reference, entry 102/sequence 1, with native UP000002195 chromosome-2 membership and a passing live protein check. Exact equality with AX2-214/JFL110 stocks or deposited LN901451 remains unverified after ENA timeout. Checked fold/domain families are not an accepted exact whole-ForG identity, so the node remains reviewed label-only. Registry Rho/development text and GO annotations do not provide independent replication.

### Native evidence preserves preparation, sampling and access limits

evidence: supported. Targets: traitmech:000634.

Complete ForG scientific text, embedded SI Methods, fifteen captions and two tables were read, plus original Figures 3, 5 and 7. Other pixels, movies and raw data remain uninspected. Construct-boundary, labeling, dye, inhibitor and cross-reference discrepancies are retained. Quantitative uptake and microscopy use different protocols; growth rescue, fragment activity, localization, fluid uptake and particle cups are distinct. Failed PDF/challenge responses are not evidence. The 2018 abstract and both retained excerpts verify; historical full-text, authority and genealogy checks are not relabelled as current.

### Original objects, actual receipts and reproducible checks

provenance: supported. Targets: traitmech:000634.

Eleven native objects represent three primary studies and four registry responses; four objects were reused with exact verification. Five new and two retained excerpts verify literally. Actual publication counts are {'pending': 11}; pending is not shared. Guarded writing, both histories, maintained regeneration, target-scoped products and exact-source full QC pass. The final original-image recheck corrected uptake n=3 to n=4; both curation/history events and the superseded first-pass findings are retained. This is author self-review and PROPOSED status remains.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1242/jcs.213736; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=29440238&amp;retmode=xml | supports | Current native PubMed identifiers, title and complete scientific abstract read; retained definition-source quote verified literally. Native full XML, publisher HTML and published PDF requests failed, and the current PMC cloud prefix had zero listed objects. Partial primary web text and supplementary text were exposed separately, without current original figure-pixel review. Historical record inspection notes retain their original scope and date. |
| source-2 | doi:10.1073/pnas.1611024113; https://pmc.ncbi.nlm.nih.gov/articles/PMC5127317/ | supports | Native scientific Significance, Abstract, Introduction, all Results, Discussion, all SI Methods, seven main and eight supplementary captions, and Tables S1–S2 read. HTML figure pixels, original PDF, ten movies and raw experimental files have not yet been reviewed. Flattened formula typography is not a verified equation. |
| source-3 | source:pmc:PMC5127317-fig03-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/3c01c56567ef/pnas.1611024113fig03.jpg | supports | Original native JPEG visually inspected in full alongside its native caption and uptake Methods. |
| source-4 | source:pmc:PMC5127317-fig05-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/c8cdf69e2c55/pnas.1611024113fig05.jpg | supports | Original native JPEG visually inspected in full alongside its native caption and uptake Methods. |
| source-5 | source:pmc:PMC5127317-fig07-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/6d0a3fcb7ccc/pnas.1611024113fig07.jpg | supports | Original native JPEG visually inspected in full alongside its native caption and phagocytic cup Methods. |
| source-6 | source:uniprot:Q1ZXK2-json; https://rest.uniprot.org/uniprotkb/Q1ZXK2.json | context_only | Native accession, reviewed status, nomenclature, taxon, proteome, versions, sequence metadata, annotations, domains and relevant cross-references read. No experiment is independently replicated by a registry annotation; paper-deposited LN901451 sequence comparison remains pending. |
| source-7 | source:ols:GO0030041-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0030041 | context_only | Native identifier, exact label, biological-process namespace, definition and active status read and compared with the pinned GO snapshot. |
| source-8 | doi:10.7554/elife.04940; https://pmc-oa-opendata.s3.amazonaws.com/PMC4374526.1/PMC4374526.1.xml?md5=4976e7c9eed80c7a9f51928074421e07 | supports | Complete scientific Abstract, Introduction, seven Results sections, Discussion, thirteen Methods subsections, all eight main/eighteen supplemental figure captions, two complete tables and back-matter source descriptions read from original JATS. The eLife digest is not scientific evidence. Original PDF pixels, separate supplement images, code/data files, genomic reads, exact sequences and peer-review subarticles are not assessed in this text canary. |
| source-9 | doi:10.7554/elife.04940; https://pmc-oa-opendata.s3.amazonaws.com/PMC4374526.1/PMC4374526.1.pdf?md5=0b4a6fbe9039161b52ecc0cd085ead79 | supports | Original 25-page PDF acquired and extracted; sixteen pages 1, 3–14, 16, 18–19 visually inspected, covering all eight main figures, both full tables and selected assay/construct Methods. Complete scientific main text and all supplemental captions were read separately in native JATS. Other PDF pages, separate supplemental image pixels, source-code/spreadsheet files, genomic reads, exact stock sequences and peer-review subarticles are not visually assessed here. |
| source-10 | source:ols:GO0044351-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0044351 | context_only | Native OLS active identity, definition, namespace, synonyms and alternate IDs read and compared with pinned GO. Linked endpoints and cited literature not separately acquired. |
| source-11 | source:uniprot-taxonomy:44689-json; https://rest.uniprot.org/taxonomy/44689.json | context_only | Native UniProt taxonomy active identity, rank, parent, names and strain list read. This is not a fresh NCBI EFetch authority check or a stock authentication. |

## Limits And Additional Notes

- The representative four-node/three-edge graph has separate ForG-to-actin-polymerization and ForG-to-macropinocytosis contributions. It does not assert a polymerization-to-uptake edge isolating catalytic mediation, universal ForG dependence, direct release of full-length autoinhibition or a complete mechanism of ruffle closure. The broader phenotype remains distinct from generic pinocytosis, particle engulfment and nutritional assimilation. Identity, definition, definition source, hierarchy, PROPOSED status and earlier history are preserved.
- The 2016 ForG paper was read as native PMC HTML: complete main scientific text, embedded SI Methods, fifteen main/supplement captions and Tables S1-S2. Original main Figures 3, 5 and 7 were also visually inspected. Other figure pixels, ten movies and raw data were not inspected. Native HTML is accepted independently of the advertised PDF URL, which returned 1816 bytes of HTML rather than a PDF. A failed XML request and empty cloud listing do not establish source absence. Free access is not a new reuse license.
- Cellular experiments use AX2-214 at 21 C in glucose-containing HL5-C; forG-null clone 10/JFL110 is the selected stock after initial multiple-clone screening. Loss of ForG reduces but does not abolish fluid uptake. Figure 3F uses four independent experiments and quantitates protein-normalized TRITC-dextran accumulation, not absolute fluid volume or an isolated exocytosis rate. Quantitative uptake and confocal imaging use different tracer concentrations, cell densities and incubation procedures. Full-length and delta-DAD growth rescue in Figure 3B is not direct fluid-uptake rescue in Figure 3F. Extrachromosomal full-length rescue grows faster than WT and is not endogenous-dose restoration.
- Biochemical work uses bacterially expressed, tag-cleaved C-terminal ForG-3P (562-1074) and ForG-1P (599-1074), rabbit actin and Dictyostelium profilin I. These are not purified full-length ForG. Profilin-dependent filament elongation is promoted; without profilin, ForG-3P slightly slows elongation. Weak nucleation is not zero nucleation. At least twenty filaments from three movies are technical filament samples rather than independent cultures. ForE was compared at different concentrations. Capping-protein competition and a one-site apparent affinity model are not native affinity or force measurements, and the assays do not support bundling or lateral filament binding. Figure 5 was inspected with its complete biochemical Methods; the original canary phrase naming uptake Methods alone is clarified in the source findings.
- Localization constructs include truncated ForG-N (1-423), and strong full-length expression changes localization. Yeast two-hybrid and slowly maturing Venus BiFC support selected Ras associations, with false positives and different GTPase contexts retained; no purified ForG N-terminal binding preparation or direct biochemical release of autoinhibition was obtained. Deleting the N-terminal binding region also affects recruitment and may affect folding. BiFC accumulation does not resolve an individual cup cycle. RasB loss affects particle uptake much more than fluid uptake, so its particle phenotype is not transferred to macropinocytosis.
- Figure 7 measures actin distribution in yeast-particle phagocytic cups, not fluid-filled macropinocytic cups. Twenty-five normalized cup contours per line are technical cup samples with fixed-stage variation. The ForG/RasB/SCAR differences constrain interpretation without proving an identical quantitative architecture in fluid cups. ForG-Arp2/3 synergy remains a model without a combined reconstitution. Inhibitor-sensitive localization is not direct lipid binding. Native cross-reference, construct-boundary, pyrene-label fraction, phalloidin dye and inhibitor-name discrepancies remain recorded rather than silently reconciled.
- Reviewed UniProt Q1ZXK2 is a 1074-residue ForG reference, entry 102/sequence 1, locus DDB_G0277175, taxon 44689 and native proteome UP000002195 chromosome 2. The deposited paper cDNA LN901451 could not be retrieved in the selected ENA attempt, so exact sequence equality with assay stocks is unverified. Broad fold/domain entries and similarity-based Rho/development annotations do not provide an exact taxon-agnostic whole-ForG family identity or independent functional replication. The whole protein remains reviewed label-only. GO:0030041 is an active biological process, not a molecular function; GO:0044351 identifies the represented uptake process.
- The 2018 definition-source abstract was reacquired and its retained excerpt verified. Current publisher/full-text routes failed or returned a browser challenge; historical Figure 2, full-text and authority-check notes retain their original scope and date. The 2015 NF1 originals and species registry were reused with exact object, record and receipt verification from the pinocytosis inspection. Their main-text/Methods and original PDF page limits remain explicit. The original DdB canonical example and 2008 stock-genealogy note are preserved; the 2008 source was not newly reacquired. A qualified AX2-214 WT laboratory example is added, not a natural-isolate claim or exact genome authentication.
- Eleven native objects represent three primary studies and four registry responses: the ForG HTML and three images are one study, and the NF1 XML/PDF are duplicate representations. Four source objects were reused without a redundant import. Five new excerpts total ten words from the ForG paper; both retained excerpts verify literally. Actual publication counts derive from receipt files, and pending publication is not shared. Failed catalog get does not establish remote absence. Native source bytes and hashes are preserved; derived HTML text is a private parsing aid, not another original source.
- Bounded web discovery and retained CBORG Tavily, Valency and Context7 budget failures do not establish exhaustive literature or notice clearance. No paid research, author contact, independent scientific sign-off, PR or merge is claimed. Raw data, other native figure pixels, movies, exact stock sequences and unresolved catalytic mediation remain excluded.
- A final original-image recheck corrected the initial n=3 assessment: Figure 3F and 3G each report n=4 independent experiments. The earlier private canary and first curation pass are preserved as superseded history. Original source bytes and registered inspection-scope metadata were unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T093150Z-macropinocytosis-forg-contributions
kind: record
repository: culturebotai/TraitMech
title: 'Macropinocytosis: ForG actin-assembly and fluid-uptake contributions'
started_at: '2026-12-14T08:10:12Z'
finished_at: '2026-12-14T09:31:50Z'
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
summary: Assess separate ForG biochemical and cellular contributions without assigning
  exclusive actin-mediated causality to fluid uptake.
source:
  git_revision: dcb9c12a0823adb6e1c479bc5ae6d47c41a3d2c4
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
    sha256: a42bac8435f117b5a95b53e6abc6fdf9431f7fef55810fd34171b85bd564e836
    role: context
  - path: app/dashboard/priority.json
    sha256: 6dc1f44e92cb9dd24846f56d3f8a052a1a51f202793dd29b2ae41809faee890e
    role: context
  - path: app/discussions/data.js
    sha256: 15b225d12e62a39b86ae7ead1db71998c53619a25cbeded58abc696b728b237b
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/macropinocytosis.yaml
    sha256: 1d69eb8ba6c7bf500a42e5a98b13dab31d5cc88800d8faae038621ded884d633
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
  - path: history/records/macropinocytosis/2026-12-14T090109Z-codex-04ff84.yaml
    sha256: 87bf314d6a182524b812ba307848d7d697f6b1a9a25791ad40dfb1c1c90fab19
    role: context
  - path: history/records/macropinocytosis/2026-12-14T091114Z-codex-7bea6f.yaml
    sha256: 41f2990f5f468e4dbd9317cd6c40c383d09eacff3809ffedc5c7bee9fa567e31
    role: context
  - path: pages/browse.html
    sha256: d5a663846973ba1e287c40faa9719dea6e920e620278b55147eb971eb7d512af
    role: context
  - path: pages/category/physiology.html
    sha256: b777644a17fab06a72aa99377aafe7c164904413772d86aba603fe024d059c35
    role: context
  - path: pages/data/traits.json
    sha256: 6e95ed28a8cbc8e38866b452e3e8ceb3478bf6c09b7f1051abacd323def226a4
    role: context
  - path: pages/traits/physiology/macropinocytosis.html
    sha256: 54355ee257a5ad4901757698118bc0ff803f5e60ef6480088bcd6552c4855d8c
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f4b1e731d61a3bb78ccb18319b2f17b9d687e4c23165f57a5ca1e7425bdcc3bb
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 65a663f0a801f49ca1b99b5ca1a4405016ac21e5acfe505b5b6c586420c1217f
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0b82232dd6fa04daf74d851b45c95eeaa511bd4cbc8005bf2e595d186b357345
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: f2fc44444b7afa9d2ef4d504f013ae4aeec4ef6787520ff8ed4bd4a700757b05
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 2f440c03a46787cbd7b238448a68ccea87ecad2f114ccd95ed84e33f72c1784d
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 1d8a8ff718f63518a371f99d6c566b1220368c74e4d668c3b841f27ccdd39052
    role: context
  - path: research/macropinocytosis-causal-research-2026-12-14.md
    sha256: d9d29513a40b41b162c78d317a7ca3d7dca3e8cc81f04acc978f954c5d2012a9
    role: context
  - path: research/macropinocytosis-causal-sources-2026-12-14.json
    sha256: 2373f4518ae9392876e1ff2eb8dd186283de2c6471176871cd1b9aaf2cacce64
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
- target_id: traitmech:000634
  path: data/traits/physiology/macropinocytosis.yaml
  label: macropinocytosis
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record and every four-node/three-edge graph element, one protein
    reference, two qualified canonical examples, five new and two retained excerpts,
    discussions, history and products assessed.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000634
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Historical source checks
    reason: The 2018 definition-source abstract is freshly verified; its old full-text/figure
      notes and the 2008 DdB stock genealogy retain their original scope. The 2008
      source was not newly reacquired.
  - target: Uninspected source material
    reason: Original ForG Figures 3, 5 and 7 were visually read; other figure pixels,
      ten movies, raw data and exact assay-stock/cDNA sequences were not. Reused NF1
      source visual limits remain explicit.
  - target: Other mechanisms
    reason: Exclusive actin-mediated uptake, direct full-length autoinhibition release,
      a universal machinery pathway and natural prevalence remain outside this representative
      branch.
  - target: Comprehensive surveillance
    reason: Bounded web discovery and retained CBORG budget failures do not establish
      exhaustive literature or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000634
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000634
  command: uv run --offline python .temp/causal-20261210/inspect_mpino_final_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000634
  command: uv run --offline python .temp/causal-20261210/verify_mpino_products_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eleven native objects, actual publication receipts, five new and two retained
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000634
  command: uv run --offline python .temp/causal-20261210/verify_mpino_sources.py verify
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
  - traitmech:000634
  command: uv run --offline python .temp/causal-20261210/check_mpino_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed ForG reference with verified native proteome membership passed
    the live audit with explicit historical construct limits.
  target_ids:
  - traitmech:000634
  command: uv run --offline python .temp/causal-20261210/run_mpino_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1242/jcs.213736
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29440238&retmode=xml
  accessed_at: '2026-12-14T08:55:05.314181Z'
  support: supports
  summary: Current native PubMed identifiers, title and complete scientific abstract
    read; retained definition-source quote verified literally. Native full XML, publisher
    HTML and published PDF requests failed, and the current PMC cloud prefix had zero
    listed objects. Partial primary web text and supplementary text were exposed separately,
    without current original figure-pixel review. Historical record inspection notes
    retain their original scope and date.
  snapshot_sha256: e96deccf749705938b62a89c7684fb44e83119f143a5399fe56cba81e7a39b9f
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1073/pnas.1611024113
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5127317/
  accessed_at: '2026-12-14T08:55:05.317080Z'
  support: supports
  summary: Native scientific Significance, Abstract, Introduction, all Results, Discussion,
    all SI Methods, seven main and eight supplementary captions, and Tables S1–S2
    read. HTML figure pixels, original PDF, ten movies and raw experimental files
    have not yet been reviewed. Flattened formula typography is not a verified equation.
  snapshot_sha256: 19e84337dcc9dc9815b085067111f6842159d381b8902651b54d5fe9f9bb11b8
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:PMC5127317-fig03-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/3c01c56567ef/pnas.1611024113fig03.jpg
  accessed_at: '2026-12-14T08:55:05.318479Z'
  support: supports
  summary: Original native JPEG visually inspected in full alongside its native caption
    and uptake Methods.
  snapshot_sha256: 9ef7489b4f7c806cfb16ad28e38e89c498c2729bd3d12b617f7459b04c01dfff
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:PMC5127317-fig05-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/c8cdf69e2c55/pnas.1611024113fig05.jpg
  accessed_at: '2026-12-14T08:55:05.320030Z'
  support: supports
  summary: Original native JPEG visually inspected in full alongside its native caption
    and uptake Methods.
  snapshot_sha256: 7407a89e467190ccfbc508d115b2eabe7953012049b2f40dad699d9e0bfa2d4b
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:PMC5127317-fig07-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/117c/5127317/6d0a3fcb7ccc/pnas.1611024113fig07.jpg
  accessed_at: '2026-12-14T08:55:05.321322Z'
  support: supports
  summary: Original native JPEG visually inspected in full alongside its native caption
    and phagocytic cup Methods.
  snapshot_sha256: 0d3011f759cb0c0d58d04325746524c05d7999365f1324bad0cc27619d784bbc
- evidence_id: source-6
  kind: database
  reference: source:uniprot:Q1ZXK2-json
  locator: https://rest.uniprot.org/uniprotkb/Q1ZXK2.json
  accessed_at: '2026-12-14T08:55:05.322567Z'
  support: context_only
  summary: Native accession, reviewed status, nomenclature, taxon, proteome, versions,
    sequence metadata, annotations, domains and relevant cross-references read. No
    experiment is independently replicated by a registry annotation; paper-deposited
    LN901451 sequence comparison remains pending.
  snapshot_sha256: 672d7c5f9965f45180d66af64d869b8b789ea72f24d5a687c51ebe8f7d20cf99
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0030041-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0030041
  accessed_at: '2026-12-14T08:55:05.323841Z'
  support: context_only
  summary: Native identifier, exact label, biological-process namespace, definition
    and active status read and compared with the pinned GO snapshot.
  snapshot_sha256: 77ead0c2cb7b235b307593d077bd9d21a30a6add08026808acf2082d59522844
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.7554/elife.04940
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4374526.1/PMC4374526.1.xml?md5=4976e7c9eed80c7a9f51928074421e07
  accessed_at: '2026-12-14T08:55:05.326577Z'
  support: supports
  summary: Complete scientific Abstract, Introduction, seven Results sections, Discussion,
    thirteen Methods subsections, all eight main/eighteen supplemental figure captions,
    two complete tables and back-matter source descriptions read from original JATS.
    The eLife digest is not scientific evidence. Original PDF pixels, separate supplement
    images, code/data files, genomic reads, exact sequences and peer-review subarticles
    are not assessed in this text canary.
  snapshot_sha256: 1ebe81dcc6cf61cf1020e779e8193f5fb9fc08d638026fac6506627c2068041c
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.7554/elife.04940
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4374526.1/PMC4374526.1.pdf?md5=0b4a6fbe9039161b52ecc0cd085ead79
  accessed_at: '2026-12-14T08:55:05.351894Z'
  support: supports
  summary: Original 25-page PDF acquired and extracted; sixteen pages 1, 3–14, 16,
    18–19 visually inspected, covering all eight main figures, both full tables and
    selected assay/construct Methods. Complete scientific main text and all supplemental
    captions were read separately in native JATS. Other PDF pages, separate supplemental
    image pixels, source-code/spreadsheet files, genomic reads, exact stock sequences
    and peer-review subarticles are not visually assessed here.
  snapshot_sha256: 4fced558c20f5484f92d430c0fb8f70e34ab09dfee3bf6b80e36b584038b2436
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0044351-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0044351
  accessed_at: '2026-12-14T08:55:05.353006Z'
  support: context_only
  summary: Native OLS active identity, definition, namespace, synonyms and alternate
    IDs read and compared with pinned GO. Linked endpoints and cited literature not
    separately acquired.
  snapshot_sha256: ed919c422884fd349ea680beb1fd0523614e985a17f45e6e1f1da0cb2056d536
- evidence_id: source-11
  kind: database
  reference: source:uniprot-taxonomy:44689-json
  locator: https://rest.uniprot.org/taxonomy/44689.json
  accessed_at: '2026-12-14T08:55:05.353957Z'
  support: context_only
  summary: Native UniProt taxonomy active identity, rank, parent, names and strain
    list read. This is not a fresh NCBI EFetch authority check or a stock authentication.
  snapshot_sha256: 56a9b648c9dc96841cf803e274d65992920ae5e2c9102d6452aea475dd716fa3
assessments:
- assessment_id: identity
  area: identity
  topic: Bulk-fluid uptake distinct from neighboring capabilities
  outcome: supported
  summary: The unchanged definition requires ruffle-associated bulk-fluid internalization
    without a fixed diameter cutoff, uptake rate, nutritional sufficiency or universal
    ForG dependency. GO:0044351 is a biological process used in the mechanism, not
    an exact ontology mapping of the broader phenotype record. The current Williams
    abstract and reused NF1 native text support context while preserving the older
    definition-source inspection scope.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - source-1
  - source-8
  - source-10
- assessment_id: actin-assembly
  area: graph
  topic: ForG contributes positively to actin polymerization; edge 0
  outcome: supported
  summary: Native Figure 5 and embedded biochemical Methods support profilin-dependent
    filament elongation by purified C-terminal 3P/1P fragments, not purified full-length
    protein. Rabbit actin, Dictyostelium profilin, construct bounds, weak nucleation,
    negative/no-profilin behavior and unequal ForE comparator doses remain explicit.
    Technical filaments from three movies are not independent cultures, and apparent
    capping-competition affinity is not native affinity or force. Active GO:0030041
    is a biological process rather than a molecular function.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - source-2
  - source-4
  - source-7
- assessment_id: cellular-uptake
  area: graph
  topic: Whole ForG contributes positively to fluid uptake; edge 1
  outcome: supported
  summary: AX2-214 versus forG-null JFL110 uptake measurements support a positive
    contribution with substantial residual uptake. Figure 3F reports four independent
    experiments; its internalized tracer accumulation is distinct from absolute volume,
    isolated exocytosis and the growth-rescue curves in Figure 3B. The graph keeps
    this edge separate from purified-fragment polymerization because catalytic mediation
    was not isolated. Localization, overexpression and growth rescue do not replace
    direct uptake evidence.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - source-2
  - source-3
- assessment_id: phenotype
  area: graph
  topic: Observed macropinocytosis realizes the phenotype; edge 2
  outcome: supported
  summary: Native captions, uptake Methods, reporter imaging and WT/null dextran measurements
    jointly support ruffle-associated fluid internalization. Reporter localization
    alone does not show a dependency. The new AX2-214 laboratory example is condition-qualified;
    it remains distinct from the retained DdB parental example and AX4 genome reference.
    NF1 background and species taxonomy do not establish universal uptake or authenticate
    an exact stock.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - source-2
  - source-3
  - source-8
  - source-9
  - source-11
- assessment_id: particle-boundary
  area: completeness
  topic: Particle-cup architecture and Ras regulation do not complete the fluid-uptake
    mechanism
  outcome: supported
  summary: Figure 7 measures yeast-particle phagocytic cups, with twenty-five technical
    cup contours per line and fixed-stage variation. These measurements are not transferred
    quantitatively to fluid cups. RasB loss has little fluid-uptake effect despite
    a particle phenotype. Slowly maturing BiFC and yeast two-hybrid differ from purified
    binding and release of autoinhibition, which were not obtained. Arp2/3 cooperation
    and lipid targeting remain qualified models.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - source-2
  - source-5
- assessment_id: grounding
  area: grounding
  topic: Whole-protein identity, active processes and a separate genome reference
  outcome: supported
  summary: Reviewed Q1ZXK2 is the 1074-residue forG/DDB_G0277175 reference, entry
    102/sequence 1, with native UP000002195 chromosome-2 membership and a passing
    live protein check. Exact equality with AX2-214/JFL110 stocks or deposited LN901451
    remains unverified after ENA timeout. Checked fold/domain families are not an
    accepted exact whole-ForG identity, so the node remains reviewed label-only. Registry
    Rho/development text and GO annotations do not provide independent replication.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - source-6
  - source-7
  - source-10
  - source-11
- assessment_id: sources-and-sampling
  area: evidence
  topic: Native evidence preserves preparation, sampling and access limits
  outcome: supported
  summary: Complete ForG scientific text, embedded SI Methods, fifteen captions and
    two tables were read, plus original Figures 3, 5 and 7. Other pixels, movies and
    raw data remain uninspected. Construct-boundary, labeling, dye, inhibitor and
    cross-reference discrepancies are retained. Quantitative uptake and microscopy
    use different protocols; growth rescue, fragment activity, localization, fluid
    uptake and particle cups are distinct. Failed PDF/challenge responses are not
    evidence. The 2018 abstract and both retained excerpts verify; historical full-text,
    authority and genealogy checks are not relabelled as current.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-5
  - source-1
  - source-8
  - source-9
- assessment_id: provenance
  area: provenance
  topic: Original objects, actual receipts and reproducible checks
  outcome: supported
  summary: 'Eleven native objects represent three primary studies and four registry
    responses; four objects were reused with exact verification. Five new and two
    retained excerpts verify literally. Actual publication counts are {''pending'':
    11}; pending is not shared. Guarded writing, both histories, maintained regeneration,
    target-scoped products and exact-source full QC pass. The final original-image
    recheck corrected uptake n=3 to n=4; both curation/history events and the superseded
    first-pass findings are retained. This is author self-review and PROPOSED status
    remains.'
  target_ids:
  - traitmech:000634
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
findings: []
actions: []
links:
- research/macropinocytosis-causal-sources-2026-12-14.json
- research/macropinocytosis-causal-research-2026-12-14.md
- history/records/macropinocytosis/2026-12-14T090109Z-codex-04ff84.yaml
- history/records/macropinocytosis/2026-12-14T091114Z-codex-7bea6f.yaml
limitations:
- The representative four-node/three-edge graph has separate ForG-to-actin-polymerization
  and ForG-to-macropinocytosis contributions. It does not assert a polymerization-to-uptake
  edge isolating catalytic mediation, universal ForG dependence, direct release of
  full-length autoinhibition or a complete mechanism of ruffle closure. The broader
  phenotype remains distinct from generic pinocytosis, particle engulfment and nutritional
  assimilation. Identity, definition, definition source, hierarchy, PROPOSED status
  and earlier history are preserved.
- 'The 2016 ForG paper was read as native PMC HTML: complete main scientific text,
  embedded SI Methods, fifteen main/supplement captions and Tables S1-S2. Original
  main Figures 3, 5 and 7 were also visually inspected. Other figure pixels, ten movies
  and raw data were not inspected. Native HTML is accepted independently of the advertised
  PDF URL, which returned 1816 bytes of HTML rather than a PDF. A failed XML request
  and empty cloud listing do not establish source absence. Free access is not a new
  reuse license.'
- Cellular experiments use AX2-214 at 21 C in glucose-containing HL5-C; forG-null
  clone 10/JFL110 is the selected stock after initial multiple-clone screening. Loss
  of ForG reduces but does not abolish fluid uptake. Figure 3F uses four independent
  experiments and quantitates protein-normalized TRITC-dextran accumulation, not absolute
  fluid volume or an isolated exocytosis rate. Quantitative uptake and confocal imaging
  use different tracer concentrations, cell densities and incubation procedures. Full-length
  and delta-DAD growth rescue in Figure 3B is not direct fluid-uptake rescue in Figure
  3F. Extrachromosomal full-length rescue grows faster than WT and is not endogenous-dose
  restoration.
- Biochemical work uses bacterially expressed, tag-cleaved C-terminal ForG-3P (562-1074)
  and ForG-1P (599-1074), rabbit actin and Dictyostelium profilin I. These are not
  purified full-length ForG. Profilin-dependent filament elongation is promoted; without
  profilin, ForG-3P slightly slows elongation. Weak nucleation is not zero nucleation.
  At least twenty filaments from three movies are technical filament samples rather
  than independent cultures. ForE was compared at different concentrations. Capping-protein
  competition and a one-site apparent affinity model are not native affinity or force
  measurements, and the assays do not support bundling or lateral filament binding.
  Figure 5 was inspected with its complete biochemical Methods; the original canary
  phrase naming uptake Methods alone is clarified in the source findings.
- Localization constructs include truncated ForG-N (1-423), and strong full-length
  expression changes localization. Yeast two-hybrid and slowly maturing Venus BiFC
  support selected Ras associations, with false positives and different GTPase contexts
  retained; no purified ForG N-terminal binding preparation or direct biochemical
  release of autoinhibition was obtained. Deleting the N-terminal binding region also
  affects recruitment and may affect folding. BiFC accumulation does not resolve an
  individual cup cycle. RasB loss affects particle uptake much more than fluid uptake,
  so its particle phenotype is not transferred to macropinocytosis.
- Figure 7 measures actin distribution in yeast-particle phagocytic cups, not fluid-filled
  macropinocytic cups. Twenty-five normalized cup contours per line are technical
  cup samples with fixed-stage variation. The ForG/RasB/SCAR differences constrain
  interpretation without proving an identical quantitative architecture in fluid cups.
  ForG-Arp2/3 synergy remains a model without a combined reconstitution. Inhibitor-sensitive
  localization is not direct lipid binding. Native cross-reference, construct-boundary,
  pyrene-label fraction, phalloidin dye and inhibitor-name discrepancies remain recorded
  rather than silently reconciled.
- Reviewed UniProt Q1ZXK2 is a 1074-residue ForG reference, entry 102/sequence 1,
  locus DDB_G0277175, taxon 44689 and native proteome UP000002195 chromosome 2. The
  deposited paper cDNA LN901451 could not be retrieved in the selected ENA attempt,
  so exact sequence equality with assay stocks is unverified. Broad fold/domain entries
  and similarity-based Rho/development annotations do not provide an exact taxon-agnostic
  whole-ForG family identity or independent functional replication. The whole protein
  remains reviewed label-only. GO:0030041 is an active biological process, not a molecular
  function; GO:0044351 identifies the represented uptake process.
- The 2018 definition-source abstract was reacquired and its retained excerpt verified.
  Current publisher/full-text routes failed or returned a browser challenge; historical
  Figure 2, full-text and authority-check notes retain their original scope and date.
  The 2015 NF1 originals and species registry were reused with exact object, record
  and receipt verification from the pinocytosis inspection. Their main-text/Methods
  and original PDF page limits remain explicit. The original DdB canonical example
  and 2008 stock-genealogy note are preserved; the 2008 source was not newly reacquired.
  A qualified AX2-214 WT laboratory example is added, not a natural-isolate claim
  or exact genome authentication.
- 'Eleven native objects represent three primary studies and four registry responses:
  the ForG HTML and three images are one study, and the NF1 XML/PDF are duplicate
  representations. Four source objects were reused without a redundant import. Five
  new excerpts total ten words from the ForG paper; both retained excerpts verify
  literally. Actual publication counts derive from receipt files, and pending publication
  is not shared. Failed catalog get does not establish remote absence. Native source
  bytes and hashes are preserved; derived HTML text is a private parsing aid, not
  another original source.'
- Bounded web discovery and retained CBORG Tavily, Valency and Context7 budget failures
  do not establish exhaustive literature or notice clearance. No paid research, author
  contact, independent scientific sign-off, PR or merge is claimed. Raw data, other
  native figure pixels, movies, exact stock sequences and unresolved catalytic mediation
  remain excluded.
- 'A final original-image recheck corrected the initial n=3 assessment: Figure 3F
  and 3G each report n=4 independent experiments. The earlier private canary and first
  curation pass are preserved as superseded history. Original source bytes and registered
  inspection-scope metadata were unchanged.'
tags:
- microbiology
- amoebae
- macropinocytosis
- ForG
- primary-evidence
```
