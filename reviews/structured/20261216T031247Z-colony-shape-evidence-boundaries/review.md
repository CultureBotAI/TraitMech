# Colony shape, projection geometry, diameter and central contrast

- Review: 20261216T031247Z-colony-shape-evidence-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T02:36:23.479351Z
- Finished UTC: 2026-12-16T03:12:47.553067Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Keep the seven METPO identities. Separate research on whole-colony outlines, size and the optical and height profile. One matched yeast comparison supports a route for the parent and needs a separate assessment before transfer to a named shape.

## Scope And Provenance

The colony-shape parent and every direct child in the inspected corpus.

Selection: METPO:1007063 or an explicit parent_traits link to that identifier. The same six children occur in the committed ontology.
Coverage: full; 7 reviewed / 7 in the declared population.
Source: git_commit at Git base b42177d30a6c49d5af69baeeec37b6ded1592707.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1007063 | data/traits/other/colony_shape.yaml | maintained | colony shape |
| METPO:1007064 | data/traits/other/circular_colony.yaml | maintained | circular colony |
| METPO:1007065 | data/traits/other/irregular_colony.yaml | maintained | irregular colony |
| METPO:1007066 | data/traits/other/filamentous_colony.yaml | maintained | filamentous colony |
| METPO:1007067 | data/traits/other/punctiform_colony.yaml | maintained | punctiform colony |
| METPO:1007068 | data/traits/other/rhizoid_colony.yaml | maintained | rhizoid colony |
| METPO:1007069 | data/traits/other/fried_egg_shaped_colony.yaml | maintained | fried-egg-shaped colony |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Validate colony shape | passed | True | METPO:1007063 | LinkML accepted the complete maintained record. |
| Validate circular colony | passed | True | METPO:1007064 | LinkML accepted the complete maintained record. |
| Validate irregular colony | passed | True | METPO:1007065 | LinkML accepted the complete maintained record. |
| Validate filamentous colony | passed | True | METPO:1007066 | LinkML accepted the complete maintained record. |
| Validate punctiform colony | passed | True | METPO:1007067 | LinkML accepted the complete maintained record. |
| Validate rhizoid colony | passed | True | METPO:1007068 | LinkML accepted the complete maintained record. |
| Validate fried-egg-shaped colony | passed | True | METPO:1007069 | LinkML accepted the complete maintained record. |
| Validate repository history | passed | True | METPO:1007063, METPO:1007064, METPO:1007065, METPO:1007066, METPO:1007067, METPO:1007068, METPO:1007069 | All 1,578 history records passed the repository-wide link and schema checks. |
| Check category and generated views | passed | True | METPO:1007063, METPO:1007064, METPO:1007065, METPO:1007066, METPO:1007067, METPO:1007068, METPO:1007069 | Verified all six direct children, labels, definitions, exact synonyms, parents, record values in the search index, HTML identities, ten original and library object hashes and their acquisition-record hashes. Rechecked the shared ASM and Kandi excerpts. |
| Check immutable inputs | passed | True | METPO:1007063, METPO:1007064, METPO:1007065, METPO:1007066, METPO:1007067, METPO:1007068, METPO:1007069 | Compared each frozen repository input with its committed blob. External evidence is identified separately by source and hash. |
| Strict corpus validation and derived report checks | passed | True | METPO:1007063, METPO:1007064, METPO:1007065, METPO:1007066, METPO:1007067, METPO:1007068, METPO:1007069 | Repository-wide checks passed at the inspected revision. The graph, snippet and ontology checks are structural diagnostics. They do not judge scientific support. |

## Scientific And Domain Assessments

### Parent and direct children

identity: supported. Targets: METPO:1007063, METPO:1007064, METPO:1007065, METPO:1007066, METPO:1007067, METPO:1007068, METPO:1007069.

The records mirror METPO. Round colony and fried-egg colony occur as exact synonyms on their respective records. The morphology ancestor is broader. Microscopic rosettes and pigment or margin descriptors do not expand this set.

### Macroscopic outline

graph: concern. Targets: METPO:1007063.

The ASM criteria define the measured feature. The graphless parent can use a representative yeast route if restricted to observed outline changes. Area, surface patterns and simulated adhesion are separate variables.

### Round form

scope: concern. Targets: METPO:1007064.

The ASM protocol distinguishes form from an entire margin. Di Franco describes internal filament bundles in a macroscopically round colony. Relative circularity or a compact colony in a micrograph does not establish a universal threshold. The upper-left comparison in Chen Figure 1A–B provides a round deletion example at the printed scale. A qualitative score remains a curator interpretation.

### Irregular form

scope: concern. Targets: METPO:1007065.

The local criterion excludes round and rhizoid forms. Boundary measurements identify non-circularity. The broad projections in the upper-left wild-type image of Chen Figure 1A are consistent with an irregular outline. No root-like branching is evident at that scale. Transfer to other conditions requires separate justification.

### Existing Flo11 graph

graph: supported. Targets: METPO:1007066.

The two edges in filamentous_colony_flo11_contribution cover participation in pseudohyphal growth and its conditional expression at the colony periphery. The genotype comparison and accompanying micrographs support that interpretation with the current strain qualification. A wash assay or a domain assignment cannot replace it.

### Thin branching projections

representation: concern. Targets: METPO:1007068.

The OMP distinction is at colony level. The round SINett comparison illustrates why microscopic filament bundles cannot establish an outward branching outline. Independent whole-colony observations are needed for a rhizoid mechanism.

### Size criterion

quantity: concern. Targets: METPO:1007067.

METPO and OMP use a strict boundary below 1 mm. The Kandi introduction includes the boundary value. Size and form can be measured together, but neither a lower relative area nor the absence of a fringe supplies an absolute diameter.

### Elevation and opacity

evidence: concern. Targets: METPO:1007069.

The local definition also calls for a raised center. The first excerpt supports optical contrast. A profile or other independent height observation would be needed to connect central elevation to its cause.

## Findings

### geometry: Descriptive sources leave the geometry mechanism open

minor / open / confirmed; issue key: colony-shape-geometry.

The four records retain mechanism gaps. A matched yeast study supplies a lead for the parent. Relative circularity alone cannot resolve all three specific shapes. The bacterial microscopy comparison also separates filament organization from outline.

### cutoff: Pinpoint thresholds differ at exactly one millimeter

minor / open / confirmed; issue key: colony-shape-cutoff.

The note treats two close diameter conventions as matching without naming their different treatment of the boundary.

### profile: The optical description leaves height untested

