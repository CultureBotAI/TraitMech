# Organohalide respiration: growth and terminal enzyme chemistry

- Review: 20261211T163737Z-organohalide-growth-terminal-enzyme-chemistry
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T15:47:19Z
- Finished UTC: 2026-12-11T16:37:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Direct strain195 H2/TCE growth and separately assayed terminal chemistry support a representative organohalide graph. Exact chemical identities distinguish alternative DCE pathways and slow VC reduction. Peptide/CDS checks support a bounded TceA reference while retaining its original/reference difference; domain-as-protein and indirect PceA overclaims were removed. Complete native electron delivery and energetic coupling remain unresolved.

## Scope And Provenance

One graph with fifteen nodes, twenty edges and one reviewed protein example; corrected genome/enzyme evidence, refreshed canonical growth citation, historical clarification, an OPEN gap, history and affected generated products.

Selection: One existing microbiology respiration sketch selected after the metal-respiration cohort. Four native main primary articles, eight original PMC figures, three rendered growth-study PDF pages, selected review/genome context and native sequence/ontology sources were assessed. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 49f27daec3d29191d6e5fe61e36b615aa6d7af65.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000204 | data/traits/metabolism/organohalide_respiration.yaml | maintained | organohalide respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000204 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000204 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000204 | Every declared public input matches its committed blob. |
| derived-products | passed | True | traitmech:000204 | Rendered scientific fields and the search entry equal the curated record; other changed pages are timestamp-only. |
| source-identity-canary | passed | True | traitmech:000204 | The final private canary has no schema, graph, predicate, snippet or grounding findings. Twenty-four excerpt occurrences, two complete reference CDS translations, the original TceA CDS and two exact peptides were checked. The original/reference A261/V261 difference remains explicit. The first short/reused-snippet canary failed and was retained before correction. |

## Scientific And Domain Assessments

### Edges0–4: donor, acceptor and organismal phenotype

graph: supported. Targets: traitmech:000204.

The1999 H2/TCE cultures have increased cell counts relative to H2/no-acceptor controls. Growth uses supplemented anaerobic medium; PCE yield numbers in the introduction cite the earlier study. Duplicate/repeated experiments do not establish plotted replicate aggregation. These edges identify physiological donor/acceptor roles and growth, without a direct ATP/proton-yield or hydrogenase/carrier assignment.

### Edges5–6: PCE reduction without a forced locus identity

graph: supported. Targets: traitmech:000204.

The1998 partially purified PCE-reducing preparation converts PCE to TCE without further TCE/DCE/VC turnover. Its source is a mixed enrichment containing strain195 and its assay uses artificial reductants. Partial purification is not proof of a pure native stoichiometric complex. The graph represents the activity without silently assigning it to DET0318.

### Edges7–17: TceA and alternative DCE branches

graph: supported. Targets: traitmech:000204.

Peptide-led cloning connects tceA with the TCE-reducing enzyme preparation. The1998 time course reports all three DCE products, including low-accumulating1,1-DCE; the2000 table separately assays the three DCE substrates and reports VC/downstream ethene. Purified-preparation trans-DCE accumulation differs from membrane/culture patterns. Alternatives are not simultaneous reactants or equal product yields. PCE is inactive in the2000 TceA assay.

### Edges9,18–19: biochemical VC reduction versus growth

graph: supported. Targets: traitmech:000204.

The enzyme preparation slowly reduces VC to ethene under artificial-donor conditions. The organismal study reports slow VC turnover without accelerating utilization and interprets it as apparently cometabolic under those conditions. The graph does not assert VC-supported growth, universal incapacity in every condition, chloride mass balance or direct energy conservation in the terminal step.

### TceA example and withdrawn DET0318 causal assignment

grounding: supported. Targets: traitmech:000204.

Current reviewed PE1 Q3ZAB8 matches the complete CP000027.1/DET0079 CDS and verified strain195 reference proteome. Original AF228507.1 differs at A261/V261, a native UniProt conflict; both experimental peptides match. Original strain qualifier and complete tceB are absent. DET0318 also matches its reference CDS but native PE4 prediction and proteomic/activity association do not establish direct isolated-locus catalysis. Experimental stock and raw peptide identity remain bounded.

### Seven exact chemicals, general process and reviewed labels

grounding: supported. Targets: traitmech:000204.

Native chemical responses distinguish PCE/TCE, all three DCE isomers, chloroethene and ethene using active labels, formulas and InChI. Cis SMILES is incompletely stereospecified and is not used for geometry. Dihydrogen and general anaerobic respiration use verified reused identities. IPR012832 is a C-terminal domain and cannot ground the whole named TceA node. Source-defined activities and TceA remain reviewed label-only without an exhaustive ontology-absence claim.

### Scope: association, prediction and measured terminal chemistry

graph: supported. Targets: traitmech:000204.

Fung qPCR/proteomic/resting-cell results do not prove direct DET0318 sufficiency, necessity or every substrate assignment. Unequal proteomic input prevents abundance inference; representative-vial/dual-axis plots do not establish stoichiometric closure. Seshadri genomic architecture is hypothetical; inferred TceB/Tat/FeS/carrier assignments remain outside demonstrated edges. Source caption/reference inconsistencies and incomplete supplements are retained.

