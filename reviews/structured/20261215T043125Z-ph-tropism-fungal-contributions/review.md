# pH tropism: separate fungal genetic contributions

- Review: 20261215T043125Z-ph-tropism-fungal-contributions
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-15T03:10:46Z
- Finished UTC: 2026-12-15T04:31:25Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess separate Mpk1 and PmaA contributions to fungal acidward growth, retaining genetic, growth-confound, reference-identity and phenotype-realization boundaries.

## Scope And Provenance

Whole record, five nodes and four edges, one qualified protein reference, two organism examples, both root excerpts, discussions, histories and affected products.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 82e03532fc9e2904ec19be11b1669d60f011dc54.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000602 | data/traits/physiology/ph_tropism.yaml | maintained | pH tropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000602 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000602 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000602 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000602 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000602 | Twelve native source objects, actual library receipts and seven literal excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000602 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000602 | One qualified unreviewed PmaA reference passed the live audit with explicit historical construct limits. |
| Bounded live abstract comparison after transient failure | passed | True | traitmech:000602 | The initial two-reference lookup returned HTTP503 and was retained. One delayed retry checked seven occurrences: one abstract match and six inconclusive full-text excerpts. Independent native-source checks verify all seven. |

## Scientific And Domain Assessments

### Directional polarized growth preserves phenotype boundaries

identity: supported. Targets: traitmech:000602.

The unchanged definition and chemotropism parent distinguish pH-directed polarized growth from locomotion, acid tolerance, biomass, intracellular homeostasis and a uniform-pH growth optimum. The neutral definition permits either growth direction; the representative acidward branches do not impose one direction on all organisms or establish a natural alkali-seeking strain from a deletion mutant.

### Mpk1 deletion and complementation support edge 0

graph: supported. Targets: traitmech:000602.

Native Results, original Figure1B and TableS1 show direction reversal after Mpk1 deletion and restoration of acidward growth after complementation, without necessarily restoring wild-type magnitude. The locus perturbation supports the scoped protein contribution but does not resolve an assayed isoform, receptor, kinase target or spatial signaling order. Figure1A invasion and uniform-pH phosphorylation/pHc assays are separate.

### PmaA expression supports a qualified growth-preference contribution; edge 2

graph: supported. Targets: traitmech:000602.

Original Figure4A-C and Supplementary FigureS4A show loss of preference with glucose repression and restoration with glycerol derepression. Severe growth and acid-intolerance defects remain an explicit confound in the primary text and curated edge. This does not isolate a selective pH-sensing requirement. TableS1 distinguishes SNT128 alcAp-pmaA-mEosFP from the separate RH6 GFP reporter; carbon-dependent restoration is not described as an exact stock-sequence comparison.

### Separate assay outcomes realize the trait; edges 1 and 3

graph: supported. Targets: traitmech:000602.

The Fusarium opposing-well assay scores germ-tube direction at eight hours, with at least three independent experiments and 500 germ tubes each. The Aspergillus device measures growth preference and interface reorientation in adjacent pH layers. Figure3D has one experiment with 40-50 hyphae; Figure4A separately has three independent experiments. Counts and ROIs are not biological replicate counts. Growth inhibition at pH3 and unresolved local gradient/ionic conditions limit extrapolation. The realization edges do not add molecular experiments or a universal pH4 setpoint.

### PmaA is qualified; the Mpk1 accession and isoform gap remains explicit

grounding: supported. Targets: traitmech:000602.

Native G5EB90 is an unreviewed 990-residue FGSC A4 reference with matching GeneID2872657, ANIA_04859 and XP_662463.1 links; its full peptide equals the native RefSeq translation. C8V9W1 is secondary. Current metadata and the focused live audit support the declared version and proteome, not exact SNT128/RH6 sequence identity. The candidate Fol4287 418-residue translation equals X0BN28, whose native taxon is raphani54005; a distinct 312-residue product is also annotated. No Mpk1 protein example or assayed isoform is assigned. Empty queries and automatic query suggestions are not evidence of biological absence.

### Family grounding and organism examples retain independent scopes

grounding: supported. Targets: traitmech:000602.

IPR006534 is the typeIIIA P-type ATPase family and is explicitly annotated on G5EB90. Broad ATPase domains, a conserved phosphorylation site and generic transport activity do not replace that family identity. Mpk1 retains a reviewed whole-protein label without an exhaustive ontology-absence claim. Native taxonomy confirms Fol4287 strain426428 and Aspergillus species162425. The two phenotype examples retain laboratory and source-label qualifications; the current FGSC A4 protein reference is not silently assigned to every engineered comparator.