minor / open / confirmed; issue key: colony-shape-profile.

The source excerpt addresses opacity and translucency. It cannot support a causal mechanism of center elevation.

## Recommended Actions And Acceptance Checks

### follow-geometry

Review the original outline figures and genetic comparisons in a separate graph curation pass. Evaluate each endpoint against its definition and keep simulated confinement qualified.

- Verify contextual genotype, imaging scale, contour geometry and assay readout for each proposed edge. Leave the endpoint open wherever the primary comparison fails to discriminate it.
- Require source-specific exact excerpts and valid discussion anchors. For any edits use the guarded writer, both history layers, current graph and grounding reports, just validate-strict, just validate-history, just validate-products and just qc.

### follow-cutoff

Qualify the source note and require a diameter with a stated observation time in any mechanism study.

- Preserve the strict OMP threshold and the inclusive Kandi convention separately. Never convert area rank alone to a pinpoint assignment.
- Require source-specific exact excerpts and valid discussion anchors. For any edits use the guarded writer, both history layers, current graph and grounding reports, just validate-strict, just validate-history, just validate-products and just qc.

### follow-profile

Seek independent profile and time-course observations in a suitable microbial system before proposing a height mechanism.

- Demonstrate separate evidence for topography and opacity. Retain the open mechanism question if height remains unsupported.
- Require source-specific exact excerpts and valid discussion anchors. For any edits use the guarded writer, both history layers, current graph and grounding reports, just validate-strict, just validate-history, just validate-products and just qc.

## Category Boundaries

- retain: METPO:1007063, METPO:1007064, METPO:1007065, METPO:1007066, METPO:1007067, METPO:1007068, METPO:1007069. Retain the inherited identifiers and hierarchy. The shape states differ in their criteria, and shared sources do not make them synonymous.
- split: METPO:1007064, METPO:1007065, METPO:1007066, METPO:1007067, METPO:1007068, METPO:1007069. Partition the evidence review by measured feature. This decision proposes separate lines of research and leaves the current ontology hierarchy unchanged.
- defer: METPO:1007064, METPO:1007065, METPO:1007068. Defer categorical assignments from yeast rim fluctuation alone. Use matched images to distinguish broad lobes from fine branching in each proposed example.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| metpo | data/raw/metpo.owl; Classes METPO:1007062 through METPO:1007069, labels, superclass links, definitions and exact synonyms | supports | The tracked ontology places all six children under colony shape. The diameter and center-to-rim criteria already occur in the upstream definitions. |
| population | data/traits, research, scripts and reviews/structured; Initial ignored-file-inclusive filesystem search and full parent reconciliation | supports | Among 1,130 trait files, seven met the explicit membership rule. The other literal reference in the rosette record explains a distinction between cells and colonies. It is not a parent link. |
| search-projection | pages/data/traits.json; All seven identifier-indexed objects | supports | Every maintained field appeared with its source value. The individual rendered pages also carry the expected identifiers and labels. Regeneration belongs to the maintained page builder. |
| asm | https://asm.org/asm/media/protocol-images/colony-morphology-protocol.pdf; ASM Colony Morphology Protocol, pp. 2–4, Figure 1 and circular example | supports | Form, margin and elevation occupy separate rows. The form row includes punctiform as well as circular, filamentous, irregular and rhizoid. Filamentous is also used for a margin. Only the visible labels were used. The protocol supplies descriptive vocabulary. |
| omp | https://raw.githubusercontent.com/microbialphenotypes/OMP-ontology/master/omp.obo; OMP:0000103, OMP:0000166, OMP:0000167, OMP:0000088, OMP:0000168 and OMP:0000240 | supports | This release describes thin individual projections for filamentous, branching projections for rhizoid, and a diameter below one millimeter for punctiform. Its irregular definition includes size language and differs from the local exclusions. |
| kandi | doi:10.7759/cureus.374; Introduction, list of size and shape descriptors | partial | The introduction distinguishes size from shape. Its pinpoint bin includes 1 mm. The study itself concerns a different colony appearance. It does not experimentally explain any of the listed outlines. |
| lo | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/78ea/25236/37b753f2cbc6/mk0180513002.jpg; Lo and Dranginis, DOI 10.1091/mbc.9.1.161, Figure 2A–D | supports | Peripheral cell chains are visible in panels A and B. Panels C and D show compact outlines. The micrographs alone do not supply a universal shape classifier. |
| fichtner | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0100/2780560/4a18b2a85460/mmi0066-1276-f1.jpg; Fichtner et al., DOI 10.1111/j.1365-2958.2007.06014.x, Figure 1B | supports | The FLO8-restored diploid comparison shows a fringe with functional FLO11 and a compact boundary with FLO11 deleted. The plate washing panels address a separate question. |
| protein | https://rest.uniprot.org/uniprotkb/P08640.json; UniProtKB P08640, organism, gene and native entry version | context_only | The S288c FLO11 reference is pertinent to the BY-series comparison. It does not authenticate the sequence of the Sigma1278b strains. |
| domain | https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR018789/; InterPro IPR018789, entry type | context_only | The inspected domain is narrower than the Flo11 protein in the filamentous-colony graph. |
| chen | doi:10.1371/journal.pcbi.1003979; PMID 25504059, Figure 1 legend, shape Results, strain and boundary analysis Methods, simulation and Discussion | partial | Two measures found stronger departures from circularity in FLO11 colonies than in the otherwise isogenic deletion comparison. The model proposes surface confinement. It does not establish a biochemical intermediate or a categorical shape cutoff. |
| outlines | doi:10.1371/journal.pcbi.1003979; Original PDF, Figure 1A–D on p. 3, Figure 2 on p. 5 and Figure 3 on p. 6 | partial | In the upper-left matched pair the FLO11 colony has a lobed outline without conspicuous root-like projections. The deletion colony appears rounder. Several other pairs look nearly round in both backgrounds. Figure 2 models expansion and Figure 3 examines surface folds. Neither replaces an image of an observed boundary. |
| bacillus | doi:10.1186/1471-2180-2-33; PMID 12429070, Morphotypes, Scanning electron microscopy, Figure 12 caption and Discussion | partial | Di Franco and colleagues describe the SINett colony as round and compact despite its internal filaments. Their microscopy account describes bundles turning back toward the center. The causal locus remains unresolved. This reading covers the text and caption only. |
| boundary | https://pmc-oa-opendata.s3.amazonaws.com/PMC4263361.1/pcbi.1003979.s005.pdf; Chen et al., S5 Figure, panels A and B, and corresponding article legend | partial | Panel A illustrates radial profiles of lobed and smooth images. In the upper-left time series of panel B the FLO11 average rises above the deletion average. The separation varies across panels. Fluctuation measures variation along a contour and cannot resolve branching by itself. |
| bertin | DOI:10.1371/journal.pone.0068373; Publisher Results, description accompanying Figure 4A and the maintained first excerpt | partial | The description supports an opaque center with a translucent rim. This specific passage supplies neither a height measurement nor causal evidence for an elevated center. |