### Sixteen verified sources, guarded history and generated products

provenance: supported. Targets: traitmech:000204.

Fourteen newly selected objects plus two verified reused ontology objects retain original hashes and pending local library receipts. The image and chemical ZIPs are task-created packages of unchanged native material, not publisher supplements. Processed Seshadri text is explicitly distinct from an original PDF and has an unknown retrieval time. CAPTCHA/empty downloads are excluded. Guarded curation/history, regeneration, exact product comparisons and QC passed at the declared source revision; no Drive publication or independent approval is inferred.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/aem.64.4.1270-1275.1998; https://pmc.ncbi.nlm.nih.gov/articles/PMC106140/ | supports | Native main Methods, Results/Discussion, Tables1–2 and all three figure captions assessed. Enzyme fractions derive from a methanol/PCE enrichment, not pure strain195. Artificial-donor assays distinguish PCE-to-TCE from TCE/DCE/VC reactions. Partial purification, unresolved oligomeric state, isomer distribution, analytical mass transfer and indirect corrinoid/FeS evidence remain explicit. Figure pixels are separately acquired and not certified by this text assessment. |
| source-2 | doi:10.1128/aem.66.12.5141-5147.2000; https://pmc.ncbi.nlm.nih.gov/articles/PMC92435/ | supports | Native main Methods, Results, Table1/notes, Discussion and both figure captions assessed. Peptide-led tceA cloning links AF228507 to the enrichment-derived enzyme; current reference/CDS identity is a separate check. Artificial-donor GC assays establish substrate/product scope, not growth on all substrates. PCE inactivity, slow VC turnover, biochemical versus genetic evidence, inferred FeS/Tat/membrane-anchor assignments and unknown native electron donors remain explicit. Native figure pixels and raw sequences are separate evidence. |
| source-3 | doi:10.1128/aem.00215-07; https://pmc.ncbi.nlm.nih.gov/articles/PMC1932842/ | supports | Native main Methods, Results, Discussion and four figure captions assessed. Strain195 transcript/proteomic measurements and resting-cell assays associate TceA/PceA with supplied substrates. DET0318 identification includes personal communication and cellular association, not isolated recombinant catalysis or knockout. Unequal proteomic input, detection limits, qPCR replication and representative-vial activity plots remain explicit. Fig4 opening caption conflicts with panel conditions. Supplement, raw peptide spectra and native image pixels are separate/unassessed. |
| source-4 | doi:10.1128/aem.65.7.3108-3113.1999; https://enviro.wiki/images/2/22/Maymo-Gatell-1999-Reductive_dechlorination.pdf | supports | Original ASM PDF from an observed public Enviro.Wiki mirror. Main Methods, Results, Discussion, Table1 and native pages3109–3111/Figures1–6 assessed. H2/TCE growth has direct cell-count/no-acceptor control; VC/trans-DCE turnover is slow and apparently cometabolic under these conditions. Duplicate incubations/repeated experiments do not establish plotted replicate aggregation. PCE growth-yield numbers cite the1997 study; cis-DCE preparation toxicity and unbalanced assay coverage remain explicit. |
| source-5 | doi:10.1098/rstb.2012.0322; https://pmc.ncbi.nlm.nih.gov/articles/PMC3638463/ | context_only | Native review abstract and sections1–2 through the opening substrate-specificity discussion assessed as definition/context. Distribution, family/function heterogeneity and organism-level energy conservation do not assign a specific locus to a catalytic substrate. Historical claims about structural/genetic availability are not treated as current facts. Later classification analysis, images and supplements are unassessed. |
| source-6 | source:tavily:science1102226-organohalide-primary-extract-json; https://escholarship.org/content/qt3tw4j26x/qt3tw4j26x.pdf?t=qy4rsj | context_only | Processed Tavily extraction of the observed legal eScholarship PDF. Main narrative, Figure1 caption/schematic transcription and genome-deposition endnote assessed. Predicted hydrogenase/carrier/regulatory architecture is not experimental causal proof. Table1 extraction is incomplete; native image pixels and supplementary Methods/tables/figures unassessed. Appended unrelated Drosophila article text is excluded. Original download returned empty HTTP202. Exact retrieval timestamp unknown; file capture and assessment times are separate. The access timestamp here records source inspection; exact retrieval time is unknown and remains null in the manifest. |
| source-7 | source:uniprot:Q3ZAB8-json; https://rest.uniprot.org/uniprotkb/Q3ZAB8.json | context_only | Current reviewed PE1 strain195 TceA reference,entry98/sequence1,554aa. Complete CP000027.1 CDS matches; original AF228507.1 differs only at residue261 (A versus currentV), explicitly annotated by UniProt. Both experimentally sequenced peptides match. Native function assertions are traced to assessed primary studies; motif-predicted cofactors/topology remain distinct from direct measurements. |
| source-8 | source:uniprot:Q3Z9N3-json; https://rest.uniprot.org/uniprotkb/Q3Z9N3.json | context_only | Current unreviewed PE4 predicted DET0318 reference,entry104/sequence1,495aa; complete strain195 CP000027.1 CDS matches. This establishes reference identity, not isolated PceA catalytic activity. Fung2007 supplies cellular expression/proteomic/activity association; genome annotation alone does not certify the original purified PCE enzyme. |
| source-9 | source:uniprot:UP000008289-proteome-json; https://rest.uniprot.org/proteomes/UP000008289.json | context_only | Native strain195 reference proteome identifies taxon243164 and links CP000027. The free-text description incorrectly says strictly aerobic and is excluded from phenotype evidence; the directly assessed experiments are anaerobic. Reference identity does not certify experimental stocks. |
| source-10 | source:interpro:IPR012832-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012832/ | context_only | Native active entry is a reductive-dehalogenase C-terminal domain, not an entire protein family or named TceA. Existing whole-protein grounding is therefore semantically inexact. No broad absence claim about other ontology terms. |
| source-11 | source:ncbi:AF228507-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AF228507&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native original deposition AF228507.1,2597bp,contains complete tceA AAF73916.1 and an upstream unknown CDS. Complete translation and two primary peptide matches verified. Source taxon is species-level61435 with no strain qualifier. TceA A261 differs from reference V261; no complete downstream tceB is provided in this deposit despite the paper deposition sentence. |
| source-12 | source:ncbi:CP000027-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=CP000027&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native strain195 chromosome CP000027.1,taxon243164,1469720bp. Complete table11 CDS translations for DET0079 and DET0318 exactly match current protein references. Original TceA sequence difference retained; no experimental-stock or full construct certification. |
| source-13 | source:pmc:organohalide-1998-2000-2007-native-main-assets; https://pmc.ncbi.nlm.nih.gov/ | supports | Task-created ZIP of eight unchanged native PMC main figures: Magnuson1998 Figures1–3, Magnuson2000 Figures1–2, Fung2007 Figures1/3/4. All inspected. Kinetic product distributions, partial purification, sequence-motif inference, log transcript ratios, peptide coverage and representative-vial dual-axis assays remain distinct. Not a publisher supplement or raw image-data archive. |
| source-14 | source:ols:organohalide-chloroethene-identities-bundle; https://www.ebi.ac.uk/ols4/api/ | context_only | Task-created ZIP of fourteen unchanged OLS JSON search/term responses plus manifest. Seven active neutral chemical identities verified using labels, formulas and InChI, including distinct cis/trans/1,1-DCE. Cis SMILES lacks complete stereo specification and is not used to establish geometry. Chemical identity is not reaction stoichiometry or physiological substrate proof. |
| source-15 | source:ols:CHEBI18276-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276 | context_only | Active dihydrogen identity, H2; physiological donor use is established separately in the strain195 experiments. |
| source-16 | source:ols:GO0009061-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009061 | context_only | Active general anaerobic-respiration biological-process identity, explicitly contextualized to strain195 H2/TCE respiratory growth. |