### Original discrepancies and proposed mechanisms remain visible

evidence: supported. Targets: traitmech:000602.

Both main articles and original figures/supplementary tables were inspected at the recorded scope. Fernandes Methods FGSC9935 versus TableS1 FGSC4287 and the Yamamoto summary-abstract acidic-avoidance conflict remain unresolved. Uniform-pH/lipid changes and unsuccessful Fusarium Ypk1 functional tests do not establish the spatial response chain. PmaA localization and microtubule/polarity correlations do not prove the proposed causal link. Movies, the numeric workbook and raw statistics were not reanalyzed.

### Guarded curation, native proof and truthful publication states

provenance: supported. Targets: traitmech:000602.

Twelve native objects represent two primary publications and registry/discovery evidence. Seven literal excerpts, original hashes and selected library receipts were verified; receipt states are {'pending': 11, 'shared': 1}. The first live abstract check failed with HTTP503 for both references; one delayed retry passed. Pending imports are not shared, and failed gets are not remote-absence evidence. Guarded mutation, append-only histories, maintained regeneration, live protein validation and full QC at the exact source commit passed. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/mbio.00285-23; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10128062/fullTextXML | supports | Read native identity, abstract and license; all six Results subsections, complete Discussion and seven Methods subsections; all eight main figure captions and eight supplemental captions. No original image pixels or supplement PDF pages inspected yet. |
| source-2 | source:pmc:PMC10128062:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10128062/supplementaryFiles | supports | Visually inspected all eight original main-figure JPEGs and all eight supplemental PDF pages (Figures S1-S6 and Tables S1-S2). Complete article text and figure/supplement captions were read in native JATS. Supplement PDF text was checked against rendered original pixels; no raw-data reanalysis or independent blot quantification. |
| source-3 | doi:10.1371/journal.pbio.3002726; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11288418/fullTextXML | supports | Read native identity, license and both abstracts, complete Results/Discussion/Methods and all four main-figure captions. Read selected supplemental captions, including S3/S4 and strain-table inventory. No fresh original figure pixels, supplemental tables, movies or numeric workbook inspected yet. |
| source-4 | source:pmc:PMC11288418:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11288418/supplementaryFiles | supports | Visually inspected all four original main-figure JPEGs, all four supplemental TIFF figures and all three original supplemental table PDF pages. Native main captions and selected supplemental captions were read; PDF strain/primer text checked against pixels. Original archive retains six movies and an XLSX data workbook, which were not extracted, watched or reanalyzed. |
| source-5 | source:uniprot:ph-tropism-mpk1-pmaa:taxonomy-search-20261215; https://rest.uniprot.org/uniprotkb/search | context_only | Read complete native JSON: zero result entries and five automatic spelling/query suggestions. Suggestions were not accepted as protein records or scientific evidence. Exact-accession follow-up is separate. Native request page size was 25; size is retained here because the public provenance parameter allowlist excludes that name. |
| source-6 | source:uniprot:X0BN28:json; https://rest.uniprot.org/uniprotkb/X0BN28.json | context_only | Read native identity, taxon, names, entry/sequence versions, sequence metadata, annotation evidence, references and selected database cross-references. Complete native sequence retained but not aligned to the experimental gene. No raw sequence equality or functional orthology claim. |
| source-7 | source:ncbi:gene:28947093-2872657:xml-20261215; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Read native gene identifiers, organism/taxon and locus fields, protein descriptions, RefSeq product hierarchy, related accessions and selected UniProt/domain cross-references for both records. EUtils request used db=gene and retmode=xml. No RefSeq sequence retrieved or aligned at this stage; predicted annotations are not experimental pH evidence. |
| source-8 | source:uniprot:G5EB90:json; https://rest.uniprot.org/uniprotkb/G5EB90.json | context_only | Read primary/secondary accessions, organism, names, entry and sequence versions, complete comments, annotation evidence, references and relevant RefSeq/GeneID/proteome/GO/InterPro cross-references. Native sequence retained but not yet compared to RefSeq or experimental primers; no exact experimental-stock sequence claim. |
| source-9 | source:ncbi:nuccore:XM_018383200.1-XM_018383201.1-XM_657371.2:gbxml-20261215; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Read all three accession versions, definitions, organisms, provenance comments and source/CDS qualifiers. Compared complete annotated protein translation strings against native UniProt originals. Request used db=nuccore, rettype=gb, retmode=xml. No independent nucleotide translation, biological replication or experimental-stock sequencing. |
| source-10 | source:uniprot:ph-tropism-fol4287:mapk-query-20261215; https://rest.uniprot.org/uniprotkb/search | context_only | Read complete native JSON: zero result entries and five automatic spelling/query suggestions. Suggestions were not accepted as protein records or scientific evidence. Request page size was 100. Native JSON is retained in full. Exact-accession and RefSeq follow-up is separate; no strain or isoform equivalence is inferred. |
| source-11 | source:interpro:IPR006534-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006534/ | context_only | Read the complete native entry metadata, formal family type, name, hierarchy, member signatures, description, GO links where supplied and literature metadata. Check the matching family annotation in the selected native G5EB90 reference. The generic opening description ranges across ATPase types; ATP synthesis/reversal and other cation specificity are not assigned to PmaA from it. The cited papers and other family-member sequences were not independently inspected here. |
| source-12 | source:ncbi:taxonomy:426428-227321-xml-20261215; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Read both requested TaxId identities, names, ranks, parents, available synonym, complete lineage nodes and create/update metadata. Request used db=taxonomy and retmode=xml. The first record has no OtherNames element; this is not an exhaustive synonym or culture-collection search. No phenotype is inferred from taxonomy. |

