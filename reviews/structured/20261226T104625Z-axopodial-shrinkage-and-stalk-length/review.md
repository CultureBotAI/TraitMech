# What do the contraction film and force measurements establish?

- Review: 20261226T104625Z-axopodial-shrinkage-and-stalk-length
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T10:37:45Z
- Finished UTC: 2026-12-26T10:46:25Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The film identifies the onset of axopodial shrinkage in Actinocoryne. The curves measure stalk length. The separate force comparison in Echinosphaerium argues against passive tension alone. Neither observation identifies a force source in Raphidocystis.

## Scope And Provenance

Assess the structure being measured, the timing of the visible response and the evidence for a physical explanation.

Selection: A film archived for the broader cellular contraction record shows both the projections and the stalk. The child record had an open question about comparable measurements.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3786115b02f6545a8f32f24ff0eb20290aa89bf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000682 | data/traits/physiology/rapid_axopodial_contraction.yaml | maintained | rapid axopodial contraction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000682 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000682 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000682 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000682 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000682 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000682 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000682 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000682 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000682 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000682 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000682 | All 333 focused tests passed, including axopodial contraction, stalk and whole cell contraction, canonical examples and physical evidence checks. |
| history recheck | passed | True | traitmech:000682 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000682 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000682 | The structural canonical example audit passed with ontology lookups disabled. The candidate check independently compared the species label to the local UniProt Taxonomy entry. |
| candidate | passed | True | traitmech:000682 | All six passages matched the archived abstracts and figure or Results text. The candidate also passed graph, discussion, snippet, taxon and round trip checks. |
| product comparison | passed | True | traitmech:000682 | Only the target changed in the index of 1,130 records. The citation report identifies five distinct papers for six excerpts. The regenerated page includes the observations and the revised question. Graph reports remain unchanged. |
| qc | passed | True | traitmech:000682 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000682 | The 103 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which structure changes in the first illustrated response?

identity: supported. Targets: traitmech:000682.

Panel a of Figure 1 distinguishes radiating axopodia around the head from a single stalk below it. Panel d identifies the onset of shrinkage of these projections. The following arrowheads point to stalk folds. The observations establish the two visible changes without ordering their internal causes.

### Does the reported half-time describe an individual axopodium?

evidence: supported. Targets: traitmech:000682.

The film caption gives 0.6 ms between illustrated frames. The authors measured the specimen from head to base and recorded transmittance over the head and stalk. Figures 3 and 4 label the ordinate as stalk length. The mean half-time of 4 ms cannot be assigned to a particular axopodium from those measurements.

### What does the measured force rule out?

evidence: supported. Targets: traitmech:000682.

Suzaki and colleagues report a rapid force about a hundred times their estimate of passive tension in Echinosphaerium. The estimate relies on slow retraction as the comparison. Within that interpretation passive tension alone falls short. This result leaves other contributions open and does not establish the magnitude of force in Actinocoryne.

### Which observation supports the species example?

grounding: supported. Targets: traitmech:000682.

The pond isolate is the species named Raphidiophrys contractilis in the original description and listed under Raphidocystis contractilis in UniProt Taxonomy. Its feeding response supplies the example. The later stimulation study gives a different context. Actinocoryne contractilis is a separate organism despite the shared epithet.

### Does the evidence support a common mechanism?

scope: supported. Targets: traitmech:000682.

A comparison of tubulin distribution in extended and contracted cells, a calcium requirement and concurrent changes to contractile tubules in another genus concern different parts of the response. Combining them into a single pathway would erase the species and measurement boundaries.

### What links a local physical change to shortening of the entire projection?

graph: concern. Targets: traitmech:000682.

The sections illustrate changes in the supporting arrays. Intermediate images include a slowed response. Figure 11 models the stalk. The proposed release of tension remains an interpretation. The new film and force evidence constrain the alternatives without identifying the driver in the exemplar.

## Findings

### shortening-force: The force responsible for shortening a single axopodium remains unresolved