## Limits And Additional Notes

- Membership review covers every selected record. The causal literature review is partial. The main yeast colony images and S5 boundary plots were inspected. The bacterial morphology comparison relies on descriptions and captions. The boundary review does not include resegmentation or raw replicate analysis.
- The tracked METPO release, historical OMP object and inspection of the Bertin description bound the terminology check. No independent MICRO release validation or exhaustive mapping search is claimed.
- The review uses original hashes for the inspected studies. Local acquisition receipts do not establish Drive publication. No new protein assignment, taxon authentication, expression-module claim or phenotype record edit was made.
- The seven maintained YAML files own future curation. Earlier enrichment scripts explain their initial citation choices. The checked generated outputs are projections.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T031247Z-colony-shape-evidence-boundaries
kind: category
repository: culturebotai/TraitMech
title: Colony shape, projection geometry, diameter and central contrast
started_at: '2026-12-16T02:36:23.479351Z'
finished_at: '2026-12-16T03:12:47.553067Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent contributed to the existing filamentous-colony
    record. This review provides no independent or human sign-off.
skill: .claude/skills/review-yaml-category/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Keep the seven METPO identities. Separate research on whole-colony outlines,
  size and the optical and height profile. One matched yeast comparison supports a
  route for the parent and needs a separate assessment before transfer to a named
  shape.
