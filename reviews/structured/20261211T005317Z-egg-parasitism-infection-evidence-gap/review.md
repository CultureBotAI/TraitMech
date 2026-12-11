# Egg parasitism retains an infection-mechanism evidence gap

- Review: 20261211T005317Z-egg-parasitism-infection-evidence-gap
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T00:15:24Z
- Finished UTC: 2026-12-11T00:53:17Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Direct Vc10 biochemical evidence supports eggshell protein degradation and chitin exposure. Primary infection-perturbation studies remain unavailable, so no complete trait graph or protein example is applied and the target remains unchanged.

## Scope And Provenance

Whole maintained record, five original primary papers with bounded read scope, all Segers 1994 pages, five Ward figures, three native queries and prior phenotype-verification context.

Selection: Graphless microbiology record selected from the maintained curation queue; evidence-limited targets are retained separately from completed graph work.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9b7269350d86d92544240b4c5c965efe02f6ebb9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000726 | data/traits/ecology/fungal_nematode_egg_parasitism.yaml | maintained | fungal nematode egg parasitism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Full repository QC | passed | True | traitmech:000726 | QC passed on the committed research dossier; it does not establish the missing infection mechanism. |
| Committed inputs and unchanged target | passed | True | traitmech:000726 | Public input hashes match committed blobs, and target bytes match the initial assessment. |
| Source import and inspection verification | passed | True | traitmech:000726 | Thirteen originals have verified actual import receipts and cached object hashes. Read scope differs by source and is explicitly retained. |
| Primary causal connection to completed egg infection | unavailable | True | traitmech:000726 | Biochemical eggshell degradation is supported; the primary experiments needed to assess successful penetration and interior colonization remain unreviewed. |

## Scientific And Domain Assessments

### definition, parent_traits and phenotype evidence

identity: supported. Targets: traitmech:000726.

The target requires fungal eggshell penetration and interior colonization. Existing Purpureocillium phenotype evidence is preserved. Enzyme activity, hatching inhibition, larval toxicity and inferred nutrition do not by themselves satisfy the defined target.

### Proposed but unapplied VCP1 eggshell component

evidence: supported. Targets: traitmech:000726.

Segers 1994 directly compares purified active and heat-denatured Vc10 enzyme in prepared M. incognita eggs, supporting protein release and greater chitin-associated staining. This is not a live-fungus VCP1 knockout, complementation or completed infection assay. Replication and egg preparation limits are retained.

### Ward expression, activity and Figure 5 contact observations

scope: supported. Targets: traitmech:000726.

Nutrient and pH effects depend on isolate and time. Predicted promoter motifs are not binding evidence; qPCR and chromogenic activity measure different endpoints. Localized surface roughening does not isolate VCP1 as the necessary cause. All five original figures were inspected.

### Xu, Xie and Lin expression or genome claims

evidence: supported. Targets: traitmech:000726.

Expression, predicted secretion and homology are not causal perturbations. Xie pooled RNA samples; technical replicates are not independent biological sequencing replicates. Lin cites different knockout genes from an earlier paper; the VCP1 homolog must not be substituted for those genes. Actual figures and supplements of these three sources were not reviewed this cycle.

### Taxon metadata and candidate protein P80406

grounding: unknown. Targets: traitmech:000726.

Taxon 280754 and distinct strain/varietal entries do not establish isolate interchangeability. An exact gene query returned zero, while the reviewed species query found P80406: a VC10-associated 20-residue fragment containing two unknown residues and citing an unreviewed 1995 source. No complete protein mapping is established.

### causal_graphs and canonical protein examples

completeness: concern. Targets: traitmech:000726.

The infection pretreatment, inhibitor, knockout and overexpression originals needed to assess the causal bridge remain unavailable. Abstract or secondary claims are retained as leads. The supported biochemical component is not promoted into a complete trait graph.

### Originals, actual receipts and unchanged record

provenance: supported. Targets: traitmech:000726.

Five paper originals, five Ward figures and three native responses have verified actual import receipts and cached hashes. All receipts are pending publication. Rights ambiguity for the historical PDF is preserved. Failed gets are not absence evidence. No curated record, history or generated page mutation occurred.