## Limits And Additional Notes

- The graph represents two separate fungal contributions, not a universal microbial pH sensor or an ordered pathway shared across the two organisms.
- Mpk1 deletion reverses the Fusarium direction preference and complementation restores acidward growth without necessarily restoring wild-type magnitude. Invasion, uniform pH shifts, cytosolic pH changes, lipid measurements and proposed Pkh/Ypk signaling are separate experiments; they do not directly establish the spatial tip mechanism.
- The PmaA intervention causes severe growth and acid-intolerance defects. Repression in glucose and derepression in glycerol support a qualified growth-preference contribution but do not isolate a selective defect in pH sensing. PmaA localization, microtubule signals and polarity-marker correlations do not establish the proposed transporter-to-tip causal order.
- Fusarium germ-tube counts are nested within at least three independent experiments. Aspergillus Figure3D has one experiment, Figure4A separately has three, and region-of-interest counts are not independent biological replicates. Numeric source workbooks and movies were not analyzed.
- The microfluidic assay uses adjacent pH layers with a steep interface. Growth inhibition at pH3 confounds the pH3/4 comparison; the observations do not establish a universal pH4 setpoint. Co-varying ions and local gradient shape are not completely resolved by the opposing-well assay.
- Fernandes Methods identify Fol4287 as FGSC9935 while original TableS1 says FGSC4287. Taxonomy confirms the named Fol4287 reference, not every experimental stock or this collection-label discrepancy. The original Yamamoto summary abstract describes acidic-pH avoidance in conflict with the main abstract and Results.
- PmaA reference G5EB90 has reciprocal Gene/RefSeq links and a complete 990-residue sequence match. Secondary accession C8V9W1 is not a second example. SNT128 alcAp-pmaA-mEosFP and RH6 pmaA-GFP are distinct constructs; their exact sequences are not assigned from the current FGSC A4 reference.
- X0BN28 belongs natively to Fusarium raphani54005 despite complete sequence equality to a 418-residue Fol4287 RefSeq product. The same candidate locus has a distinct 312-residue product. No Mpk1 UniProt example, assayed isoform or phenotype in the other strain is assigned. Two empty native queries are bounded discovery results, not proof of gene or accession absence.
- The typeIIIA family annotation supports identity, not an independent pH experiment. Generic ATPase descriptions, phosphorylation-site domains and automatically inferred reaction annotations do not establish a specific proton stoichiometry or local flux in this phenotype.
- The first live abstract check failed with HTTP503 for both references. One delayed retry using ten seconds between requests completed successfully. Every literal excerpt was separately matched against retained native full text; absence from an abstract remains inconclusive.
- The bounded notice search is not exhaustive correction/retraction clearance. Previously recorded CBORG budget failures are retained without claiming new successful calls. No paid provider, independent agent review, human sign-off or raw-data statistical reanalysis was performed.
- Library statuses are the selected local publication-attempt receipts. Pending imports are durable but not reported as shared. Generic get failures are not evidence of remote source absence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T043125Z-ph-tropism-fungal-contributions
kind: record
repository: culturebotai/TraitMech
title: 'pH tropism: separate fungal genetic contributions'
started_at: '2026-12-15T03:10:46Z'
finished_at: '2026-12-15T04:31:25Z'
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
summary: Assess separate Mpk1 and PmaA contributions to fungal acidward growth, retaining
  genetic, growth-confound, reference-identity and phenotype-realization boundaries.