## Limits And Additional Notes

- Representative strain195 physiology and enrichment-derived terminal chemistry do not establish a universal complete organohalide-respiration pathway. Multiple DCE edges denote alternatives, not simultaneous balanced reactions or invariant product proportions.
- Slow VC-to-ethene activity does not establish VC-supported growth in the assessed strain195 conditions. Growth requires supplemented medium; direct proton/ATP and chloride-balance stoichiometry are not inferred.
- Partial enrichment purification and peptide-led cloning differ from isolated recombinant-locus sufficiency or native knockout necessity. DET0318 remains an indirect assignment; the corresponding causal example was removed.
- TceA original A261/current V261 discrepancy is retained. Original AF228507 has no strain qualifier or complete tceB; current CDS/proteome links do not certify experimental stocks, every construct or raw peptide identifications.
- Native carriers, hydrogenase assignment, TceB anchoring, Tat orientation and precise FeS complement remain proposed or unresolved in the selected studies. Genomic predictions and expression abundance are not direct causal proof.
- Four native main primary articles and eight selected native PMC figures plus three rendered PDF pages were assessed. Fung Figure2 pixels, supplementary TableS1 and raw MS/MS were not assessed. The1997 full text was unavailable.
- The Seshadri source is processed Tavily text, not an original PDF; its incomplete table, supplements, native pixels and unrelated appended article text are excluded. Exact retrieval time remains null; capture/inspection times are separate. The Hug review was assessed only for its abstract and opening definition/context sections.
- Figure aggregation, unequal proteomic input, source caption/reference inconsistencies, assay mass-transfer limitations and unresolved oligomeric state remain explicit. Exact chemical identity does not establish reaction stoichiometry.
- All16 selected library objects are durable locally with pending receipts, not verified Drive publication. The mirrored ASM PDF retains unknown rights rather than an inferred open license. Excluded CAPTCHA/empty downloads do not count as scientific sources.
- Definition, hierarchy, PROPOSED status and other inherited occurrence evidence are retained; this is a bounded author self-assessment without independent or human scientific approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T163737Z-organohalide-growth-terminal-enzyme-chemistry
kind: record
repository: culturebotai/TraitMech
title: 'Organohalide respiration: growth and terminal enzyme chemistry'
started_at: '2026-12-11T15:47:19Z'
finished_at: '2026-12-11T16:37:37Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review without independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Direct strain195 H2/TCE growth and separately assayed terminal chemistry
  support a representative organohalide graph. Exact chemical identities distinguish
  alternative DCE pathways and slow VC reduction. Peptide/CDS checks support a bounded
  TceA reference while retaining its original/reference difference; domain-as-protein
  and indirect PceA overclaims were removed. Complete native electron delivery and
  energetic coupling remain unresolved.