source:
  git_revision: b42177d30a6c49d5af69baeeec37b6ded1592707
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: .claude/skills/review-yaml-category/SKILL.md
    sha256: bb113dff90c4ea42bd0abaafa3df8054009122e094c0d66b5b1d15421f4e50de
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: conf/record_review.yaml
    sha256: 5adc6244761fb2baf8a059d81f23b0c9b32a33f9426ab84094234c3ec417269d
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/rosette_cell_arrangement.yaml
    sha256: 542a8699d772f42fde328485e829dcb4cc4e4851c0993dfb931f2e1e976935f2
    role: context
  - path: data/traits/other/circular_colony.yaml
    sha256: 0d8b512cb72aa23bfa56c13a35cc004362fcb2a96bc3a82ca4eb4b18a28c3e91
    role: target
  - path: data/traits/other/colony_morphology.yaml
    sha256: 02a131c2b229cbba250a297e6a41d31c37445b9ec45b8632464be5240f585316
    role: context
  - path: data/traits/other/colony_shape.yaml
    sha256: 29a2b4f0522db69494d7b8385104eba3c590d7c51c4920c4e97d13ca2f20415f
    role: target
  - path: data/traits/other/filamentous_colony.yaml
    sha256: cffa65f3e0a7cb6dbc33ec4a13f1c91d290da9eaea30f07d59549b551e175aa2
    role: target
  - path: data/traits/other/fried_egg_shaped_colony.yaml
    sha256: f8dc584c554b92e35593935d154943d73d8396ad9be0f1806f4614e17eb5652f
    role: target
  - path: data/traits/other/irregular_colony.yaml
    sha256: c24c873ef2cf6e7a3e785f52b86d09e7e0da64d7142b80167edb42a6a8f07f0e
    role: target
  - path: data/traits/other/punctiform_colony.yaml
    sha256: 004a70bf223a6e188097e0d9fc46d81ee94cb6fa6c981ae0c7859d8587b30bbc
    role: target
  - path: data/traits/other/rhizoid_colony.yaml
    sha256: b8501e1c7eededbfe50a03f6cb11e81db1872431bf66cd64566ed6cb83f9934d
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
  - path: history/records/circular_colony/2026-09-11T115241Z-codex-af631d.yaml
    sha256: 9fe0dd5166247408a5292fa714abc39ef664487553f8dd15badc918f6a5b2f4d
    role: context
  - path: history/records/colony_shape/2026-09-11T113523Z-codex-521b15.yaml
    sha256: 372ca151a5932b9503364e308000a2bd0423dc0df03b0b26330eb59df74bbcb2
    role: context
  - path: history/records/filamentous_colony/2026-09-11T123250Z-codex-1fbd32.yaml
    sha256: 9cbc5d24d7cae9e7537bb0809a8198e9b66d343060fd49b06cfd725c8fd626e4
    role: context
  - path: history/records/filamentous_colony/2026-12-14T003222Z-codex-03a833.yaml
    sha256: 939a3bc6434840c6253fa5d5156a85b60e85161088f24cc70b837053b26563a2
    role: context
  - path: history/records/fried_egg_shaped_colony/2026-09-11T134136Z-codex-013112.yaml
    sha256: c726fdcae21a4d0dc2426a2a53a5f29f5ce889b24005ece5930c734d985f1dcb
    role: context
  - path: history/records/irregular_colony/2026-09-11T121238Z-codex-2b674d.yaml
    sha256: 71fc8d26713bc5d6e6b5a4f4934f6f0ff6711e1d56df3a0573c01386f9863d93
    role: context
  - path: history/records/punctiform_colony/2026-09-11T131939Z-codex-04a7a3.yaml
    sha256: a03a313b0dd091055cc8e87d28345b9632aa113ccc6570ed72098feefda0c71d
    role: context
  - path: history/records/rhizoid_colony/2026-09-11T124801Z-codex-6fa972.yaml
    sha256: e729c6f13e4fb5cfed534e6b47f393f2c0b9fde219a62cc267594bbefff2fe05
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: pages/category/other.html
    sha256: 50df9f451488733ad0b368803e957700955a50939285428ef48d53c72311358e
    role: context
  - path: pages/data/traits.json
    sha256: d858d77b7b0e68989fceaaf71ac19cc76f7aa917bba9823239cc276d8c706411
    role: context
  - path: pages/traits/other/circular_colony.html
    sha256: 21398a189cd84ad338db9d4bf2e03247e8f86216404621518761d3db540fd227
    role: context
  - path: pages/traits/other/colony_shape.html
    sha256: 57689b1cc4cfb326c4692a0c780aef0460f37fb5bbf8758f297d9f5e4bfad95e
    role: context
  - path: pages/traits/other/filamentous_colony.html
    sha256: a949abb60e543e12b293eedaf562dea9ba03d157e80fbb7e999ffee187a62fd5
    role: context
  - path: pages/traits/other/fried_egg_shaped_colony.html
    sha256: 38125fba4c80b768f5dcd9f5292a16c78004d4bf95f7e77b0b6200fb303edcb0
    role: context
  - path: pages/traits/other/irregular_colony.html
    sha256: 42bf574d5e5bfe78af7b7310611915c264cb87e57029e0dadc517331f9e78a69
    role: context
  - path: pages/traits/other/punctiform_colony.html
    sha256: 21b619d8a5b2242af8282cad6d7056e2139e509ff5ccceb66796dea7eddff035
    role: context
  - path: pages/traits/other/rhizoid_colony.html
    sha256: 5c7485d262b541a1cea5ab67722b8c5adf9a0c56d4898693105ffac4dd1f0560
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: a89ad91bcafd224704bd57c22844a10ba52f155a4893b6d132a194a71440c1fb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f5b27a69eaf1e1d902d60552c282780d0c24cc502724a986b321462989929b30
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 7f283d8673e7329542ccad14d16884e983ab30d1ccbab56ecd859ad2a71f2955
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: ba94eadba153de2bde2256dc02b253b6e858f9842dc5d0f2000b0ff809e1e2ef
    role: context
  - path: research/colony_morphology-causal-research-2026-12-13.md
    sha256: 5e316556fcbdeb5cca9f131b184e21bcf6037ce937463abcc2fa84991a3b04f0
    role: context
  - path: research/colony_morphology-causal-sources-2026-12-13.json
    sha256: 4979ba766909cb007f1ce89a8cb150d245f1f8a6cbf6dca0dfb86ac72e43b984
    role: context
  - path: research/filamentous_colony-causal-research-2026-12-13.md
    sha256: ada1cf0042eca13092ed53250101fb79b7ab14cb0bcce0dd1c4365b98bd44af9
    role: context
  - path: research/filamentous_colony-causal-sources-2026-12-13.json
    sha256: d14f599e796748ade4ec01f7a042f75af153e81223ecfac95bc40e7ef8588e1e
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.md
    sha256: 7bc09d2c87e476d1cf8312bc7a3177ca4c068d67ba47da8187c7ff5f3331fe04
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.md
    sha256: c0d7d7787799fbceb01930a06da8129fa76f39b4523fa1f9c37df118c0b59125
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.md
    sha256: 1bca6c916cdb834c06897f0a6f238ce474044d3f53f9eeb35586bff9ef3fc9fb
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.md
    sha256: 9ed985f0655c94b67fe6919fd69077780a5249b2071ba318babb97fec6a02453
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.md
    sha256: 420c3ede9207d88e079dd290d584b29dd0de4efc4bbb2cc2f2820d8b15e25a6a
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.md
    sha256: d3adc7fec4a388fca1050e758306b7713d4c5d3bf030026e91e6aab438429b9c
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.md
    sha256: ae3f4783291eba4365eb234b69d53b6309edafe2583b4d2f8b66bb0c5d0bfe71
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.md
    sha256: 78e788325c2b0dc04f08343c9bdcc0137bb78a74e75d2925da39cd785ed3b313
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.md
    sha256: f0d48b5b6d3b13ac39c414bd3ed61a880becae673c54d1cabd30e19fa10bdc89
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.md
    sha256: 3e8d2f374e8ccbfc4e13a94514cd19ee70dbe36cb93cebaa3ceeda7caa9d2f1a
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.md
    sha256: 37372cacaada216660651d459142099eb530e9c3229f9043ddd3992f24236cb8
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: reviews/structured/20261213T232111Z-colony-morphology-bsla-assembly/review.md
    sha256: e7f50db2161a0567527d84bfca73d62a420ec84da1a796b1e99ff5fb52530fa6
    role: context
  - path: reviews/structured/20261213T232111Z-colony-morphology-bsla-assembly/review.yaml
    sha256: 8d64bc75d387501f8243a1f3aa9a1edea67e05faa3b76a80d1b8df658e1d15c1
    role: context
  - path: reviews/structured/20261214T005759Z-filamentous-colony-flo11/review.md
    sha256: 3de252c37d1fe0756c0dd2421f926dc94b014cf5ea7a6a6f9c37e46ab1304533
    role: context
  - path: reviews/structured/20261214T005759Z-filamentous-colony-flo11/review.yaml
    sha256: 1b3966004e3200b44dc9b9c589fd0ab06d6b05b51a85cbce628ee9f332393f00
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/enrich_circular_colony_trait.py
    sha256: ea6e6b15f5841c2087a0be49bbe713fec6082fb8222c70aea45ed1eb9cf519d0
    role: context
  - path: scripts/enrich_colony_morphology_trait.py
    sha256: bbbf0ca9574fcf371f4f64638ab24fe4607dd08faa2ca02cb116f708591c91b5
    role: context
  - path: scripts/enrich_colony_shape_trait.py
    sha256: 41912b3db1ff702820e4e6ccd329d2ca6de1b9eb16e585a22ff734ce9d14022c
    role: context
  - path: scripts/enrich_filamentous_colony_trait.py
    sha256: 8cb4866592a5dba21a61046768bcd6057a297a02a815409e255b8069393f7869
    role: context
  - path: scripts/enrich_fried_egg_shaped_colony_trait.py
    sha256: 843898591484730a74f45355c625f2cb91e680d283f3b3474f7e3e80ab15f79d
    role: context
  - path: scripts/enrich_irregular_colony_trait.py
    sha256: d7df8dc56229553233429c43e1c53edd2cf72158566a98c7babef123d1e427f2
    role: context
  - path: scripts/enrich_punctiform_colony_trait.py
    sha256: 9f91b74df67282df3a68030cda4d3d84eafcd916023e7fd0b8958d2fa34a9731
    role: context
  - path: scripts/enrich_rhizoid_colony_trait.py
    sha256: 73de513bc82730388cb1730c80443f78ce43f18b1bfe395b36732e6d837f7bca
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/validate_strict.py
    sha256: 00bd7c623c1beb6533937b2ef0fb49df214373aba4a352dbbef68c2f5e3a1207
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
scope:
  description: The colony-shape parent and every direct child in the inspected corpus.
  selection: METPO:1007063 or an explicit parent_traits link to that identifier. The
    same six children occur in the committed ontology.
  coverage: full
  population_size: 7
  reviewed_target_ids:
  - METPO:1007063
  - METPO:1007064
  - METPO:1007065
  - METPO:1007066
  - METPO:1007067
  - METPO:1007068
  - METPO:1007069
  exclusions:
  - target: METPO:1007062
    reason: Broader morphology ancestor included for context only.
  - target: rosette_cell_arrangement
    reason: Its discussion contrasts microscopic cell arrangement with colony outline.
      It is not a child of colony shape.