source:
  git_revision: 82e03532fc9e2904ec19be11b1669d60f011dc54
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
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: ef50934a9ec23d0b031b6a9aaebc228b32b4b6b05633936beb3e6a279bf4419e
    role: context
  - path: app/dashboard/priority.json
    sha256: 86f73c5d88d3b59bab9cd3d8de03fa502561037180070be3f0597c6b0cfb6793
    role: context
  - path: app/discussions/data.js
    sha256: 5e27d2761b2119c404e589fdb589669661f7a6712a5a49fd371bf403b576dc71
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/chemotropism.yaml
    sha256: d46e47b9ddf101e0270fc5d1262641bb22eec5c89b204a231c5d34740fb7db8a
    role: context
  - path: data/traits/physiology/ph_tropism.yaml
    sha256: 5a8ea4f89406ee3878c2f9429617ffe55cc4623d3f6fe027d6a86a31318450b3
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
  - path: history/records/ph_tropism/2026-12-15T041303Z-codex-e7dbf4.yaml
    sha256: bc13c38f004a65f26dcd87cb6ea947e65d302edd6e9ba9ccc082a21fccaa33f5
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 722301a8620cfef7bce5e73df814f101721d1017e3aaeb3874827ac1f1b8525b
    role: context
  - path: pages/category/physiology.html
    sha256: 91ad0b58e52e757d7ec8f83abfa268b66b7785300f150a4e4722f392e32a37ad
    role: context
  - path: pages/data/traits.json
    sha256: c0c98e8f87b9f1f1e8dec7261945e0a8aa3cc6cfdf585b22a135290bd123b128
    role: context
  - path: pages/traits/physiology/ph_tropism.html
    sha256: 73e9bfddff7b332cadc0b9bebb2c961ffadc6cc59590c95f2b50b5830811c381
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f605f52c83fc0b46627940c21cfa8b69a616037de0447dfca91e8bf927af42e1
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: b253f3c76374e8997465366c7acbb56617d418aca44a8a1c473f498ec0173e1c
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 46931013a0c5e992f0e2402ce27de44af9b4a5546f2b17ca2a4743ca840c993f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3a665e3e8dd1d940403e7be158cbe4893a4f63059c3684758894e9b36f63e297
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 69f79e67c8cf2aa6091519b630416734f942264b6147599d9619469698fbd672
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: b1a794fb84e59527cbb29dd497fc7ba6b882101133946d50505fcb226d283b75
    role: context
  - path: research/ph_tropism-causal-research-2026-12-15.md
    sha256: 033f4538aec2bdb60e5d0aca796421ae96e0874ea1aec46d4cc7e392558ff800
    role: context
  - path: research/ph_tropism-causal-sources-2026-12-15.json
    sha256: 4af9655c7f4794c2ec528d1c7dbb8fb8fcd4de75512a54b316c69c3d8509a1bc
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
- target_id: traitmech:000602
  path: data/traits/physiology/ph_tropism.yaml
  label: pH tropism
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, five nodes and four edges, one qualified protein reference,
    two organism examples, both root excerpts, discussions, histories and affected
    products.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000602
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Movies, numeric source workbook and raw-data reanalysis; exact experimental-stock
      sequencing, assayed Mpk1 isoform expression and exhaustive external literature
      coverage.
  - target: Mechanistic extrapolation
    reason: No universal pH receptor, local proton or cytosolic-pH gradient, kinase
      target, ordered interspecies pathway, growth-independent PmaA sensing requirement
      or experimentally established transporter-to-tip causal chain.
  - target: Comprehensive surveillance
    reason: Bounded notice searches and previously retained CBORG failures are not
      exhaustive literature or correction/retraction clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000602
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000602
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000602
  command: uv run --offline python .temp/causal-20261210/inspect_phtrop_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000602
  command: uv run --offline python .temp/causal-20261210/verify_phtrop_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twelve native source objects, actual library receipts and seven literal
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000602
  command: uv run --offline python .temp/causal-20261210/verify_phtrop_sources.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000602
  command: uv run --offline python .temp/causal-20261210/check_phtrop_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One qualified unreviewed PmaA reference passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000602
  command: uv run --offline python .temp/causal-20261210/run_phtrop_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: Bounded live abstract comparison after transient failure
  status: passed
  required: true
  summary: 'The initial two-reference lookup returned HTTP503 and was retained. One
    delayed retry checked seven occurrences: one abstract match and six inconclusive
    full-text excerpts. Independent native-source checks verify all seven.'
  target_ids:
  - traitmech:000602
  command: just verify-snippets --record .temp/causal-20261210/phtrop-record-draft.yaml
    --out .temp/causal-20261210/phtrop-live-snippets-retry1.tsv --delay 10
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/mbio.00285-23
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10128062/fullTextXML
  accessed_at: '2026-12-15T04:11:39.362669Z'
  support: supports
  summary: Read native identity, abstract and license; all six Results subsections,
    complete Discussion and seven Methods subsections; all eight main figure captions
    and eight supplemental captions. No original image pixels or supplement PDF pages
    inspected yet.
  snapshot_sha256: ffbb6c8fef7715d5a1d0b512de485b12b26ac2e8d625ff0cfca3f524ff76c8a4
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:PMC10128062:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10128062/supplementaryFiles
  accessed_at: '2026-12-15T04:11:39.376024Z'
  support: supports
  summary: Visually inspected all eight original main-figure JPEGs and all eight supplemental
    PDF pages (Figures S1-S6 and Tables S1-S2). Complete article text and figure/supplement
    captions were read in native JATS. Supplement PDF text was checked against rendered
    original pixels; no raw-data reanalysis or independent blot quantification.
  snapshot_sha256: 981db6604fe2b3ed3e4f712470f15b1f975d4d18a4268032f5217fdfedb87ba0
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3002726
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11288418/fullTextXML
  accessed_at: '2026-12-15T04:11:39.377635Z'
  support: supports
  summary: Read native identity, license and both abstracts, complete Results/Discussion/Methods
    and all four main-figure captions. Read selected supplemental captions, including
    S3/S4 and strain-table inventory. No fresh original figure pixels, supplemental
    tables, movies or numeric workbook inspected yet.
  snapshot_sha256: 552b7cd14690253f6bf722a56104e460f036ba3c5015a91ab4cf4671d77191b7
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:PMC11288418:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11288418/supplementaryFiles
  accessed_at: '2026-12-15T04:11:39.480389Z'
  support: supports
  summary: Visually inspected all four original main-figure JPEGs, all four supplemental
    TIFF figures and all three original supplemental table PDF pages. Native main
    captions and selected supplemental captions were read; PDF strain/primer text
    checked against pixels. Original archive retains six movies and an XLSX data workbook,
    which were not extracted, watched or reanalyzed.
  snapshot_sha256: e53aa204d5ea372e0cb3fee588e861252be694e9a5b1df9ec9726345c8d3761d