major / open / confirmed; issue key: axopodial-contraction-source-of-force.

The film establishes when shortening becomes visible. The stalk traces cannot establish how an individual axopodium shortens. The force comparison limits one proposed explanation in a different organism.

## Recommended Actions And Acceptance Checks

### check-local-driver

Check whether a primary observation in the exemplar connects a local source of force to shortening of the projection.

- Verify the same projection landmarks and time scale for any rates being compared. Keep subsequent regrowth and slow retraction distinct.
- Require causal evidence for the proposed physical driver in the observed organism. A molecular interpretation also requires a verified protein and functional evidence for its role.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| febvre1992pdf | doi:10.1083/jcb.118.3.585; https://pdfs.semanticscholar.org/20fc/996490bf001a841702e28a552eee5f6e50e7.pdf — Febvre-Chevalier and Febvre (1992), pp. 586–590 and 592–594. Figure 1, recording methods, Results, Figures 2–8, 10 and 11, Discussion. | supports | Figure 1d shows shrinkage of the axopodia. The folds indicated in panels e and f are in the stalk. Figures 3 and 4 plot stalk length. The head and stalk define the optical measurement. Fixed material shows microtubule fragments after contraction. The authors interpret images from slowed contraction to propose a sequence for the rapid event. They leave tension release as a possibility. |
| actinocorynemed | doi:10.1083/jcb.118.3.585; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1639845%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Europe PMC abstract, PMID 1639845, opening description and kinetics. | context_only | Microtubule rods stiffen both sets of structures in Actinocoryne contractilis. The full article distinguishes them in the film. The abstract and PDF describe the same study. |
| force23195 | doi:10.1016/s0932-4739(11)80007-6; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23195343%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Suzaki et al. (1992), Europe PMC abstract, PMID 23195343, force estimates and concluding interpretation. | supports | In Echinosphaerium the force during rapid contraction exceeds the estimate for tension during slow retraction by about two orders of magnitude. This comparison constrains the proposed force source in that organism. |
| kin95cross | doi:10.1111/j.1550-7408.1995.tb01581.x; https://api.crossref.org/works/10.1111/j.1550-7408.1995.tb01581.x — Kinoshita et al. (1995), Crossref abstract, original description. | supports | The brackish pond isolate in Hiroshima shortens axopodia during feeding at about 1 mm/s. |
| tax2792838 | source:uniprot:taxonomy-2792838-json; https://rest.uniprot.org/taxonomy/2792838.json — UniProt Taxonomy entry 2792838, species name, synonyms and authority. | supports | The older Raphidiophrys contractilis is listed under Raphidocystis contractilis. The name does not establish continuity of experimental stocks. |
| khanmed | doi:10.2108/zsj.20.1367; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=14624035&amp;retmode=xml — Khan et al. (2003), PubMed XML abstract, PMID 14624035. | supports | Contraction after stimulation exceeded 3 mm/s. The slower initial regrowth and the calcium dependence apply to this study. |
| tubpdf | doi:10.4467/16890027ap.20.001.12157; https://ousar.lib.okayama-u.ac.jp/files/public/6/61446/20210311095453968833/fulltext.pdf — Ikeda et al. (2020), Figures 1 and 6–8. | context_only | The tubulin distribution changes between extended and contracted cells of Raphidocystis contractilis. The diagram proposing multiple breaks is a model. |
| actinophrys | doi:10.1111/j.1550-7408.2001.tb00187.x; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11596916%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Kinoshita et al. (2001), Europe PMC abstract, PMID 11596916. | context_only | Contractile tubules shorten and become granular during food uptake in Actinophrys sol. The observation alone cannot establish what supplies the force. |

## Limits And Additional Notes