## Findings

### infection-bridge: Primary causal connection to completed egg infection remains unverified

major / open / confirmed; issue key: egg-parasitism-primary-infection-mechanism-gap.

A biochemical eggshell component is defensible, but primary infection-perturbation sources have not been fully assessed. This is a completeness gap for the requested graph work, not a schema failure or rejection of the phenotype definition.

## Recommended Actions And Acceptance Checks

### inspect-infection-bridge

Acquire and inspect the primary infection experiments before proposing a complete guarded graph.

- Inspect Segers 1996, Lopez-Llorca 2002, Shen 2015 or other direct infection-perturbation originals, including Methods, controls and figures.
- Separate enzyme pretreatment, inhibitor specificity, genetic necessity/complementation, fungal growth effects and completed egg-interior colonization.
- Resolve experimental isolate and candidate protein identities; do not treat a fragment, a name resemblance or a related-strain genome as a complete sequence match.
- Apply only supported nodes and evidence-backed edges through the guarded writer with curation event, repository history and required generation/validation; otherwise retain the open gap.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1099/00221287-140-10-2715; https://repository.rothamsted.ac.uk/id/eprint/6846/1/mic-140-10-2715.pdf | supports | All nine original PDF pages, Figures 1–4 and Tables 1–5; direct biochemical eggshell assay, not live fungal infection. |
| source-2 | doi:10.1371/journal.pone.0035657; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3338732/fullTextXML | supports | Scientific main text, Methods, Tables 1–3 and captions; all five actual figures separately inspected. |
| source-3 | doi:10.1038/s41598-018-19169-5; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5773674/fullTextXML | supports | Selected relevant Results/Methods/Discussion paragraphs only; no whole-paper or actual-figure review. |
| source-4 | doi:10.3389/fmicb.2021.617710; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8058359/fullTextXML | supports | All scientific main text and captions; actual figures, tables and supplements not re-inspected this cycle. |
| source-5 | doi:10.3389/fmicb.2016.01084; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4949223/fullTextXML | supports | All extracted scientific main text and captions; actual figures and supplements not inspected this cycle. |
| source-6 | source:pmc:PMC3338732-pone-0035657-g001-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d59d/3338732/0c07a15532fe/pone.0035657.g001.jpg | supports | Original Ward 2012 figure, visually inspected; panel and assay qualifications in the research note. |
| source-7 | source:pmc:PMC3338732-pone-0035657-g002-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d59d/3338732/48e8a373be64/pone.0035657.g002.jpg | supports | Original Ward 2012 figure, visually inspected; panel and assay qualifications in the research note. |
| source-8 | source:pmc:PMC3338732-pone-0035657-g003-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d59d/3338732/36ca2e2b5da9/pone.0035657.g003.jpg | supports | Original Ward 2012 figure, visually inspected; panel and assay qualifications in the research note. |
| source-9 | source:pmc:PMC3338732-pone-0035657-g004-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d59d/3338732/e78a9641a1c0/pone.0035657.g004.jpg | supports | Original Ward 2012 figure, visually inspected; panel and assay qualifications in the research note. |
| source-10 | source:pmc:PMC3338732-pone-0035657-g005-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d59d/3338732/06299fef9461/pone.0035657.g005.jpg | supports | Original Ward 2012 figure, visually inspected; panel and assay qualifications in the research note. |
| source-11 | source:uniprot:egg-vcp1-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AVCP1+AND+organism_name%3APochonia&amp;format=json&amp;size=500 | context_only | Bounded native query metadata; taxonomy and P80406 fragment limitations are recorded in the research note. |
| source-12 | source:uniprot:taxonomy-search-pochonia-chlamydosporia-json; https://rest.uniprot.org/taxonomy/search?query=Pochonia+chlamydosporia&amp;format=json&amp;size=500 | context_only | Bounded native query metadata; taxonomy and P80406 fragment limitations are recorded in the research note. |
| source-13 | source:uniprot:egg-pochonia-reviewed-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A280754%29+AND+reviewed%3Atrue&amp;format=json&amp;size=500 | context_only | Bounded native query metadata; taxonomy and P80406 fragment limitations are recorded in the research note. |
| bounded-search | research/egg-parasitism-causal-sources-2026-12-11.json; inspection.search_scope and research note access outcomes | context_only | Primary infection-perturbation originals were not accessible through the attempted maintained routes. Abstracts and secondary references remain leads. |