- evidence_id: source-5
  kind: database
  reference: source:uniprot:ph-tropism-mpk1-pmaa:taxonomy-search-20261215
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-15T04:11:39.481326Z'
  support: context_only
  summary: 'Read complete native JSON: zero result entries and five automatic spelling/query
    suggestions. Suggestions were not accepted as protein records or scientific evidence.
    Exact-accession follow-up is separate. Native request page size was 25; size is
    retained here because the public provenance parameter allowlist excludes that
    name.'
  snapshot_sha256: 49d84f328124da10c0c4c9a0d1436cea90cdf0497f28dace6c4ed771817eb850
- evidence_id: source-6
  kind: database
  reference: source:uniprot:X0BN28:json
  locator: https://rest.uniprot.org/uniprotkb/X0BN28.json
  accessed_at: '2026-12-15T04:11:39.482342Z'
  support: context_only
  summary: Read native identity, taxon, names, entry/sequence versions, sequence metadata,
    annotation evidence, references and selected database cross-references. Complete
    native sequence retained but not aligned to the experimental gene. No raw sequence
    equality or functional orthology claim.
  snapshot_sha256: 34bc2d762dcbcbce79cf5c2ac36cfd79b9c62b7825e8a040ad49aa6a749fa825
- evidence_id: source-7
  kind: database
  reference: source:ncbi:gene:28947093-2872657:xml-20261215
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T04:11:39.483988Z'
  support: context_only
  summary: Read native gene identifiers, organism/taxon and locus fields, protein
    descriptions, RefSeq product hierarchy, related accessions and selected UniProt/domain
    cross-references for both records. EUtils request used db=gene and retmode=xml.
    No RefSeq sequence retrieved or aligned at this stage; predicted annotations are
    not experimental pH evidence.
  snapshot_sha256: 3d887ffc15a69f2cbb02bcb3b2558291a16e40d67deab220560fcd9299d5d700