source:
  git_revision: 49f27daec3d29191d6e5fe61e36b615aa6d7af65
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
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: ea2e76b16ee532194277266cff88c1fe66c957fe0328cbe3e2cefef6474e2b6d
    role: context
  - path: app/dashboard/priority.json
    sha256: 9431c0b820ba300cb04439702e55d793a8c4986a961128f38cec2855dd1cc428
    role: context
  - path: app/discussions/data.js
    sha256: 96b38edac1d44e21300a6012951b1c73a9086c4bfe1a4463257b326645a06d2c
    role: context
  - path: data/traits/metabolism/anaerobic_respiration.yaml
    sha256: a11d1f7561951a2bc5c96602c17c7f8212ae8298d702d2615d2dc8bc82099fea
    role: context
  - path: data/traits/metabolism/organohalide_respiration.yaml
    sha256: d22f4cc2259ef500bdba029f5d88ebc3cc2e065e7eec052e24796ca89b057556
    role: target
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
  - path: history/records/organohalide_respiration/2026-09-15T042644Z-codex-ad7c4c.yaml
    sha256: 9c4423fa5ed15a78c210e3411381f329b4dc890793b1937675dd829ec880ffea
    role: context
  - path: history/records/organohalide_respiration/2026-12-11T161932Z-codex-020a8a.yaml
    sha256: 204ac75958d6ffc663b1d6e4435a7601868910e1eb933a6a27495971f5767aa1
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: bbda16df04bc6a25fc77afdac03c6f9912abcb2b71cef1b363ca35d4e211ae4e
    role: context
  - path: pages/traits/metabolism/organohalide_respiration.html
    sha256: f7b008d59d8ce7b33d971f63182e154062bb8302342c9061e9205befbbd176fd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: e948da773ca2880ad3513e07f6c5f32c036f4e4a40eeb09f01661a3ba8a830c6
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f9651413445762f12836cc97e1bfe1a64d24bc904e4d329b229d012b24be8c3b
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 94d6529ccd7c3a1ed3d7c557294436cc2b14ee6ce510688e4fe9a09cc5e4d516
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: af45b0738ffa999be90aa90978ad441f0c158e6c89103c8c177d964803832273
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: d9eafd82443d75f818b5e41fe0f1cbbd3e3e874e6864633ab355395e86326462
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b610ace03459e71fb2fa299240d0f0f389739ceab37889ae2e766761d7c48251
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 0e23c17d84efc695a4cd4c10d09e82d2488e8809463611b194d98d8597490b66
    role: context
  - path: research/organohalide-causal-research-2026-12-11.md
    sha256: 6d88192ec7426433b250d848c44304b9bba33402bab4ce4d890b77f608c4c15b
    role: context
  - path: research/organohalide-causal-sources-2026-12-11.json
    sha256: 687640185796f47f432d98a91e48b6cd64b73d144ad980351fa9927788440dce
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_organohalide_respiration_trait.py
    sha256: e4776716224978f50c10b63f9fe146b9b23832aabe7b4db7a207dd8fde790f64
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000204
  path: data/traits/metabolism/organohalide_respiration.yaml
  label: organohalide respiration
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: One graph with fifteen nodes, twenty edges and one reviewed protein
    example; corrected genome/enzyme evidence, refreshed canonical growth citation,
    historical clarification, an OPEN gap, history and affected generated products.
  selection: One existing microbiology respiration sketch selected after the metal-respiration
    cohort. Four native main primary articles, eight original PMC figures, three rendered
    growth-study PDF pages, selected review/genome context and native sequence/ontology
    sources were assessed. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000204
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Inherited definition, hierarchy, PROPOSED status and older1997 occurrence
      evidence
    reason: Preserved; the1997 full text was unavailable and the current growth branch
      instead uses the directly assessed1999 study.
  - target: Native carriers, direct DET0318 catalytic identity, TceB anchoring, Tat
      orientation, exact FeS complement and ATP/proton coupling
    reason: Not established by the selected evidence; an OPEN discussion remains.
  - target: Fung Figure2 pixels, supplementary TableS1 and raw MS/MS; complete stocks/constructs,
      raw datasets and image integrity
    reason: Unavailable or outside this bounded assessment.
  - target: Seshadri incomplete table, supplements/native pixels and unrelated appended
      article; later Hug classification analysis
    reason: Explicitly excluded from the selected processed or opening-section evidence
      scope.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just audit-uniprot --merge-existing --accession Q3ZAB8
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000204
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000204
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input matches its committed blob.
  target_ids:
  - traitmech:000204
  command: uv run --offline python .temp/causal-20261210/inspect_organohalide_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and the search entry equal the curated record;
    other changed pages are timestamp-only.
  target_ids:
  - traitmech:000204
  command: uv run --offline python .temp/causal-20261210/verify_organohalide_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-identity-canary
  name: source-identity-canary
  status: passed
  required: true
  summary: The final private canary has no schema, graph, predicate, snippet or grounding
    findings. Twenty-four excerpt occurrences, two complete reference CDS translations,
    the original TceA CDS and two exact peptides were checked. The original/reference
    A261/V261 difference remains explicit. The first short/reused-snippet canary failed
    and was retained before correction.
  target_ids:
  - traitmech:000204
  command: uv run --offline --with beautifulsoup4==4.14.3 --with pymupdf==1.26.7 python
    .temp/causal-20261210/check_organohalide_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/aem.64.4.1270-1275.1998
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC106140/
  accessed_at: '2026-12-11T15:55:02.575830Z'
  support: supports
  summary: Native main Methods, Results/Discussion, Tables1–2 and all three figure
    captions assessed. Enzyme fractions derive from a methanol/PCE enrichment, not
    pure strain195. Artificial-donor assays distinguish PCE-to-TCE from TCE/DCE/VC
    reactions. Partial purification, unresolved oligomeric state, isomer distribution,
    analytical mass transfer and indirect corrinoid/FeS evidence remain explicit.
    Figure pixels are separately acquired and not certified by this text assessment.
  snapshot_sha256: 132c55bf94fa8297a82b5e3c960e98002841ac991263b8d1c4423b583c5e909f
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/aem.66.12.5141-5147.2000
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC92435/
  accessed_at: '2026-12-11T15:55:02.067073Z'
  support: supports
  summary: Native main Methods, Results, Table1/notes, Discussion and both figure
    captions assessed. Peptide-led tceA cloning links AF228507 to the enrichment-derived
    enzyme; current reference/CDS identity is a separate check. Artificial-donor GC
    assays establish substrate/product scope, not growth on all substrates. PCE inactivity,
    slow VC turnover, biochemical versus genetic evidence, inferred FeS/Tat/membrane-anchor
    assignments and unknown native electron donors remain explicit. Native figure
    pixels and raw sequences are separate evidence.
  snapshot_sha256: 492a2b9bcb066bdd838dea0f700bd524fe5b22ac5657e7544f6117d339533642
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/aem.00215-07
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1932842/
  accessed_at: '2026-12-11T15:55:03.250518Z'
  support: supports
  summary: Native main Methods, Results, Discussion and four figure captions assessed.
    Strain195 transcript/proteomic measurements and resting-cell assays associate
    TceA/PceA with supplied substrates. DET0318 identification includes personal communication
    and cellular association, not isolated recombinant catalysis or knockout. Unequal
    proteomic input, detection limits, qPCR replication and representative-vial activity
    plots remain explicit. Fig4 opening caption conflicts with panel conditions. Supplement,
    raw peptide spectra and native image pixels are separate/unassessed.
  snapshot_sha256: a84492632e1cd676694ddbe40476835424c9486c0a809b213214640052376593
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/aem.65.7.3108-3113.1999
  locator: https://enviro.wiki/images/2/22/Maymo-Gatell-1999-Reductive_dechlorination.pdf
  accessed_at: '2026-12-11T16:04:19.125365Z'
  support: supports
  summary: Original ASM PDF from an observed public Enviro.Wiki mirror. Main Methods,
    Results, Discussion, Table1 and native pages3109–3111/Figures1–6 assessed. H2/TCE
    growth has direct cell-count/no-acceptor control; VC/trans-DCE turnover is slow
    and apparently cometabolic under these conditions. Duplicate incubations/repeated
    experiments do not establish plotted replicate aggregation. PCE growth-yield numbers
    cite the1997 study; cis-DCE preparation toxicity and unbalanced assay coverage
    remain explicit.
  snapshot_sha256: 8608e33fcfe1df0ff7ca7bf0347d72527dbd8ee714ffeea636fe64c528859cc8