- The published panels and traces were inspected locally. Original recordings and individual axopodium length series were unavailable in these materials.
- The force comparison comes from the scientific abstract. It tests passive tension as an explanation in Echinosphaerium only.
- The physical driver remains unresolved. The evidence does not tie a verified protein to force generation in the exemplar.
- Five archived receipts record pending publication. Three registrations remain unverified. Local catalogue searches returned no matches for the selected identifiers. No external availability was checked.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T104625Z-axopodial-shrinkage-and-stalk-length
kind: record
repository: CultureBotAI/TraitMech
title: What do the contraction film and force measurements establish?
started_at: '2026-12-26T10:37:45Z'
finished_at: '2026-12-26T10:46:25Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the published images with the captions
    and graph axes, checked the abstract reporting the force comparison and verified
    each retained excerpt against a local source.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The film identifies the onset of axopodial shrinkage in Actinocoryne. The
  curves measure stalk length. The separate force comparison in Echinosphaerium argues
  against passive tension alone. Neither observation identifies a force source in
  Raphidocystis.
scope:
  description: Assess the structure being measured, the timing of the visible response
    and the evidence for a physical explanation.
  selection: A film archived for the broader cellular contraction record shows both
    the projections and the stalk. The child record had an open question about comparable
    measurements.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000682
  exclusions:
  - target: Individual axopodium trajectories
    reason: The published panels do not supply a calibrated length series for an individual
      projection.
  - target: Full force paper and original force recordings
    reason: The evidence checked for Echinosphaerium is the scientific abstract.