## Limits And Additional Notes

- Original infection-perturbation papers remain unavailable; abstract and secondary claims are not upgraded to verified mechanisms.
- No curated mutation, canonical example or completed causal graph.
- P80406 is a 20-residue VC10 fragment with two unknown residues, not a full sequence match.
- Selected API and publication originals have actual import receipts; pending publication is not shared.
- No paid calls, author contact, comprehensive current correction/retraction clearance or independent scientific sign-off.
- Self-review with one open major completeness finding; not independent scientific sign-off.
- Partial read scope for Lin and unread actual figures/supplements of Lin, Xu and Xie; historical phenotype review is not current notice clearance.
- Bounded searches and failed access routes are not exhaustive absence proof.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T005317Z-egg-parasitism-infection-evidence-gap
kind: record
repository: culturebotai/TraitMech
title: Egg parasitism retains an infection-mechanism evidence gap
started_at: '2026-12-11T00:15:24Z'
finished_at: '2026-12-11T00:53:17Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review, not independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Direct Vc10 biochemical evidence supports eggshell protein degradation and
  chitin exposure. Primary infection-perturbation studies remain unavailable, so no
  complete trait graph or protein example is applied and the target remains unchanged.
source:
  git_revision: 9b7269350d86d92544240b4c5c965efe02f6ebb9
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: data/traits/ecology/fungal_nematode_egg_parasitism.yaml
    sha256: 2847e38e4187d744c887c8cd4408114e27e3319c9bc26a8462da77edca0017b7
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
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/egg-parasitism-causal-research-2026-12-11.md
    sha256: 36f6cf5b0b2e914e518e1a11103ffea78949dba9fb5ffd2e00ec5b709834d50d
    role: context
  - path: research/egg-parasitism-causal-sources-2026-12-11.json
    sha256: 2c991fda2237d1a307f83189aded46dd66a15b624189f2a2c836e731748731cc
    role: context
  - path: research/traits/ecology/fungal_nematode_egg_parasitism-source-verification.json
    sha256: 18377ecd57d8fffdd71110b71cc7952685be8ba36f28c0b30a1405560b0096e0
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  label: fungal nematode egg parasitism
  owner_paths:
  - path: data/traits/ecology/fungal_nematode_egg_parasitism.yaml
    repository: culturebotai/TraitMech
    role: authoritative trait record
  path: data/traits/ecology/fungal_nematode_egg_parasitism.yaml
  target_id: traitmech:000726
scope:
  description: Whole maintained record, five original primary papers with bounded
    read scope, all Segers 1994 pages, five Ward figures, three native queries and
    prior phenotype-verification context.
  selection: Graphless microbiology record selected from the maintained curation queue;
    evidence-limited targets are retained separately from completed graph work.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000726
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Unavailable infection papers, unread actual figures/supplements and trematode
      or larval-only outcomes
    reason: Not established evidence for completed nematode egg penetration and interior
      colonization in this assessment.
checks:
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: QC passed on the committed research dossier; it does not establish the
    missing infection mechanism.
  target_ids:
  - traitmech:000726
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: Committed inputs and unchanged target
  status: passed
  required: true
  summary: Public input hashes match committed blobs, and target bytes match the initial
    assessment.
  target_ids:
  - traitmech:000726
  command: uv run python .temp/causal-20261210/inspect_egg_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: selected-sources
  name: Source import and inspection verification
  status: passed
  required: true
  summary: Thirteen originals have verified actual import receipts and cached object
    hashes. Read scope differs by source and is explicitly retained.
  target_ids:
  - traitmech:000726
  command: python .temp/causal-20261210/publish_egg_provenance.py
  exit_code: 0
  expected_exit_code: 0