- evidence_id: source-8
  kind: database
  reference: source:uniprot:G5EB90:json
  locator: https://rest.uniprot.org/uniprotkb/G5EB90.json
  accessed_at: '2026-12-15T04:11:39.484985Z'
  support: context_only
  summary: Read primary/secondary accessions, organism, names, entry and sequence
    versions, complete comments, annotation evidence, references and relevant RefSeq/GeneID/proteome/GO/InterPro
    cross-references. Native sequence retained but not yet compared to RefSeq or experimental
    primers; no exact experimental-stock sequence claim.
  snapshot_sha256: d66bee12ffa057cec766a8c3696d60c1a786b684f68ab3772b9902fb956df074
- evidence_id: source-9
  kind: database
  reference: source:ncbi:nuccore:XM_018383200.1-XM_018383201.1-XM_657371.2:gbxml-20261215
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T04:11:39.485967Z'
  support: context_only
  summary: Read all three accession versions, definitions, organisms, provenance comments
    and source/CDS qualifiers. Compared complete annotated protein translation strings
    against native UniProt originals. Request used db=nuccore, rettype=gb, retmode=xml.
    No independent nucleotide translation, biological replication or experimental-stock
    sequencing.
  snapshot_sha256: 9f01fe2d7790b08d8d2e05daef69b1655e33d8f8eb37813d0e7b016a745364f6
- evidence_id: source-10
  kind: database
  reference: source:uniprot:ph-tropism-fol4287:mapk-query-20261215
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-15T04:11:39.486716Z'
  support: context_only
  summary: 'Read complete native JSON: zero result entries and five automatic spelling/query
    suggestions. Suggestions were not accepted as protein records or scientific evidence.
    Request page size was 100. Native JSON is retained in full. Exact-accession and
    RefSeq follow-up is separate; no strain or isoform equivalence is inferred.'
  snapshot_sha256: 88b77a416eda765aae8947d3c55c97bb0fb622f5d6b2fde90e25d8ba0f6bd0ee
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR006534-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006534/
  accessed_at: '2026-12-15T04:11:39.487720Z'
  support: context_only
  summary: Read the complete native entry metadata, formal family type, name, hierarchy,
    member signatures, description, GO links where supplied and literature metadata.
    Check the matching family annotation in the selected native G5EB90 reference.
    The generic opening description ranges across ATPase types; ATP synthesis/reversal
    and other cation specificity are not assigned to PmaA from it. The cited papers
    and other family-member sequences were not independently inspected here.
  snapshot_sha256: c31550951924c834b8066db8421d946d85e19addb1c07d47763bef5bbb0fba65
- evidence_id: source-12
  kind: database
  reference: source:ncbi:taxonomy:426428-227321-xml-20261215
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T04:11:39.488549Z'
  support: context_only
  summary: Read both requested TaxId identities, names, ranks, parents, available
    synonym, complete lineage nodes and create/update metadata. Request used db=taxonomy
    and retmode=xml. The first record has no OtherNames element; this is not an exhaustive
    synonym or culture-collection search. No phenotype is inferred from taxonomy.
  snapshot_sha256: d1ebbc688dcc29d9f4e9bcc298d0ecb4603a62d80d5007ec1ee8775756d8af1c
assessments:
- assessment_id: identity
  area: identity
  topic: Directional polarized growth preserves phenotype boundaries
  outcome: supported
  summary: The unchanged definition and chemotropism parent distinguish pH-directed
    polarized growth from locomotion, acid tolerance, biomass, intracellular homeostasis
    and a uniform-pH growth optimum. The neutral definition permits either growth
    direction; the representative acidward branches do not impose one direction on
    all organisms or establish a natural alkali-seeking strain from a deletion mutant.
  target_ids:
  - traitmech:000602
  evidence_ids:
  - source-1
  - source-3