targets:
- kind: maintained
  path: data/traits/other/colony_shape.yaml
  target_id: METPO:1007063
  label: colony shape
  ownership_note: Check colony-outline membership and interpretation of causal evidence.
    A dimensional measurement does not automatically establish a categorical phenotype.
- kind: maintained
  path: data/traits/other/circular_colony.yaml
  target_id: METPO:1007064
  label: circular colony
  ownership_note: Check colony-outline membership and interpretation of causal evidence.
    A dimensional measurement does not automatically establish a categorical phenotype.
- kind: maintained
  path: data/traits/other/irregular_colony.yaml
  target_id: METPO:1007065
  label: irregular colony
  ownership_note: Check colony-outline membership and interpretation of causal evidence.
    A dimensional measurement does not automatically establish a categorical phenotype.
- kind: maintained
  path: data/traits/other/filamentous_colony.yaml
  target_id: METPO:1007066
  label: filamentous colony
  ownership_note: Check colony-outline membership and interpretation of causal evidence.
    A dimensional measurement does not automatically establish a categorical phenotype.
- kind: maintained
  path: data/traits/other/punctiform_colony.yaml
  target_id: METPO:1007067
  label: punctiform colony
  ownership_note: Check colony-outline membership and interpretation of causal evidence.
    A dimensional measurement does not automatically establish a categorical phenotype.
- kind: maintained
  path: data/traits/other/rhizoid_colony.yaml
  target_id: METPO:1007068
  label: rhizoid colony
  ownership_note: Check colony-outline membership and interpretation of causal evidence.
    A dimensional measurement does not automatically establish a categorical phenotype.
- kind: maintained
  path: data/traits/other/fried_egg_shaped_colony.yaml
  target_id: METPO:1007069
  label: fried-egg-shaped colony
  ownership_note: Check colony-outline membership and interpretation of causal evidence.
    A dimensional measurement does not automatically establish a categorical phenotype.
checks:
- check_id: linkml-3
  name: Validate colony shape
  status: passed
  required: true
  summary: LinkML accepted the complete maintained record.
  target_ids:
  - METPO:1007063
  command: just validate data/traits/other/colony_shape.yaml
  exit_code: 0
- check_id: linkml-4
  name: Validate circular colony
  status: passed
  required: true
  summary: LinkML accepted the complete maintained record.
  target_ids:
  - METPO:1007064
  command: just validate data/traits/other/circular_colony.yaml
  exit_code: 0
- check_id: linkml-5
  name: Validate irregular colony
  status: passed
  required: true
  summary: LinkML accepted the complete maintained record.
  target_ids:
  - METPO:1007065
  command: just validate data/traits/other/irregular_colony.yaml
  exit_code: 0
- check_id: linkml-6
  name: Validate filamentous colony
  status: passed
  required: true
  summary: LinkML accepted the complete maintained record.
  target_ids:
  - METPO:1007066
  command: just validate data/traits/other/filamentous_colony.yaml
  exit_code: 0
- check_id: linkml-7
  name: Validate punctiform colony
  status: passed
  required: true
  summary: LinkML accepted the complete maintained record.
  target_ids:
  - METPO:1007067
  command: just validate data/traits/other/punctiform_colony.yaml
  exit_code: 0
- check_id: linkml-8
  name: Validate rhizoid colony
  status: passed
  required: true
  summary: LinkML accepted the complete maintained record.
  target_ids:
  - METPO:1007068
  command: just validate data/traits/other/rhizoid_colony.yaml
  exit_code: 0
- check_id: linkml-9
  name: Validate fried-egg-shaped colony
  status: passed
  required: true
  summary: LinkML accepted the complete maintained record.
  target_ids:
  - METPO:1007069
  command: just validate data/traits/other/fried_egg_shaped_colony.yaml
  exit_code: 0
- check_id: history
  name: Validate repository history
  status: passed
  required: true
  summary: All 1,578 history records passed the repository-wide link and schema checks.
  target_ids:
  - METPO:1007063
  - METPO:1007064
  - METPO:1007065
  - METPO:1007066
  - METPO:1007067
  - METPO:1007068
  - METPO:1007069
  command: just validate-history
  exit_code: 0
- check_id: membership
  name: Check category and generated views
  status: passed
  required: true
  summary: Verified all six direct children, labels, definitions, exact synonyms,
    parents, record values in the search index, HTML identities, ten original and
    library object hashes and their acquisition-record hashes. Rechecked the shared
    ASM and Kandi excerpts.
  target_ids:
  - METPO:1007063
  - METPO:1007064
  - METPO:1007065
  - METPO:1007066
  - METPO:1007067
  - METPO:1007068
  - METPO:1007069
  command: uv run --offline python .temp/causal-20261210/verify_outline_membership_v1.py
    --apply
  exit_code: 0
- check_id: committed
  name: Check immutable inputs
  status: passed
  required: true
  summary: Compared each frozen repository input with its committed blob. External
    evidence is identified separately by source and hash.
  target_ids:
  - METPO:1007063
  - METPO:1007064
  - METPO:1007065
  - METPO:1007066
  - METPO:1007067
  - METPO:1007068
  - METPO:1007069
  command: uv run --offline python .temp/causal-20261210/check_coutline_cohort_v1.py
    inspect --apply
  exit_code: 0
- check_id: qc
  name: Strict corpus validation and derived report checks
  status: passed
  required: true
  summary: Repository-wide checks passed at the inspected revision. The graph, snippet
    and ontology checks are structural diagnostics. They do not judge scientific support.
  target_ids:
  - METPO:1007063
  - METPO:1007064
  - METPO:1007065
  - METPO:1007066
  - METPO:1007067
  - METPO:1007068
  - METPO:1007069
  command: just qc
  exit_code: 0