- check_id: infection-bridge
  name: Primary causal connection to completed egg infection
  status: unavailable
  required: true
  summary: Biochemical eggshell degradation is supported; the primary experiments
    needed to assess successful penetration and interior colonization remain unreviewed.
  target_ids:
  - traitmech:000726
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1099/00221287-140-10-2715
  locator: https://repository.rothamsted.ac.uk/id/eprint/6846/1/mic-140-10-2715.pdf
  accessed_at: '2026-12-11T00:23:04Z'
  support: supports
  summary: All nine original PDF pages, Figures 1–4 and Tables 1–5; direct biochemical
    eggshell assay, not live fungal infection.
  snapshot_sha256: d8a039f51cbc5531294f25db56b225c2c7046af7b92954e46902ad1c4a9333ca
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1371/journal.pone.0035657
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3338732/fullTextXML
  accessed_at: '2026-12-11T00:19:01Z'
  support: supports
  summary: Scientific main text, Methods, Tables 1–3 and captions; all five actual
    figures separately inspected.
  snapshot_sha256: 1486577605f352a9708b8309d1550452e8b121c314e3a2b2a0d208ce46f0435f
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1038/s41598-018-19169-5
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5773674/fullTextXML
  accessed_at: '2026-12-11T00:18:51Z'
  support: supports
  summary: Selected relevant Results/Methods/Discussion paragraphs only; no whole-paper
    or actual-figure review.
  snapshot_sha256: 286f08b1a0ebf515ab3e32e14e2b333d3fe64c728fffcad51d4023696006e098
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.3389/fmicb.2021.617710
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8058359/fullTextXML
  accessed_at: '2026-12-11T00:19:32Z'
  support: supports
  summary: All scientific main text and captions; actual figures, tables and supplements
    not re-inspected this cycle.
  snapshot_sha256: 4353e844f1ef549588558520026a2a863a259ab021f4ba1c5cc22ea5b712f8d3
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.3389/fmicb.2016.01084
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4949223/fullTextXML
  accessed_at: '2026-12-11T00:19:55Z'
  support: supports
  summary: All extracted scientific main text and captions; actual figures and supplements
    not inspected this cycle.
  snapshot_sha256: 7a9fb4b73b857a967bed289364839e9c6b6bff82d022af5239fd04adafa63d3b
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:PMC3338732-pone-0035657-g001-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d59d/3338732/0c07a15532fe/pone.0035657.g001.jpg
  accessed_at: '2026-12-11T00:32:00Z'
  support: supports
  summary: Original Ward 2012 figure, visually inspected; panel and assay qualifications
    in the research note.
  snapshot_sha256: 516a8b2041710602bebe9173f76639a1676acfbb427e13b859cec9d2cd73d065
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:PMC3338732-pone-0035657-g002-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d59d/3338732/48e8a373be64/pone.0035657.g002.jpg
  accessed_at: '2026-12-11T00:32:28Z'
  support: supports
  summary: Original Ward 2012 figure, visually inspected; panel and assay qualifications
    in the research note.
  snapshot_sha256: 813793fc6c8f3e1e0976d086c116a0bcbe7685969353fe704c2315b5cf284225
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:PMC3338732-pone-0035657-g003-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d59d/3338732/36ca2e2b5da9/pone.0035657.g003.jpg
  accessed_at: '2026-12-11T00:32:29Z'
  support: supports
  summary: Original Ward 2012 figure, visually inspected; panel and assay qualifications
    in the research note.
  snapshot_sha256: 565d1e1f9799a0f6cb452eb2b050bd37bc8b34ff504adb9a83cedf4978db9f49
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:PMC3338732-pone-0035657-g004-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d59d/3338732/e78a9641a1c0/pone.0035657.g004.jpg
  accessed_at: '2026-12-11T00:32:29Z'
  support: supports
  summary: Original Ward 2012 figure, visually inspected; panel and assay qualifications
    in the research note.
  snapshot_sha256: 0536ffdfbc6de240e1e937f405eb96726438ba0cb3d6417ea19d5fb6f176a4a2
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:PMC3338732-pone-0035657-g005-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d59d/3338732/06299fef9461/pone.0035657.g005.jpg
  accessed_at: '2026-12-11T00:32:30Z'
  support: supports
  summary: Original Ward 2012 figure, visually inspected; panel and assay qualifications
    in the research note.
  snapshot_sha256: 05bf383c53146c073b0ca42906330f9f2bceb9b5ea7ea80872d2c3cefd5c87b2