- evidence_id: source-5
  kind: authority
  reference: doi:10.1098/rstb.2012.0322
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3638463/
  accessed_at: '2026-12-11T16:01:24.544541Z'
  support: context_only
  summary: Native review abstract and sections1–2 through the opening substrate-specificity
    discussion assessed as definition/context. Distribution, family/function heterogeneity
    and organism-level energy conservation do not assign a specific locus to a catalytic
    substrate. Historical claims about structural/genetic availability are not treated
    as current facts. Later classification analysis, images and supplements are unassessed.
  snapshot_sha256: eae541c5abfd44d5a6ed08a2205a460b3e34bb6fc8576c94afcaf0fdf35de7ca
- evidence_id: source-6
  kind: primary_source
  reference: source:tavily:science1102226-organohalide-primary-extract-json
  locator: https://escholarship.org/content/qt3tw4j26x/qt3tw4j26x.pdf?t=qy4rsj
  accessed_at: '2026-12-11T16:10:34.473986Z'
  support: context_only
  summary: Processed Tavily extraction of the observed legal eScholarship PDF. Main
    narrative, Figure1 caption/schematic transcription and genome-deposition endnote
    assessed. Predicted hydrogenase/carrier/regulatory architecture is not experimental
    causal proof. Table1 extraction is incomplete; native image pixels and supplementary
    Methods/tables/figures unassessed. Appended unrelated Drosophila article text
    is excluded. Original download returned empty HTTP202. Exact retrieval timestamp
    unknown; file capture and assessment times are separate. The access timestamp
    here records source inspection; exact retrieval time is unknown and remains null
    in the manifest.
  snapshot_sha256: b3d6f340d190d56d5d936e6288bad998b95db0d983f473b25fbb226687cd1582