- assessment_id: mpk1-contribution
  area: graph
  topic: Mpk1 deletion and complementation support edge 0
  outcome: supported
  summary: Native Results, original Figure1B and TableS1 show direction reversal after
    Mpk1 deletion and restoration of acidward growth after complementation, without
    necessarily restoring wild-type magnitude. The locus perturbation supports the
    scoped protein contribution but does not resolve an assayed isoform, receptor,
    kinase target or spatial signaling order. Figure1A invasion and uniform-pH phosphorylation/pHc
    assays are separate.
  target_ids:
  - traitmech:000602
  evidence_ids:
  - source-1
  - source-2
- assessment_id: pmaa-contribution
  area: graph
  topic: PmaA expression supports a qualified growth-preference contribution; edge
    2
  outcome: supported
  summary: Original Figure4A-C and Supplementary FigureS4A show loss of preference
    with glucose repression and restoration with glycerol derepression. Severe growth
    and acid-intolerance defects remain an explicit confound in the primary text and
    curated edge. This does not isolate a selective pH-sensing requirement. TableS1
    distinguishes SNT128 alcAp-pmaA-mEosFP from the separate RH6 GFP reporter; carbon-dependent
    restoration is not described as an exact stock-sequence comparison.
  target_ids:
  - traitmech:000602
  evidence_ids:
  - source-3
  - source-4
- assessment_id: phenotype-realization
  area: graph
  topic: Separate assay outcomes realize the trait; edges 1 and 3
  outcome: supported
  summary: The Fusarium opposing-well assay scores germ-tube direction at eight hours,
    with at least three independent experiments and 500 germ tubes each. The Aspergillus
    device measures growth preference and interface reorientation in adjacent pH layers.
    Figure3D has one experiment with 40-50 hyphae; Figure4A separately has three independent
    experiments. Counts and ROIs are not biological replicate counts. Growth inhibition
    at pH3 and unresolved local gradient/ionic conditions limit extrapolation. The
    realization edges do not add molecular experiments or a universal pH4 setpoint.
  target_ids:
  - traitmech:000602
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
- assessment_id: reference-identity
  area: grounding
  topic: PmaA is qualified; the Mpk1 accession and isoform gap remains explicit
  outcome: supported
  summary: Native G5EB90 is an unreviewed 990-residue FGSC A4 reference with matching
    GeneID2872657, ANIA_04859 and XP_662463.1 links; its full peptide equals the native
    RefSeq translation. C8V9W1 is secondary. Current metadata and the focused live
    audit support the declared version and proteome, not exact SNT128/RH6 sequence
    identity. The candidate Fol4287 418-residue translation equals X0BN28, whose native
    taxon is raphani54005; a distinct 312-residue product is also annotated. No Mpk1
    protein example or assayed isoform is assigned. Empty queries and automatic query
    suggestions are not evidence of biological absence.
  target_ids:
  - traitmech:000602
  evidence_ids:
  - source-8
  - source-7
  - source-9
  - source-6
  - source-5
  - source-10
  - source-4
- assessment_id: family-taxa
  area: grounding
  topic: Family grounding and organism examples retain independent scopes
  outcome: supported
  summary: IPR006534 is the typeIIIA P-type ATPase family and is explicitly annotated
    on G5EB90. Broad ATPase domains, a conserved phosphorylation site and generic
    transport activity do not replace that family identity. Mpk1 retains a reviewed
    whole-protein label without an exhaustive ontology-absence claim. Native taxonomy
    confirms Fol4287 strain426428 and Aspergillus species162425. The two phenotype
    examples retain laboratory and source-label qualifications; the current FGSC A4
    protein reference is not silently assigned to every engineered comparator.
  target_ids:
  - traitmech:000602
  evidence_ids:
  - source-11
  - source-8
  - source-12
  - source-1
  - source-2
  - source-4