source:
  git_revision: b3786115b02f6545a8f32f24ff0eb20290aa89bf
  state: git_commit
  inputs:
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
  - path: README.md
    sha256: 79dafd0107651898e038b7438bdf7c440935bb150ee56e9293a0074182f44575
    role: context
  - path: app/discussions/data.js
    sha256: 85d78c2f6bd04d94219b101c64dd8a99e0c430826dccbf862dfc479680914f50
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/id_label_targets.yaml
    sha256: 57cef8b4d2d56d13abe6d3328d7e45096ab699c53662f48280f297f335f5dd79
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: a2e6c31765f8fffb5a0992d5878de99b4550e76046e01d8e1011f46762145393
    role: context
  - path: conf/pathwaymech_index.json
    sha256: 83e698f179caa0ca058989326d58eda780ea70269990ae5fc91fd2c285cef5b6
    role: context
  - path: conf/pathwaymech_pin.yaml
    sha256: 5a8f6487d9b8e23d881d112cbe58b3c548133f9ca7c9fc80761793860204eb9c
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: conf/record_review.yaml
    sha256: 5adc6244761fb2baf8a059d81f23b0c9b32a33f9426ab84094234c3ec417269d
    role: context
  - path: dashboard/index.html
    sha256: 86a1a47600dc6f9b6e22f472c932429442c6f0aaf6a3fd1c364ed10f24c50ecc
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: c1c20a84087a4a2a011a538a0ff5ba870d4a1db2915420a0c83e5fc7a6cbe4b8
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: f05e6d39f7a8e7cf0922d0065a9ab82c642ad36f6a8f5bd6608a52da103ad289
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 2e244aa6faa6bce230579bfafc3a206887fe5f7e5b361f142666103b8ff63844
    role: target
  - path: data/traits/physiology/stalk_contraction.yaml
    sha256: abdb5e4362d1a3b26c0fd27d1afe8bb7547635cf7d985b24f22958f7a74944e2
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: d9c04a9a7b0de990d6cc71fae65206a19758968082201246bcd5dbf6c388383e
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-10-08T145708Z-codex-2f9679.yaml
    sha256: 3888a98801b3ad44dc19ef29445f8d433af27a82fcf16d1e7470f19d131c031d
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-10-14T223943Z-codex-966313.yaml
    sha256: 410b41709cf405543a4acd60c075e0c4e5ad9c51546474f50bead509a6de01f6
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T084148Z-codex-71a579.yaml
    sha256: 5fd83215a683cf769b05bef93d9030ede0a212c9c247b8d693bb0ca34c043038
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T104109Z-codex-0a46c7.yaml
    sha256: 3bed6a9877f00875f0aede249396406c2ba22e1aa1db7ac5789c3c89d33b8a30
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 1a14caa033f28e671b95dc46709fb11a6d533373cc48859867e9c1116e01b66f
    role: context
  - path: pages/category/ecology.html
    sha256: 1639174d9e6563235a7d85276893eec73abf18207694d6ac25ee3899d7a49156
    role: context
  - path: pages/category/environment.html
    sha256: d0485f57493bae9192a9481ee3c90999fa4648a6954ca29c155335b40f5499b0
    role: context
  - path: pages/category/genomics.html
    sha256: 8e72041caab9152a5c177abc0dcbf6f7cc041b1936fabb64290d9c0d91ed0974
    role: context
  - path: pages/category/metabolism.html
    sha256: ed85171d5a5eb374410a78eb9ed5431c14ebf2d1790d985a6e1da38f9a5aa94b
    role: context
  - path: pages/category/morphology.html
    sha256: 58abfedeb5df004f3604355eac9028b6e0997b5e18a4118115df43d6679f5236
    role: context
  - path: pages/category/observation.html
    sha256: 148a8ca0c87660cb45cd3fd53a1aaa6637e1054369c42adbe0df7b260b9287f5
    role: context
  - path: pages/category/other.html
    sha256: 9e114e93f355f065e9c352f076af31b4a8afb54d64fbdd86c856f04ed5ba5c5d
    role: context
  - path: pages/category/physiology.html
    sha256: bd6814c5c32c56abf680f48a27d62e29cc061621ed57d53136ed42bcb2efeafd
    role: context
  - path: pages/category/quantitative_property.html
    sha256: f1c88fa0bea316825e7b414034ecba3dd8a91014e99db017e5af5bf174374281
    role: context
  - path: pages/category/upper.html
    sha256: eceedc6f30c0198a3a28ea1d19e2c63976bda7f09700a804eaf32f567105b49e
    role: context
  - path: pages/data/traits.json
    sha256: 32c4111cb1357c67bd09d8764ed5dca140334b6aa6eac377f2cb0c23103c5c62
    role: context
  - path: pages/graph.html
    sha256: 53a0257c08ee05c17ada2f5b0516e1dc56a900f3072ecc7d2906f0e3420ff1b0
    role: context
  - path: pages/index.html
    sha256: 825f8cc91345b3841f43bcc2065da7057b2b4ce7c53a7eed0e72c6a60239c581
    role: context
  - path: pages/map.html
    sha256: 8fe92e6be95ad123fc32e478a2e43ed6660ff7b124d505a220011cbc8fafd74c
    role: context
  - path: pages/sequence-map.html
    sha256: bfbc8d77c372bc66f5fc226cdc7cafe1c88fb18c231c92addc51ebe4869dce55
    role: context
  - path: pages/traits/physiology/rapid_axopodial_contraction.html
    sha256: d2a283b447ed61f59512acca65b321d3a8bf22d32d9ab95707a7da7b83c42223
    role: context
  - path: pages/umap.html
    sha256: c77685c8e2dd2ac85458cf619ece1f75e9fb5473d62c4c3e817876750b9f012d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9ea04c57626cd92f49276ddfa412e482695bc5452c7f2d4ed1c016d0b992e363
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8a2a4abc954f0b25a976ed31661ef9540bb2c444ea3b517c42d2117fd52d9812
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 96e55d8bbfb9041a9349e164d12437c4c92ff63c84ae72def473e6aa938cd5e4
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: d14001794d48224e82c504dd695f93203dc4ba186da115ae283c3ef0844869fa
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7d1bd809142687eb6711074a167b0d036fb5362393e92c8ca6b412edddce91fb
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-15.md
    sha256: ae55dcf3877cd6d23eed8474de7183455844379e69406a7c0e5eabcea1b76704
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-15.json
    sha256: af8059975937e9ef53d826f593ab9877dc58fd74d1714f5bfdf8d8b453d6c892
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-26.json
    sha256: 6e4dd24fad515fb6d6a2ae04f706097f1353928665c104125bdfae3fa7641a1b
    role: context
  - path: research/rapid_axopodial_contraction-example-research-2026-12-26.md
    sha256: 8711b96b184f1788154ead406f31ec3b12bc6c69cfdff3642e4f1b00ba270165
    role: context
  - path: research/rapid_axopodial_contraction-example-sources-2026-12-26.json
    sha256: 40ad4f51f32d8a445bc1019d23ed349df2c419623bd62cb54da45f690b0c60a3
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.json
    sha256: 1492eba197d53f7b857ff473e9a4cfdcab596c9d11aced9cd7d901a0daafcc78
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.md
    sha256: 7b81947e1f2be2ea20d31021b18407d961b986fd75a07c2438f0a5cc412e0992
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.json
    sha256: b4d4b7614389e269de003435ca97c35056900c1fef1705a69e9550b6a8ff905d
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.md
    sha256: 680852a11b0ae80d5c9df89cb22b22ad5d5384f39429e49a23cb3d72dbee4fdd
    role: context
  - path: research/rapid_axopodial_contraction-timing-research-2026-12-26.md
    sha256: 2f9f32abd9c69967e85dd1095451e906fe398b53de63c0c9a5ee8d4fb5247d17
    role: context
  - path: research/rapid_axopodial_contraction-timing-sources-2026-12-26.json
    sha256: f899f6222111d04500593b37ba9c64d18f64086426f7370088d51cdc719a0d4f
    role: context
  - path: reviews/structured/20261226T084933Z-raphidocystis-feeding-response/review.md
    sha256: 6af6e8099054f81b6424e64745b61917c27fa2bb392cf4e713b17f8bf72e744d
    role: context
  - path: reviews/structured/20261226T084933Z-raphidocystis-feeding-response/review.yaml
    sha256: d3a232325ea2e5742ff0abae92fe0e57b60b60b1551e893e921e67fc81f7db21
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_axopodial_contraction_trait.py
    sha256: 2daf4026bfbe3bda9c5bf42a27c235eac1bd720e81ee93548a3e3d15b935ba64
    role: context
  - path: scripts/audit_canonical_examples.py
    sha256: 3b334e4ec3a5ee2b1c8af589354d400a8ae7c3fbc0d66f574b74345546147701
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/templates/trait.html
    sha256: 49e519b93780a671f24d1bbe8b0bb5074bbb1a584fd832717d2e703ea0f927d1
    role: context
  - path: src/traitmech/validation/pathway_links.py
    sha256: 0e0c97a353437fa9214347a75dc8596d0f56c4e984c6d208a326d8f3246bd470
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_axopodial_contraction_trait.py
    sha256: a5fabdbd5b528f183a9cd3c2532e6f9c70d75937f1baeb0899bdaa9c797b29ae
    role: context
  - path: tests/test_add_cell_body_contraction_trait.py
    sha256: 6bc91e9fdb3db3d758ef7095a8e666d78c3d8157a0ba3dadac0cc2ec7539466b
    role: context
  - path: tests/test_add_cellular_contraction_trait.py
    sha256: c1033b542bd17f14ce7663a2af2de674613b7778798c3c9d3699df241e6e949c
    role: context
  - path: tests/test_add_stalk_contraction_trait.py
    sha256: 4264807c342d369a093abb058e6b814ab7093ef748e866c093a4925bf75fa64b
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_pathway_context_links.py
    sha256: 31b54cd0dd1b484229938b8c6e96639850765c9cdadb4ac1b0dfc6ea1a7fbc4d
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qc_dashboard_artifacts.py
    sha256: 7fab998c66a53bf22f7ca5c1f8aef76cbc17be6a203f6d9ec7f26f06c842bf3d
    role: context
  - path: tests/test_readme_artifacts.py
    sha256: b9596dafa9cd2734e4c7436751f82817e5ec05ef93070f781b19995c33ee5b52
    role: context
  - path: tests/test_refine_cellular_contraction_proposal.py
    sha256: 60ea993ea1c68b544a16b3abfc558046e0a10d027967a63206caa3e7395fbf66
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/rapid_axopodial_contraction.yaml
  target_id: traitmech:000682
  label: rapid axopodial contraction
  ownership_note: Check which structures were timed in a high-speed recording of Actinocoryne
    contractilis. Compare the evidence with the existing record and assess whether
    the physical driver of axopodial shortening can be established.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The default adapter locations require uncached resources. The correspondence
    policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000682
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 947 records with
    graphs.
  target_ids:
  - traitmech:000682
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 333 focused tests passed, including axopodial contraction, stalk and
    whole cell contraction, canonical examples and physical evidence checks.
  target_ids:
  - traitmech:000682
  command: uv run --offline pytest -q --tb=short tests/test_add_axopodial_contraction_trait.py
    tests/test_add_cellular_contraction_trait.py tests/test_add_stalk_contraction_trait.py
    tests/test_add_cell_body_contraction_trait.py tests/test_refine_cellular_contraction_proposal.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000682
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000682
  command: just validate-strict data/traits/physiology/rapid_axopodial_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    The candidate check independently compared the species label to the local UniProt
    Taxonomy entry.
  target_ids:
  - traitmech:000682
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All six passages matched the archived abstracts and figure or Results text.
    The candidate also passed graph, discussion, snippet, taxon and round trip checks.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-timing-m5-v1658/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Only the target changed in the index of 1,130 records. The citation report
    identifies five distinct papers for six excerpts. The regenerated page includes
    the observations and the revised question. Graph reports remain unchanged.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-timing-m5-v1658/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed on the source commit. Two existing warnings concern upstream
    catalog licensing.
  target_ids:
  - traitmech:000682
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 103 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-timing-m5-v1658/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: febvre1992pdf
  kind: primary_source
  reference: doi:10.1083/jcb.118.3.585
  locator: https://pdfs.semanticscholar.org/20fc/996490bf001a841702e28a552eee5f6e50e7.pdf
    — Febvre-Chevalier and Febvre (1992), pp. 586–590 and 592–594. Figure 1, recording
    methods, Results, Figures 2–8, 10 and 11, Discussion.
  accessed_at: '2026-12-26T10:41:42Z'
  support: supports
  summary: Figure 1d shows shrinkage of the axopodia. The folds indicated in panels
    e and f are in the stalk. Figures 3 and 4 plot stalk length. The head and stalk
    define the optical measurement. Fixed material shows microtubule fragments after
    contraction. The authors interpret images from slowed contraction to propose a
    sequence for the rapid event. They leave tension release as a possibility.
  snapshot_sha256: 0730c358fbf5e2bb27b66eeadea4b62aef75dab7337aec242530b26c759a5d5c