- evidence_id: source-7
  kind: database
  reference: source:uniprot:Q3ZAB8-json
  locator: https://rest.uniprot.org/uniprotkb/Q3ZAB8.json
  accessed_at: '2026-12-11T16:03:52.980287Z'
  support: context_only
  summary: Current reviewed PE1 strain195 TceA reference,entry98/sequence1,554aa.
    Complete CP000027.1 CDS matches; original AF228507.1 differs only at residue261
    (A versus currentV), explicitly annotated by UniProt. Both experimentally sequenced
    peptides match. Native function assertions are traced to assessed primary studies;
    motif-predicted cofactors/topology remain distinct from direct measurements.
  snapshot_sha256: 95a0c32d6f7464f94a4e685fed1adbfe24586b7d1b85367c8d00dcf2992d0fe5
- evidence_id: source-8
  kind: database
  reference: source:uniprot:Q3Z9N3-json
  locator: https://rest.uniprot.org/uniprotkb/Q3Z9N3.json
  accessed_at: '2026-12-11T16:05:37.281708Z'
  support: context_only
  summary: Current unreviewed PE4 predicted DET0318 reference,entry104/sequence1,495aa;
    complete strain195 CP000027.1 CDS matches. This establishes reference identity,
    not isolated PceA catalytic activity. Fung2007 supplies cellular expression/proteomic/activity
    association; genome annotation alone does not certify the original purified PCE
    enzyme.
  snapshot_sha256: b4e0ac8f0996c8fe607e5404e9e9150b1c1663d1da579d4d44a4cbbf113c849f
- evidence_id: source-9
  kind: database
  reference: source:uniprot:UP000008289-proteome-json
  locator: https://rest.uniprot.org/proteomes/UP000008289.json
  accessed_at: '2026-12-11T16:04:44.780805Z'
  support: context_only
  summary: Native strain195 reference proteome identifies taxon243164 and links CP000027.
    The free-text description incorrectly says strictly aerobic and is excluded from
    phenotype evidence; the directly assessed experiments are anaerobic. Reference
    identity does not certify experimental stocks.
  snapshot_sha256: 95635866763755c6f40a6b2270645ba5890d663ca745d105fd54a621edf0add6
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR012832-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012832/
  accessed_at: '2026-12-11T16:05:11.234150Z'
  support: context_only
  summary: Native active entry is a reductive-dehalogenase C-terminal domain, not
    an entire protein family or named TceA. Existing whole-protein grounding is therefore
    semantically inexact. No broad absence claim about other ontology terms.
  snapshot_sha256: c18298bf66ab2562f4f2becfdeb0c9eefad3ab5384ad2e51e309c983ea5c99cf
- evidence_id: source-11
  kind: database
  reference: source:ncbi:AF228507-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AF228507&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T16:04:18.774988Z'
  support: context_only
  summary: Native original deposition AF228507.1,2597bp,contains complete tceA AAF73916.1
    and an upstream unknown CDS. Complete translation and two primary peptide matches
    verified. Source taxon is species-level61435 with no strain qualifier. TceA A261
    differs from reference V261; no complete downstream tceB is provided in this deposit
    despite the paper deposition sentence.
  snapshot_sha256: 8a9408643648daa48bbdab4420f979ed90c8df9a02cb442cc311e035612dbaab
- evidence_id: source-12
  kind: database
  reference: source:ncbi:CP000027-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=CP000027&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T16:07:04.447541Z'
  support: context_only
  summary: Native strain195 chromosome CP000027.1,taxon243164,1469720bp. Complete
    table11 CDS translations for DET0079 and DET0318 exactly match current protein
    references. Original TceA sequence difference retained; no experimental-stock
    or full construct certification.
  snapshot_sha256: 03debb8ae5fe3897ca5664b050f338036e7e945c3b71bdc3643bc1d886d50210
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:organohalide-1998-2000-2007-native-main-assets
  locator: https://pmc.ncbi.nlm.nih.gov/
  accessed_at: '2026-12-11T16:05:58.022851Z'
  support: supports
  summary: 'Task-created ZIP of eight unchanged native PMC main figures: Magnuson1998
    Figures1–3, Magnuson2000 Figures1–2, Fung2007 Figures1/3/4. All inspected. Kinetic
    product distributions, partial purification, sequence-motif inference, log transcript
    ratios, peptide coverage and representative-vial dual-axis assays remain distinct.
    Not a publisher supplement or raw image-data archive.'
  snapshot_sha256: b0ccf3b40d6015b5a629499093a7aaab0acea60e2306d44f499403de656a378f