- evidence_id: source-11
  kind: database
  reference: source:uniprot:egg-vcp1-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AVCP1+AND+organism_name%3APochonia&format=json&size=500
  accessed_at: '2026-12-11T00:35:09Z'
  support: context_only
  summary: Bounded native query metadata; taxonomy and P80406 fragment limitations
    are recorded in the research note.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-12
  kind: database
  reference: source:uniprot:taxonomy-search-pochonia-chlamydosporia-json
  locator: https://rest.uniprot.org/taxonomy/search?query=Pochonia+chlamydosporia&format=json&size=500
  accessed_at: '2026-12-11T00:35:10Z'
  support: context_only
  summary: Bounded native query metadata; taxonomy and P80406 fragment limitations
    are recorded in the research note.
  snapshot_sha256: f51af98d0c3501de0a2514cf98bcc0fbc738ffde6e286df45c04cd79cb8c1040
- evidence_id: source-13
  kind: database
  reference: source:uniprot:egg-pochonia-reviewed-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A280754%29+AND+reviewed%3Atrue&format=json&size=500
  accessed_at: '2026-12-11T00:38:46Z'
  support: context_only
  summary: Bounded native query metadata; taxonomy and P80406 fragment limitations
    are recorded in the research note.
  snapshot_sha256: add963eab0c17159f7153489c219c66dcaddf128563eba81c6b7b624c6fff1ab
- evidence_id: bounded-search
  kind: search
  reference: research/egg-parasitism-causal-sources-2026-12-11.json
  locator: inspection.search_scope and research note access outcomes
  accessed_at: '2026-12-11T00:53:17Z'
  support: context_only
  summary: Primary infection-perturbation originals were not accessible through the
    attempted maintained routes. Abstracts and secondary references remain leads.
  search_scope: CBORG Tavily/Valency, Context7 query documentation, web discovery,
    native UniProt queries and bounded ignored/hidden-inclusive local searches. Not
    exhaustive absence proof.
assessments:
- assessment_id: identity
  area: identity
  topic: definition, parent_traits and phenotype evidence
  summary: The target requires fungal eggshell penetration and interior colonization.
    Existing Purpureocillium phenotype evidence is preserved. Enzyme activity, hatching
    inhibition, larval toxicity and inferred nutrition do not by themselves satisfy
    the defined target.
  outcome: supported
  target_ids:
  - traitmech:000726
  evidence_ids:
  - source-4
  - source-5
- assessment_id: biochemical-component
  area: evidence
  topic: Proposed but unapplied VCP1 eggshell component
  summary: Segers 1994 directly compares purified active and heat-denatured Vc10 enzyme
    in prepared M. incognita eggs, supporting protein release and greater chitin-associated
    staining. This is not a live-fungus VCP1 knockout, complementation or completed
    infection assay. Replication and egg preparation limits are retained.
  outcome: supported
  target_ids:
  - traitmech:000726
  evidence_ids:
  - source-1
- assessment_id: regulation
  area: scope
  topic: Ward expression, activity and Figure 5 contact observations
  summary: Nutrient and pH effects depend on isolate and time. Predicted promoter
    motifs are not binding evidence; qPCR and chromogenic activity measure different
    endpoints. Localized surface roughening does not isolate VCP1 as the necessary
    cause. All five original figures were inspected.
  outcome: supported
  target_ids:
  - traitmech:000726
  evidence_ids:
  - source-2
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
- assessment_id: transcriptomes
  area: evidence
  topic: Xu, Xie and Lin expression or genome claims
  summary: Expression, predicted secretion and homology are not causal perturbations.
    Xie pooled RNA samples; technical replicates are not independent biological sequencing
    replicates. Lin cites different knockout genes from an earlier paper; the VCP1
    homolog must not be substituted for those genes. Actual figures and supplements
    of these three sources were not reviewed this cycle.
  outcome: supported
  target_ids:
  - traitmech:000726
  evidence_ids:
  - source-4
  - source-5
  - source-3