- evidence_id: actinocorynemed
  kind: primary_source
  reference: doi:10.1083/jcb.118.3.585
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1639845%20AND%20SRC%3AMED&resultType=core&format=json
    — Europe PMC abstract, PMID 1639845, opening description and kinetics.
  accessed_at: '2026-12-26T10:41:42Z'
  support: context_only
  summary: Microtubule rods stiffen both sets of structures in Actinocoryne contractilis.
    The full article distinguishes them in the film. The abstract and PDF describe
    the same study.
  snapshot_sha256: 6c7e5eada49d7d04b5caae40be0266dfd483d10d8f2098c45ff8f95c8e3dd616
- evidence_id: force23195
  kind: primary_source
  reference: doi:10.1016/s0932-4739(11)80007-6
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23195343%20AND%20SRC%3AMED&resultType=core&format=json
    — Suzaki et al. (1992), Europe PMC abstract, PMID 23195343, force estimates and
    concluding interpretation.
  accessed_at: '2026-12-26T10:41:42Z'
  support: supports
  summary: In Echinosphaerium the force during rapid contraction exceeds the estimate
    for tension during slow retraction by about two orders of magnitude. This comparison
    constrains the proposed force source in that organism.
  snapshot_sha256: 5a2311c8135b3facf1d9f22fe453caf464b1e4e26ffb7be23e494e12b931b876