- evidence_id: source-14
  kind: database
  reference: source:ols:organohalide-chloroethene-identities-bundle
  locator: https://www.ebi.ac.uk/ols4/api/
  accessed_at: '2026-12-11T16:06:22.342166Z'
  support: context_only
  summary: Task-created ZIP of fourteen unchanged OLS JSON search/term responses plus
    manifest. Seven active neutral chemical identities verified using labels, formulas
    and InChI, including distinct cis/trans/1,1-DCE. Cis SMILES lacks complete stereo
    specification and is not used to establish geometry. Chemical identity is not
    reaction stoichiometry or physiological substrate proof.
  snapshot_sha256: ce30d57e6a9d0a8d45a6fadee6aafa24606b34371c1db5c6321fc5f1a7f15088
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI18276-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276
  accessed_at: '2026-12-11T05:35:05.029941Z'
  support: context_only
  summary: Active dihydrogen identity, H2; physiological donor use is established
    separately in the strain195 experiments.
  snapshot_sha256: f7d397d8173862f8c448f1c00cf8595d93531a56b090becf85b33f3fa0ec3434
- evidence_id: source-16
  kind: database
  reference: source:ols:GO0009061-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009061
  accessed_at: '2026-12-11T14:50:01.860231Z'
  support: context_only
  summary: Active general anaerobic-respiration biological-process identity, explicitly
    contextualized to strain195 H2/TCE respiratory growth.
  snapshot_sha256: c34b7b45704d3ef30b8d30ad475b731f9469ab6b3b8969ca33b1bf8ae0360d91
assessments:
- assessment_id: growth-context
  area: graph
  topic: 'Edges0–4: donor, acceptor and organismal phenotype'
  outcome: supported
  summary: The1999 H2/TCE cultures have increased cell counts relative to H2/no-acceptor
    controls. Growth uses supplemented anaerobic medium; PCE yield numbers in the
    introduction cite the earlier study. Duplicate/repeated experiments do not establish
    plotted replicate aggregation. These edges identify physiological donor/acceptor
    roles and growth, without a direct ATP/proton-yield or hydrogenase/carrier assignment.
  target_ids:
  - traitmech:000204
  evidence_ids:
  - source-4
  - source-5
- assessment_id: separate-pce-activity
  area: graph
  topic: 'Edges5–6: PCE reduction without a forced locus identity'
  outcome: supported
  summary: The1998 partially purified PCE-reducing preparation converts PCE to TCE
    without further TCE/DCE/VC turnover. Its source is a mixed enrichment containing
    strain195 and its assay uses artificial reductants. Partial purification is not
    proof of a pure native stoichiometric complex. The graph represents the activity
    without silently assigning it to DET0318.
  target_ids:
  - traitmech:000204
  evidence_ids:
  - source-1
  - source-13
  - source-3
  - source-8
- assessment_id: tcea-substrate-products
  area: graph
  topic: 'Edges7–17: TceA and alternative DCE branches'
  outcome: supported
  summary: Peptide-led cloning connects tceA with the TCE-reducing enzyme preparation.
    The1998 time course reports all three DCE products, including low-accumulating1,1-DCE;
    the2000 table separately assays the three DCE substrates and reports VC/downstream
    ethene. Purified-preparation trans-DCE accumulation differs from membrane/culture
    patterns. Alternatives are not simultaneous reactants or equal product yields.
    PCE is inactive in the2000 TceA assay.
  target_ids:
  - traitmech:000204
  evidence_ids:
  - source-1
  - source-2
  - source-13
  - source-4
- assessment_id: slow-vc-boundary
  area: graph
  topic: 'Edges9,18–19: biochemical VC reduction versus growth'
  outcome: supported
  summary: The enzyme preparation slowly reduces VC to ethene under artificial-donor
    conditions. The organismal study reports slow VC turnover without accelerating
    utilization and interprets it as apparently cometabolic under those conditions.
    The graph does not assert VC-supported growth, universal incapacity in every condition,
    chloride mass balance or direct energy conservation in the terminal step.
  target_ids:
  - traitmech:000204
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-13
- assessment_id: protein-sequence-identity
  area: grounding
  topic: TceA example and withdrawn DET0318 causal assignment
  outcome: supported
  summary: Current reviewed PE1 Q3ZAB8 matches the complete CP000027.1/DET0079 CDS
    and verified strain195 reference proteome. Original AF228507.1 differs at A261/V261,
    a native UniProt conflict; both experimental peptides match. Original strain qualifier
    and complete tceB are absent. DET0318 also matches its reference CDS but native
    PE4 prediction and proteomic/activity association do not establish direct isolated-locus
    catalysis. Experimental stock and raw peptide identity remain bounded.
  target_ids:
  - traitmech:000204
  evidence_ids:
  - source-2
  - source-7
  - source-8
  - source-9
  - source-11
  - source-12
  - source-6
  - source-3