evidence:
- evidence_id: metpo
  kind: authority
  reference: data/raw/metpo.owl
  locator: Classes METPO:1007062 through METPO:1007069, labels, superclass links,
    definitions and exact synonyms
  summary: The tracked ontology places all six children under colony shape. The diameter
    and center-to-rim criteria already occur in the upstream definitions.
  support: supports
  accessed_at: '2026-12-16T02:56:31.495592Z'
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: population
  kind: search
  reference: data/traits, research, scripts and reviews/structured
  locator: Initial ignored-file-inclusive filesystem search and full parent reconciliation
  summary: Among 1,130 trait files, seven met the explicit membership rule. The other
    literal reference in the rosette record explains a distinction between cells and
    colonies. It is not a parent link.
  support: supports
  accessed_at: '2026-12-16T02:36:23.479351Z'
  search_scope: rg --no-ignore --hidden included ignored and hidden files. Searched
    direct parent and identifier, colony form, outline, morphology, margin, size and
    surface variants, circular, irregular, rhizoid, filamentous, punctiform, pinpoint,
    dendritic and fried-egg terms. Read all seven members. Reviewed the neighboring
    morphology record as context and checked enrichment script ownership.
- evidence_id: search-projection
  kind: record_content
  reference: pages/data/traits.json
  locator: All seven identifier-indexed objects
  summary: Every maintained field appeared with its source value. The individual rendered
    pages also carry the expected identifiers and labels. Regeneration belongs to
    the maintained page builder.
  support: supports
  accessed_at: '2026-12-16T02:56:31.495592Z'
  snapshot_sha256: d858d77b7b0e68989fceaaf71ac19cc76f7aa917bba9823239cc276d8c706411
- evidence_id: asm
  kind: authority
  reference: https://asm.org/asm/media/protocol-images/colony-morphology-protocol.pdf
  locator: ASM Colony Morphology Protocol, pp. 2–4, Figure 1 and circular example
  summary: Form, margin and elevation occupy separate rows. The form row includes
    punctiform as well as circular, filamentous, irregular and rhizoid. Filamentous
    is also used for a margin. Only the visible labels were used. The protocol supplies
    descriptive vocabulary.
  support: supports
  accessed_at: '2026-12-16T02:49:55.782752Z'
  snapshot_sha256: 5b2bd9dbcd446864128534d8e59e13ce8d6f7667b3fdebeac6dc8df17609a0d9
- evidence_id: omp
  kind: authority
  reference: https://raw.githubusercontent.com/microbialphenotypes/OMP-ontology/master/omp.obo
  locator: OMP:0000103, OMP:0000166, OMP:0000167, OMP:0000088, OMP:0000168 and OMP:0000240
  summary: This release describes thin individual projections for filamentous, branching
    projections for rhizoid, and a diameter below one millimeter for punctiform. Its
    irregular definition includes size language and differs from the local exclusions.
  support: supports
  accessed_at: '2026-12-16T02:49:55.782752Z'
  snapshot_sha256: d31f1a993c392ef038278b1f3ed98689d32e0c7b67db8591a238e7a927997061
- evidence_id: kandi
  kind: primary_source
  reference: doi:10.7759/cureus.374
  locator: Introduction, list of size and shape descriptors
  summary: The introduction distinguishes size from shape. Its pinpoint bin includes
    1 mm. The study itself concerns a different colony appearance. It does not experimentally
    explain any of the listed outlines.
  support: partial
  accessed_at: '2026-12-16T02:49:55.782752Z'
  snapshot_sha256: a81ac6906cd29267a9d246fe14ca0cbcb5a77b6fe490d63ecee8d3172f30832a
- evidence_id: lo
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/78ea/25236/37b753f2cbc6/mk0180513002.jpg
  locator: Lo and Dranginis, DOI 10.1091/mbc.9.1.161, Figure 2A–D
  summary: Peripheral cell chains are visible in panels A and B. Panels C and D show
    compact outlines. The micrographs alone do not supply a universal shape classifier.
  support: supports
  accessed_at: '2026-12-16T02:49:55.782752Z'
  snapshot_sha256: 6a1ebba9b1da492bc94b3e00f53890653c074412cfa7e386304fcb00f9ad602a
- evidence_id: fichtner
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0100/2780560/4a18b2a85460/mmi0066-1276-f1.jpg
  locator: Fichtner et al., DOI 10.1111/j.1365-2958.2007.06014.x, Figure 1B
  summary: The FLO8-restored diploid comparison shows a fringe with functional FLO11
    and a compact boundary with FLO11 deleted. The plate washing panels address a
    separate question.
  support: supports
  accessed_at: '2026-12-16T02:49:55.782752Z'
  snapshot_sha256: 7f102e07e8f3ed46935c657bb5da4131230951a5e1c75ef220435f32320e009b
- evidence_id: protein
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P08640.json
  locator: UniProtKB P08640, organism, gene and native entry version
  summary: The S288c FLO11 reference is pertinent to the BY-series comparison. It
    does not authenticate the sequence of the Sigma1278b strains.
  support: context_only
  accessed_at: '2026-12-16T02:49:55.782752Z'
  snapshot_sha256: 110f49eb32deee5eb70b6107609d471ea1200adb3153e7351c02c23d42322730
- evidence_id: domain
  kind: database
  reference: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR018789/
  locator: InterPro IPR018789, entry type
  summary: The inspected domain is narrower than the Flo11 protein in the filamentous-colony
    graph.
  support: context_only
  accessed_at: '2026-12-16T02:49:55.782752Z'
  snapshot_sha256: 63f8a3cb76b2e9b8127f6e1d6599c79d0c0e7c026964bf92c7b3f53d62fa4dc0
- evidence_id: chen
  kind: primary_source
  reference: doi:10.1371/journal.pcbi.1003979
  locator: PMID 25504059, Figure 1 legend, shape Results, strain and boundary analysis
    Methods, simulation and Discussion
  summary: Two measures found stronger departures from circularity in FLO11 colonies
    than in the otherwise isogenic deletion comparison. The model proposes surface
    confinement. It does not establish a biochemical intermediate or a categorical
    shape cutoff.
  support: partial
  accessed_at: '2026-12-16T02:48:43.867513Z'
  snapshot_sha256: d005ea3f22f8d126ed3970aaef7d61f2f8b2edc814125b5207659b073523716e
- evidence_id: outlines
  kind: primary_source
  reference: doi:10.1371/journal.pcbi.1003979
  locator: Original PDF, Figure 1A–D on p. 3, Figure 2 on p. 5 and Figure 3 on p.
    6
  summary: In the upper-left matched pair the FLO11 colony has a lobed outline without
    conspicuous root-like projections. The deletion colony appears rounder. Several
    other pairs look nearly round in both backgrounds. Figure 2 models expansion and
    Figure 3 examines surface folds. Neither replaces an image of an observed boundary.
  support: partial
  accessed_at: '2026-12-16T03:01:13.998540Z'
  snapshot_sha256: 2eb54a17d75f0a19f88e1ea1048a66a0db991441748c7bdda81704a938a8e569