- evidence_id: kin95cross
  kind: primary_source
  reference: doi:10.1111/j.1550-7408.1995.tb01581.x
  locator: https://api.crossref.org/works/10.1111/j.1550-7408.1995.tb01581.x — Kinoshita
    et al. (1995), Crossref abstract, original description.
  accessed_at: '2026-12-26T10:41:42Z'
  support: supports
  summary: The brackish pond isolate in Hiroshima shortens axopodia during feeding
    at about 1 mm/s.
  snapshot_sha256: ddc6fbce17e907a44f54dadfe1cceef402c0ec83c9469ee9c0c066b4dd114d23
- evidence_id: tax2792838
  kind: database
  reference: source:uniprot:taxonomy-2792838-json
  locator: https://rest.uniprot.org/taxonomy/2792838.json — UniProt Taxonomy entry
    2792838, species name, synonyms and authority.
  accessed_at: '2026-12-26T10:41:42Z'
  support: supports
  summary: The older Raphidiophrys contractilis is listed under Raphidocystis contractilis.
    The name does not establish continuity of experimental stocks.
  snapshot_sha256: 4cffba825c0a9cf3d44d0def3932f8ddcf9bbdbb677dfc9af2f0a3930780bdd8
- evidence_id: khanmed
  kind: primary_source
  reference: doi:10.2108/zsj.20.1367
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=14624035&retmode=xml
    — Khan et al. (2003), PubMed XML abstract, PMID 14624035.
  accessed_at: '2026-12-26T10:41:42Z'
  support: supports
  summary: Contraction after stimulation exceeded 3 mm/s. The slower initial regrowth
    and the calcium dependence apply to this study.
  snapshot_sha256: f593a184330271a335cdf4c8de934254f80be97dfaa692959a6901024c7509da