- assessment_id: native-identity
  area: grounding
  topic: Taxon metadata and candidate protein P80406
  summary: 'Taxon 280754 and distinct strain/varietal entries do not establish isolate
    interchangeability. An exact gene query returned zero, while the reviewed species
    query found P80406: a VC10-associated 20-residue fragment containing two unknown
    residues and citing an unreviewed 1995 source. No complete protein mapping is
    established.'
  outcome: unknown
  target_ids:
  - traitmech:000726
  evidence_ids:
  - source-11
  - source-12
  - source-13
- assessment_id: infection-mechanism
  area: completeness
  topic: causal_graphs and canonical protein examples
  summary: The infection pretreatment, inhibitor, knockout and overexpression originals
    needed to assess the causal bridge remain unavailable. Abstract or secondary claims
    are retained as leads. The supported biochemical component is not promoted into
    a complete trait graph.
  outcome: concern
  target_ids:
  - traitmech:000726
  evidence_ids:
  - source-1
  - source-3
  - bounded-search
- assessment_id: access-provenance
  area: provenance
  topic: Originals, actual receipts and unchanged record
  summary: Five paper originals, five Ward figures and three native responses have
    verified actual import receipts and cached hashes. All receipts are pending publication.
    Rights ambiguity for the historical PDF is preserved. Failed gets are not absence
    evidence. No curated record, history or generated page mutation occurred.
  outcome: supported
  target_ids:
  - traitmech:000726
  evidence_ids:
  - source-1
  - source-2
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
findings:
- finding_id: infection-bridge
  issue_key: egg-parasitism-primary-infection-mechanism-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Primary causal connection to completed egg infection remains unverified
  description: A biochemical eggshell component is defensible, but primary infection-perturbation
    sources have not been fully assessed. This is a completeness gap for the requested
    graph work, not a schema failure or rejection of the phenotype definition.
  target_ids:
  - traitmech:000726
  field_paths:
  - causal_graphs
  - canonical_examples
  - discussions
  evidence_ids:
  - source-1
  - source-3
  - bounded-search
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/ecology/fungal_nematode_egg_parasitism.yaml
    role: authoritative trait record
actions:
- action_id: inspect-infection-bridge
  description: Acquire and inspect the primary infection experiments before proposing
    a complete guarded graph.
  finding_ids:
  - infection-bridge
  target_ids:
  - traitmech:000726
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/ecology/fungal_nematode_egg_parasitism.yaml
    role: authoritative trait record
  acceptance_checks:
  - Inspect Segers 1996, Lopez-Llorca 2002, Shen 2015 or other direct infection-perturbation
    originals, including Methods, controls and figures.
  - Separate enzyme pretreatment, inhibitor specificity, genetic necessity/complementation,
    fungal growth effects and completed egg-interior colonization.
  - Resolve experimental isolate and candidate protein identities; do not treat a
    fragment, a name resemblance or a related-strain genome as a complete sequence
    match.
  - Apply only supported nodes and evidence-backed edges through the guarded writer
    with curation event, repository history and required generation/validation; otherwise
    retain the open gap.
links:
- research/egg-parasitism-causal-research-2026-12-11.md
- research/egg-parasitism-causal-sources-2026-12-11.json
- research/traits/ecology/fungal_nematode_egg_parasitism-source-verification.json
limitations:
- Original infection-perturbation papers remain unavailable; abstract and secondary
  claims are not upgraded to verified mechanisms.
- No curated mutation, canonical example or completed causal graph.
- P80406 is a 20-residue VC10 fragment with two unknown residues, not a full sequence
  match.
- Selected API and publication originals have actual import receipts; pending publication
  is not shared.
- No paid calls, author contact, comprehensive current correction/retraction clearance
  or independent scientific sign-off.
- Self-review with one open major completeness finding; not independent scientific
  sign-off.
- Partial read scope for Lin and unread actual figures/supplements of Lin, Xu and
  Xie; historical phenotype review is not current notice clearance.
- Bounded searches and failed access routes are not exhaustive absence proof.
tags:
- microbiology
- fungi
- nematodes
- causal-graphs
- evidence-gap
```