- assessment_id: chemical-domain-identity
  area: grounding
  topic: Seven exact chemicals, general process and reviewed labels
  outcome: supported
  summary: Native chemical responses distinguish PCE/TCE, all three DCE isomers, chloroethene
    and ethene using active labels, formulas and InChI. Cis SMILES is incompletely
    stereospecified and is not used for geometry. Dihydrogen and general anaerobic
    respiration use verified reused identities. IPR012832 is a C-terminal domain and
    cannot ground the whole named TceA node. Source-defined activities and TceA remain
    reviewed label-only without an exhaustive ontology-absence claim.
  target_ids:
  - traitmech:000204
  evidence_ids:
  - source-14
  - source-15
  - source-16
  - source-10
  - source-7
- assessment_id: evidence-tiers
  area: graph
  topic: 'Scope: association, prediction and measured terminal chemistry'
  outcome: supported
  summary: Fung qPCR/proteomic/resting-cell results do not prove direct DET0318 sufficiency,
    necessity or every substrate assignment. Unequal proteomic input prevents abundance
    inference; representative-vial/dual-axis plots do not establish stoichiometric
    closure. Seshadri genomic architecture is hypothetical; inferred TceB/Tat/FeS/carrier
    assignments remain outside demonstrated edges. Source caption/reference inconsistencies
    and incomplete supplements are retained.
  target_ids:
  - traitmech:000204
  evidence_ids:
  - source-3
  - source-13
  - source-6
  - source-2
  - source-1
  - source-4
- assessment_id: provenance-products
  area: provenance
  topic: Sixteen verified sources, guarded history and generated products
  outcome: supported
  summary: Fourteen newly selected objects plus two verified reused ontology objects
    retain original hashes and pending local library receipts. The image and chemical
    ZIPs are task-created packages of unchanged native material, not publisher supplements.
    Processed Seshadri text is explicitly distinct from an original PDF and has an
    unknown retrieval time. CAPTCHA/empty downloads are excluded. Guarded curation/history,
    regeneration, exact product comparisons and QC passed at the declared source revision;
    no Drive publication or independent approval is inferred.
  target_ids:
  - traitmech:000204
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-3
  - source-6
  - source-13
  - source-14
  - source-7
  - source-11
  - source-12
findings: []
actions: []
links:
- research/organohalide-causal-research-2026-12-11.md
- research/organohalide-causal-sources-2026-12-11.json
- history/records/organohalide_respiration/2026-12-11T161932Z-codex-020a8a.yaml
limitations:
- Representative strain195 physiology and enrichment-derived terminal chemistry do
  not establish a universal complete organohalide-respiration pathway. Multiple DCE
  edges denote alternatives, not simultaneous balanced reactions or invariant product
  proportions.
- Slow VC-to-ethene activity does not establish VC-supported growth in the assessed
  strain195 conditions. Growth requires supplemented medium; direct proton/ATP and
  chloride-balance stoichiometry are not inferred.
- Partial enrichment purification and peptide-led cloning differ from isolated recombinant-locus
  sufficiency or native knockout necessity. DET0318 remains an indirect assignment;
  the corresponding causal example was removed.
- TceA original A261/current V261 discrepancy is retained. Original AF228507 has no
  strain qualifier or complete tceB; current CDS/proteome links do not certify experimental
  stocks, every construct or raw peptide identifications.
- Native carriers, hydrogenase assignment, TceB anchoring, Tat orientation and precise
  FeS complement remain proposed or unresolved in the selected studies. Genomic predictions
  and expression abundance are not direct causal proof.
- Four native main primary articles and eight selected native PMC figures plus three
  rendered PDF pages were assessed. Fung Figure2 pixels, supplementary TableS1 and
  raw MS/MS were not assessed. The1997 full text was unavailable.
- The Seshadri source is processed Tavily text, not an original PDF; its incomplete
  table, supplements, native pixels and unrelated appended article text are excluded.
  Exact retrieval time remains null; capture/inspection times are separate. The Hug
  review was assessed only for its abstract and opening definition/context sections.
- Figure aggregation, unequal proteomic input, source caption/reference inconsistencies,
  assay mass-transfer limitations and unresolved oligomeric state remain explicit.
  Exact chemical identity does not establish reaction stoichiometry.
- All16 selected library objects are durable locally with pending receipts, not verified
  Drive publication. The mirrored ASM PDF retains unknown rights rather than an inferred
  open license. Excluded CAPTCHA/empty downloads do not count as scientific sources.
- Definition, hierarchy, PROPOSED status and other inherited occurrence evidence are
  retained; this is a bounded author self-assessment without independent or human
  scientific approval.
tags:
- microbiology
- organohalide
- respiration
- terminal-enzyme
- primary-evidence
```