- evidence_id: tubpdf
  kind: primary_source
  reference: doi:10.4467/16890027ap.20.001.12157
  locator: https://ousar.lib.okayama-u.ac.jp/files/public/6/61446/20210311095453968833/fulltext.pdf
    — Ikeda et al. (2020), Figures 1 and 6–8.
  accessed_at: '2026-12-26T10:41:42Z'
  support: context_only
  summary: The tubulin distribution changes between extended and contracted cells
    of Raphidocystis contractilis. The diagram proposing multiple breaks is a model.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: actinophrys
  kind: primary_source
  reference: doi:10.1111/j.1550-7408.2001.tb00187.x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11596916%20AND%20SRC%3AMED&resultType=core&format=json
    — Kinoshita et al. (2001), Europe PMC abstract, PMID 11596916.
  accessed_at: '2026-12-26T10:41:42Z'
  support: context_only
  summary: Contractile tubules shorten and become granular during food uptake in Actinophrys
    sol. The observation alone cannot establish what supplies the force.
  snapshot_sha256: f76628e1b5a3498347a0f8bab43ba969db9fbf2f154ed36d970484f8008d045c
assessments:
- assessment_id: projection
  area: identity
  topic: Which structure changes in the first illustrated response?
  outcome: supported
  summary: Panel a of Figure 1 distinguishes radiating axopodia around the head from
    a single stalk below it. Panel d identifies the onset of shrinkage of these projections.
    The following arrowheads point to stalk folds. The observations establish the
    two visible changes without ordering their internal causes.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - febvre1992pdf
  - actinocorynemed
- assessment_id: readout
  area: evidence
  topic: Does the reported half-time describe an individual axopodium?
  outcome: supported
  summary: The film caption gives 0.6 ms between illustrated frames. The authors measured
    the specimen from head to base and recorded transmittance over the head and stalk.
    Figures 3 and 4 label the ordinate as stalk length. The mean half-time of 4 ms
    cannot be assigned to a particular axopodium from those measurements.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - febvre1992pdf