- evidence_id: bacillus
  kind: primary_source
  reference: doi:10.1186/1471-2180-2-33
  locator: PMID 12429070, Morphotypes, Scanning electron microscopy, Figure 12 caption
    and Discussion
  summary: Di Franco and colleagues describe the SINett colony as round and compact
    despite its internal filaments. Their microscopy account describes bundles turning
    back toward the center. The causal locus remains unresolved. This reading covers
    the text and caption only.
  support: partial
  accessed_at: '2026-12-16T03:06:06.750857Z'
  snapshot_sha256: 1066c0f28ecdb5a47d1ce773a0ca56777905c4b1688259c73659c3e59b551cec
- evidence_id: boundary
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC4263361.1/pcbi.1003979.s005.pdf
  locator: Chen et al., S5 Figure, panels A and B, and corresponding article legend
  summary: Panel A illustrates radial profiles of lobed and smooth images. In the
    upper-left time series of panel B the FLO11 average rises above the deletion average.
    The separation varies across panels. Fluctuation measures variation along a contour
    and cannot resolve branching by itself.
  support: partial
  accessed_at: '2026-12-16T03:10:16.000221Z'
  snapshot_sha256: 4db67f56fbf899e0d16ad419d55a99991f9a888805d7e8fdee9db1486289283f
- evidence_id: bertin
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0068373
  locator: Publisher Results, description accompanying Figure 4A and the maintained
    first excerpt
  summary: The description supports an opaque center with a translucent rim. This
    specific passage supplies neither a height measurement nor causal evidence for
    an elevated center.
  support: partial
  accessed_at: '2026-12-16T02:49:55.782752Z'
assessments:
- assessment_id: membership
  area: identity
  target_ids:
  - METPO:1007063
  - METPO:1007064
  - METPO:1007065
  - METPO:1007066
  - METPO:1007067
  - METPO:1007068
  - METPO:1007069
  topic: Parent and direct children
  summary: The records mirror METPO. Round colony and fried-egg colony occur as exact
    synonyms on their respective records. The morphology ancestor is broader. Microscopic
    rosettes and pigment or margin descriptors do not expand this set.
  evidence_ids:
  - population
  - metpo
  - search-projection
  outcome: supported
- assessment_id: parent
  area: graph
  target_ids:
  - METPO:1007063
  topic: Macroscopic outline
  summary: The ASM criteria define the measured feature. The graphless parent can
    use a representative yeast route if restricted to observed outline changes. Area,
    surface patterns and simulated adhesion are separate variables.
  evidence_ids:
  - asm
  - chen
  - outlines
  - boundary
  outcome: concern
- assessment_id: round
  area: scope
  target_ids:
  - METPO:1007064
  topic: Round form
  summary: The ASM protocol distinguishes form from an entire margin. Di Franco describes
    internal filament bundles in a macroscopically round colony. Relative circularity
    or a compact colony in a micrograph does not establish a universal threshold.
    The upper-left comparison in Chen Figure 1A–B provides a round deletion example
    at the printed scale. A qualitative score remains a curator interpretation.
  evidence_ids:
  - asm
  - omp
  - chen
  - outlines
  - fichtner
  - bacillus
  outcome: concern
- assessment_id: irregular
  area: scope
  target_ids:
  - METPO:1007065
  topic: Irregular form
  summary: The local criterion excludes round and rhizoid forms. Boundary measurements
    identify non-circularity. The broad projections in the upper-left wild-type image
    of Chen Figure 1A are consistent with an irregular outline. No root-like branching
    is evident at that scale. Transfer to other conditions requires separate justification.
  evidence_ids:
  - metpo
  - omp
  - kandi
  - chen
  - outlines
  - boundary
  outcome: concern
- assessment_id: filaments
  area: graph
  target_ids:
  - METPO:1007066
  topic: Existing Flo11 graph
  summary: The two edges in filamentous_colony_flo11_contribution cover participation
    in pseudohyphal growth and its conditional expression at the colony periphery.
    The genotype comparison and accompanying micrographs support that interpretation
    with the current strain qualification. A wash assay or a domain assignment cannot
    replace it.
  evidence_ids:
  - lo
  - fichtner
  - protein
  - domain
  - omp
  outcome: supported
- assessment_id: branching
  area: representation
  target_ids:
  - METPO:1007068
  topic: Thin branching projections
  summary: The OMP distinction is at colony level. The round SINett comparison illustrates
    why microscopic filament bundles cannot establish an outward branching outline.
    Independent whole-colony observations are needed for a rhizoid mechanism.
  evidence_ids:
  - metpo
  - omp
  - lo
  - asm
  - bacillus
  outcome: concern
- assessment_id: diameter
  area: quantity
  target_ids:
  - METPO:1007067
  topic: Size criterion
  summary: METPO and OMP use a strict boundary below 1 mm. The Kandi introduction
    includes the boundary value. Size and form can be measured together, but neither
    a lower relative area nor the absence of a fringe supplies an absolute diameter.
  evidence_ids:
  - metpo
  - omp
  - kandi
  - asm
  outcome: concern
- assessment_id: contrast
  area: evidence
  target_ids:
  - METPO:1007069
  topic: Elevation and opacity
  summary: The local definition also calls for a raised center. The first excerpt
    supports optical contrast. A profile or other independent height observation would
    be needed to connect central elevation to its cause.
  evidence_ids:
  - metpo
  - bertin
  outcome: concern
boundary_decisions:
- action: retain
  target_ids:
  - METPO:1007063
  - METPO:1007064
  - METPO:1007065
  - METPO:1007066
  - METPO:1007067
  - METPO:1007068
  - METPO:1007069
  rationale: Retain the inherited identifiers and hierarchy. The shape states differ
    in their criteria, and shared sources do not make them synonymous.
  evidence_ids:
  - metpo
  - asm
  - omp
  - population
- action: split
  target_ids:
  - METPO:1007064
  - METPO:1007065
  - METPO:1007066
  - METPO:1007067
  - METPO:1007068
  - METPO:1007069
  rationale: Partition the evidence review by measured feature. This decision proposes
    separate lines of research and leaves the current ontology hierarchy unchanged.
  evidence_ids:
  - metpo
  - asm
  - omp
  - kandi
  - bertin
  proposed_groups:
  - label: Overall outline and projections
    target_ids:
    - METPO:1007064
    - METPO:1007065
    - METPO:1007066
    - METPO:1007068
  - label: Absolute colony diameter
    target_ids:
    - METPO:1007067
  - label: Central elevation and optical contrast
    target_ids:
    - METPO:1007069