- assessment_id: source-boundaries
  area: evidence
  topic: Original discrepancies and proposed mechanisms remain visible
  outcome: supported
  summary: Both main articles and original figures/supplementary tables were inspected
    at the recorded scope. Fernandes Methods FGSC9935 versus TableS1 FGSC4287 and
    the Yamamoto summary-abstract acidic-avoidance conflict remain unresolved. Uniform-pH/lipid
    changes and unsuccessful Fusarium Ypk1 functional tests do not establish the spatial
    response chain. PmaA localization and microtubule/polarity correlations do not
    prove the proposed causal link. Movies, the numeric workbook and raw statistics
    were not reanalyzed.
  target_ids:
  - traitmech:000602
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
- assessment_id: provenance
  area: provenance
  topic: Guarded curation, native proof and truthful publication states
  outcome: supported
  summary: 'Twelve native objects represent two primary publications and registry/discovery
    evidence. Seven literal excerpts, original hashes and selected library receipts
    were verified; receipt states are {''pending'': 11, ''shared'': 1}. The first
    live abstract check failed with HTTP503 for both references; one delayed retry
    passed. Pending imports are not shared, and failed gets are not remote-absence
    evidence. Guarded mutation, append-only histories, maintained regeneration, live
    protein validation and full QC at the exact source commit passed. This is author
    self-review.'
  target_ids:
  - traitmech:000602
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
findings: []
actions: []
links:
- research/ph_tropism-causal-sources-2026-12-15.json
- research/ph_tropism-causal-research-2026-12-15.md
- history/records/ph_tropism/2026-12-15T041303Z-codex-e7dbf4.yaml
limitations:
- The graph represents two separate fungal contributions, not a universal microbial
  pH sensor or an ordered pathway shared across the two organisms.
- Mpk1 deletion reverses the Fusarium direction preference and complementation restores
  acidward growth without necessarily restoring wild-type magnitude. Invasion, uniform
  pH shifts, cytosolic pH changes, lipid measurements and proposed Pkh/Ypk signaling
  are separate experiments; they do not directly establish the spatial tip mechanism.
- The PmaA intervention causes severe growth and acid-intolerance defects. Repression
  in glucose and derepression in glycerol support a qualified growth-preference contribution
  but do not isolate a selective defect in pH sensing. PmaA localization, microtubule
  signals and polarity-marker correlations do not establish the proposed transporter-to-tip
  causal order.
- Fusarium germ-tube counts are nested within at least three independent experiments.
  Aspergillus Figure3D has one experiment, Figure4A separately has three, and region-of-interest
  counts are not independent biological replicates. Numeric source workbooks and movies
  were not analyzed.
- The microfluidic assay uses adjacent pH layers with a steep interface. Growth inhibition
  at pH3 confounds the pH3/4 comparison; the observations do not establish a universal
  pH4 setpoint. Co-varying ions and local gradient shape are not completely resolved
  by the opposing-well assay.
- Fernandes Methods identify Fol4287 as FGSC9935 while original TableS1 says FGSC4287.
  Taxonomy confirms the named Fol4287 reference, not every experimental stock or this
  collection-label discrepancy. The original Yamamoto summary abstract describes acidic-pH
  avoidance in conflict with the main abstract and Results.
- PmaA reference G5EB90 has reciprocal Gene/RefSeq links and a complete 990-residue
  sequence match. Secondary accession C8V9W1 is not a second example. SNT128 alcAp-pmaA-mEosFP
  and RH6 pmaA-GFP are distinct constructs; their exact sequences are not assigned
  from the current FGSC A4 reference.
- X0BN28 belongs natively to Fusarium raphani54005 despite complete sequence equality
  to a 418-residue Fol4287 RefSeq product. The same candidate locus has a distinct
  312-residue product. No Mpk1 UniProt example, assayed isoform or phenotype in the
  other strain is assigned. Two empty native queries are bounded discovery results,
  not proof of gene or accession absence.
- The typeIIIA family annotation supports identity, not an independent pH experiment.
  Generic ATPase descriptions, phosphorylation-site domains and automatically inferred
  reaction annotations do not establish a specific proton stoichiometry or local flux
  in this phenotype.
- The first live abstract check failed with HTTP503 for both references. One delayed
  retry using ten seconds between requests completed successfully. Every literal excerpt
  was separately matched against retained native full text; absence from an abstract
  remains inconclusive.
- The bounded notice search is not exhaustive correction/retraction clearance. Previously
  recorded CBORG budget failures are retained without claiming new successful calls.
  No paid provider, independent agent review, human sign-off or raw-data statistical
  reanalysis was performed.
- Library statuses are the selected local publication-attempt receipts. Pending imports
  are durable but not reported as shared. Generic get failures are not evidence of
  remote source absence.
tags:
- microbiology
- ph-tropism
- fungal-growth
- primary-evidence
```