- assessment_id: force
  area: evidence
  topic: What does the measured force rule out?
  outcome: supported
  summary: Suzaki and colleagues report a rapid force about a hundred times their
    estimate of passive tension in Echinosphaerium. The estimate relies on slow retraction
    as the comparison. Within that interpretation passive tension alone falls short.
    This result leaves other contributions open and does not establish the magnitude
    of force in Actinocoryne.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - force23195
  - febvre1992pdf
- assessment_id: organism
  area: grounding
  topic: Which observation supports the species example?
  outcome: supported
  summary: The pond isolate is the species named Raphidiophrys contractilis in the
    original description and listed under Raphidocystis contractilis in UniProt Taxonomy.
    Its feeding response supplies the example. The later stimulation study gives a
    different context. Actinocoryne contractilis is a separate organism despite the
    shared epithet.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - tax2792838
  - kin95cross
  - khanmed
  - febvre1992pdf
- assessment_id: scope
  area: scope
  topic: Does the evidence support a common mechanism?
  outcome: supported
  summary: A comparison of tubulin distribution in extended and contracted cells,
    a calcium requirement and concurrent changes to contractile tubules in another
    genus concern different parts of the response. Combining them into a single pathway
    would erase the species and measurement boundaries.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - khanmed
  - tubpdf
  - actinophrys
- assessment_id: driver
  area: graph
  topic: What links a local physical change to shortening of the entire projection?
  outcome: concern
  summary: The sections illustrate changes in the supporting arrays. Intermediate
    images include a slowed response. Figure 11 models the stalk. The proposed release
    of tension remains an interpretation. The new film and force evidence constrain
    the alternatives without identifying the driver in the exemplar.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - febvre1992pdf
  - force23195
  - tubpdf
  - kin95cross
findings:
- finding_id: shortening-force
  issue_key: axopodial-contraction-source-of-force
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The force responsible for shortening a single axopodium remains unresolved
  description: The film establishes when shortening becomes visible. The stalk traces
    cannot establish how an individual axopodium shortens. The force comparison limits
    one proposed explanation in a different organism.
  target_ids:
  - traitmech:000682
  field_paths:
  - causal_graphs
  - discussions#axopodial-contraction-provenance-and-mechanism
  - discussions#axopodial-contraction-assay-comparability
  evidence_ids:
  - febvre1992pdf
  - force23195
  - tubpdf
  - khanmed
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/rapid_axopodial_contraction.yaml
    role: authoritative trait record
actions:
- action_id: check-local-driver
  description: Check whether a primary observation in the exemplar connects a local
    source of force to shortening of the projection.
  finding_ids:
  - shortening-force
  target_ids:
  - traitmech:000682
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/rapid_axopodial_contraction.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the same projection landmarks and time scale for any rates being compared.
    Keep subsequent regrowth and slow retraction distinct.
  - Require causal evidence for the proposed physical driver in the observed organism.
    A molecular interpretation also requires a verified protein and functional evidence
    for its role.
links:
- research/rapid_axopodial_contraction-timing-sources-2026-12-26.json
- research/rapid_axopodial_contraction-timing-research-2026-12-26.md
- history/records/rapid_axopodial_contraction/2026-12-26T104109Z-codex-0a46c7.yaml
- reviews/structured/20261226T084933Z-raphidocystis-feeding-response/review.yaml
- research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.json
- research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.json
- research/rapid_axopodial_contraction-example-sources-2026-12-26.json
- research/cellular_contraction-causal-sources-2026-12-15.json
limitations:
- The published panels and traces were inspected locally. Original recordings and
  individual axopodium length series were unavailable in these materials.
- The force comparison comes from the scientific abstract. It tests passive tension
  as an explanation in Echinosphaerium only.
- The physical driver remains unresolved. The evidence does not tie a verified protein
  to force generation in the exemplar.
- Five archived receipts record pending publication. Three registrations remain unverified.
  Local catalogue searches returned no matches for the selected identifiers. No external
  availability was checked.
tags:
- microbiology
- heliozoa
- axopodia
```