- action: defer
  target_ids:
  - METPO:1007064
  - METPO:1007065
  - METPO:1007068
  rationale: Defer categorical assignments from yeast rim fluctuation alone. Use matched
    images to distinguish broad lobes from fine branching in each proposed example.
  evidence_ids:
  - chen
  - outlines
  - boundary
  - lo
  - asm
findings:
- finding_id: geometry
  issue_key: colony-shape-geometry
  category: graph
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Descriptive sources leave the geometry mechanism open
  description: The four records retain mechanism gaps. A matched yeast study supplies
    a lead for the parent. Relative circularity alone cannot resolve all three specific
    shapes. The bacterial microscopy comparison also separates filament organization
    from outline.
  target_ids:
  - METPO:1007063
  - METPO:1007064
  - METPO:1007065
  - METPO:1007068
  field_paths:
  - causal_graphs
  - discussions
  evidence_ids:
  - asm
  - omp
  - chen
  - outlines
  - boundary
  - kandi
  - bacillus
  rule_id: review-yaml-category
  normalization_reason: Bounded scientific follow-up. The maintained definitions and
    parent links match the ontology. No identity merge or broken reference is implied.
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/other/colony_shape.yaml
    role: Maintained TraitRecord
  - repository: culturebotai/TraitMech
    path: data/traits/other/circular_colony.yaml
    role: Maintained TraitRecord
  - repository: culturebotai/TraitMech
    path: data/traits/other/irregular_colony.yaml
    role: Maintained TraitRecord
  - repository: culturebotai/TraitMech
    path: data/traits/other/rhizoid_colony.yaml
    role: Maintained TraitRecord
- finding_id: cutoff
  issue_key: colony-shape-cutoff
  category: quantity
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Pinpoint thresholds differ at exactly one millimeter
  description: The note treats two close diameter conventions as matching without
    naming their different treatment of the boundary.
  target_ids:
  - METPO:1007067
  field_paths:
  - evidence[0].notes
  evidence_ids:
  - omp
  - kandi
  - metpo
  rule_id: review-yaml-category
  normalization_reason: Bounded scientific follow-up. The maintained definitions and
    parent links match the ontology. No identity merge or broken reference is implied.
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/other/punctiform_colony.yaml
    role: Maintained TraitRecord
- finding_id: profile
  issue_key: colony-shape-profile
  category: evidence
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: The optical description leaves height untested
  description: The source excerpt addresses opacity and translucency. It cannot support
    a causal mechanism of center elevation.
  target_ids:
  - METPO:1007069
  field_paths:
  - evidence[0]
  - causal_graphs
  evidence_ids:
  - metpo
  - bertin
  rule_id: review-yaml-category
  normalization_reason: Bounded scientific follow-up. The maintained definitions and
    parent links match the ontology. No identity merge or broken reference is implied.
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/other/fried_egg_shaped_colony.yaml
    role: Maintained TraitRecord
actions:
- action_id: follow-geometry
  description: Review the original outline figures and genetic comparisons in a separate
    graph curation pass. Evaluate each endpoint against its definition and keep simulated
    confinement qualified.
  finding_ids:
  - geometry
  target_ids:
  - METPO:1007063
  - METPO:1007064
  - METPO:1007065
  - METPO:1007068
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/other/colony_shape.yaml
    role: Maintained TraitRecord
  - repository: culturebotai/TraitMech
    path: data/traits/other/circular_colony.yaml
    role: Maintained TraitRecord
  - repository: culturebotai/TraitMech
    path: data/traits/other/irregular_colony.yaml
    role: Maintained TraitRecord
  - repository: culturebotai/TraitMech
    path: data/traits/other/rhizoid_colony.yaml
    role: Maintained TraitRecord
  generator: just gen-pages, just gen-priority-dashboard and just gen-discussions-data
    after source changes
  acceptance_checks:
  - Verify contextual genotype, imaging scale, contour geometry and assay readout
    for each proposed edge. Leave the endpoint open wherever the primary comparison
    fails to discriminate it.
  - Require source-specific exact excerpts and valid discussion anchors. For any edits
    use the guarded writer, both history layers, current graph and grounding reports,
    just validate-strict, just validate-history, just validate-products and just qc.
- action_id: follow-cutoff
  description: Qualify the source note and require a diameter with a stated observation
    time in any mechanism study.
  finding_ids:
  - cutoff
  target_ids:
  - METPO:1007067
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/other/punctiform_colony.yaml
    role: Maintained TraitRecord
  generator: just gen-pages, just gen-priority-dashboard and just gen-discussions-data
    after source changes
  acceptance_checks:
  - Preserve the strict OMP threshold and the inclusive Kandi convention separately.
    Never convert area rank alone to a pinpoint assignment.
  - Require source-specific exact excerpts and valid discussion anchors. For any edits
    use the guarded writer, both history layers, current graph and grounding reports,
    just validate-strict, just validate-history, just validate-products and just qc.
- action_id: follow-profile
  description: Seek independent profile and time-course observations in a suitable
    microbial system before proposing a height mechanism.
  finding_ids:
  - profile
  target_ids:
  - METPO:1007069
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/other/fried_egg_shaped_colony.yaml
    role: Maintained TraitRecord
  generator: just gen-pages, just gen-priority-dashboard and just gen-discussions-data
    after source changes
  acceptance_checks:
  - Demonstrate separate evidence for topography and opacity. Retain the open mechanism
    question if height remains unsupported.
  - Require source-specific exact excerpts and valid discussion anchors. For any edits
    use the guarded writer, both history layers, current graph and grounding reports,
    just validate-strict, just validate-history, just validate-products and just qc.
limitations:
- Membership review covers every selected record. The causal literature review is
  partial. The main yeast colony images and S5 boundary plots were inspected. The
  bacterial morphology comparison relies on descriptions and captions. The boundary
  review does not include resegmentation or raw replicate analysis.
- The tracked METPO release, historical OMP object and inspection of the Bertin description
  bound the terminology check. No independent MICRO release validation or exhaustive
  mapping search is claimed.
- The review uses original hashes for the inspected studies. Local acquisition receipts
  do not establish Drive publication. No new protein assignment, taxon authentication,
  expression-module claim or phenotype record edit was made.
notes:
- The seven maintained YAML files own future curation. Earlier enrichment scripts
  explain their initial citation choices. The checked generated outputs are projections.
```
