# Which part of an attached Vorticella retracts?

- Review: 20261226T095627Z-vorticella-projection-span
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T09:47:32Z
- Finished UTC: 2026-12-26T09:56:27Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Active coiling reduces the span of an anchored projection. The species study documents retraction against flow. The genus-level tracking study distinguishes that displacement from the length along a curved stalk. Their combination supports a physical explanation for one branch of cellular contraction.

## Scope And Provenance

Check the additional projection graph, its four excerpts and the Vorticella example. Verify preservation of the original Stentor graph and its evidence.

Selection: The existing record addressed only the cell body in its graph. The archived studies separate the reach of a projection from its contour length.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b673ee6f67e9665151f204ad0c3dd4ca4a0b83d7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000729 | data/traits/physiology/cellular_contraction.yaml | maintained | cell body or cytoplasmic projection contraction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000729 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000729 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000729 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000729 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000729 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000729 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000729 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000729 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000729 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000729 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000729 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000729 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000729 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000729 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000729 | All 333 focused tests passed, including cellular, stalk, body and axopodial contraction, the example audit and the physical evidence checks. |
| history recheck | passed | True | traitmech:000729 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000729 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000729 | The corpus example audit passed with ontology resolution disabled. The taxon for the new example was checked separately against the archived UniProt Taxonomy entry. |
| candidate | passed | True | traitmech:000729 | The isolated graph passed the connectivity, citation, predicate, grounding, snippet and physical scope checks. Two excerpts matched the original PDF captions and two matched the primary XML. The previous body graph and the three existing record excerpts were preserved. The new species label passed the example check with the archived taxonomy record. |
| product comparison | passed | True | traitmech:000729 | The record and the generated page agree on the physical driver, the edge and its four evidence items. The species in the new example and the publication on the edge agree. The protein audit classified the new graph as physical and attributed no proteins. |
| qc | passed | True | traitmech:000729 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000729 | The 111 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which part of the cell shortens?

identity: supported. Targets: traitmech:000729.

An attached Vorticella can bring its cell body closer to its base by reducing the span of its stalk. This meets the projection part of the parent definition. A change in position of the cell body does not by itself show a change in body length. The thread lies inside a sheath. The hierarchy does not require the whole sheath to consist of cytoplasm.

### How can coiling reduce extension while preserving length along the stalk?

graph: supported. Targets: traitmech:000729.

Parts of an initially straight stalk turn away from the original axis as the coil forms. Kamiguri and colleagues tracked bends appearing first near the cell body and later toward the base. The distance summed along those bends stayed constant while the ends approached one another. Their zero for the contracted state refers to displacement. It cannot be read as a zero contour length.

### What did the species study observe?

evidence: supported. Targets: traitmech:000729.

Figure 1A shows a contracted zooid against the surface in a side view. Figures 1B and 1C are models. Figure 2 shows smaller projected lengths during contraction against flow. This observation supports the active reduction in stalk span. The geometry relating the two measurements comes from the separate study of Vorticella sp. Neither projection alone measures the length along a curved stalk.

### How precisely can the observations be assigned?

grounding: supported. Targets: traitmech:000729.

The archived species name and rank match the laboratory culture named by Ryu et al. Taxon 60850 identifies Vorticella convallaria. The study gives no strain accession here. The record keeps the timing and contour observations from the other study at genus level.

### What remains unresolved?

scope: supported. Targets: traitmech:000729.

The new edge starts with active coiling. It explains the geometry without assigning a molecular origin of force. The separate Stentor graph and the two original protein examples were preserved. The checks on that graph were structural. This assessment does not resolve heliozoan projection shortening.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| ryu2012pdf | doi:10.1016/j.bpj.2012.07.038; https://lab.prd.vanderbilt.edu/lang-lab/wp-content/uploads/sites/195/2023/01/MaximalForceCharacteristicsoftheCa2D-PoweredActuatorofVorticellaconvallaria2012.pdf — Ryu et al., pages 860–862. Introduction, culture description, side view in Figure 1A, top view and traces in Figure 2A–B, and Results on stalled contraction. | supports | The authors identify Vorticella convallaria and describe stalk coiling. Side views place the contracted cell body against the surface. In the top view, the distance projected along the surface decreases against the imposed flow. The modeled force and the length along the stalk are separate quantities. |
| kamiguri2012xml | doi:10.2142/biophysics.8.1; https://pmc-oa-opendata.s3.amazonaws.com/PMC5070450.1/PMC5070450.1.xml — Kamiguri et al., Results and Discussion, first two paragraphs and captions of Figures 3–6. | supports | In Vorticella sp., coiling progresses from the cell body toward the base. The authors describe a delay between the motion of successive turns. Their sum of distances along the bends stays constant as the span decreases. Zero in the time series is a reference for the fully contracted state. The XML check used the text and captions. |
| vorttax | source:uniprot:taxonomy-60850-json; https://rest.uniprot.org/taxonomy/60850.json — UniProt Taxonomy, species name, rank and parent under Vorticella. | supports | The active species entry identifies Vorticella convallaria as taxon 60850. It cannot authenticate a particular stock or identify the species observed by Kamiguri et al. |
| amosabstract | doi:10.1038/229127a0; https://www.nature.com/articles/229127a0 — Amos, publisher abstract, second sentence. | context_only | The author places the contractile thread in the cytoplasm within a sheath. This provides anatomical context for the projection branch. It does not identify the whole sheath as cytoplasm or supply a causal edge. |

## Limits And Additional Notes

- The new graph concerns the geometry of projection shortening in an attached ciliate. Molecular force generation, other projections and recovery lie outside it.
- The two imaging studies used different material. The contour estimate belongs to the genus-level study. The named species supports the change in projected length. Neither culture has an authenticated strain accession here.
- The Stentor graph retains its previous source assessment. Its Figure 6 images and supplementary controls remain unverified.
- Earlier local receipts recorded three registrations as pending. Registration of the article XML remains unverified. The offline identifier checks returned no matching catalog rows. No material was retrieved or synchronized.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T095627Z-vorticella-projection-span
kind: record
repository: CultureBotAI/TraitMech
title: Which part of an attached Vorticella retracts?
started_at: '2026-12-26T09:47:32Z'
finished_at: '2026-12-26T09:56:27Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked Figures 1 and 2 in the original PDF, the
    separate tracking study in XML, the anatomical abstract and the species entry
    against the new graph.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Active coiling reduces the span of an anchored projection. The species study
  documents retraction against flow. The genus-level tracking study distinguishes
  that displacement from the length along a curved stalk. Their combination supports
  a physical explanation for one branch of cellular contraction.
scope:
  description: Check the additional projection graph, its four excerpts and the Vorticella
    example. Verify preservation of the original Stentor graph and its evidence.
  selection: The existing record addressed only the cell body in its graph. The archived
    studies separate the reach of a projection from its contour length.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000729
  exclusions:
  - target: Stentor contraction images and controls
    reason: The earlier review did not verify Figure 6 images or supplementary controls.
      Local copies inspected for this pass do not supply those images. The original
      graph retains these limits.
  - target: Molecular force generation and axopodial contraction
    reason: The stalk geometry cannot identify the molecular driver or explain the
      behavior of a different projection.
source:
  git_revision: b673ee6f67e9665151f204ad0c3dd4ca4a0b83d7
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
  - path: app/dashboard/priority.json
    sha256: b4549501732e62c34f77b5ec609e4e166a97317ce5753580d1b405473ee508cf
    role: context
  - path: app/discussions/data.js
    sha256: 0727c9b3f23771c1cdda4921807247a794a4be0756e83c15466ffbd0339c5030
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
    sha256: 70c7638ed9fbd614a84e17951662751dbabfe36b39983087790814ffb8d67004
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: c1c20a84087a4a2a011a538a0ff5ba870d4a1db2915420a0c83e5fc7a6cbe4b8
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: f05e6d39f7a8e7cf0922d0065a9ab82c642ad36f6a8f5bd6608a52da103ad289
    role: target
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 82b63dc1101752572c5277bea52abf624f4e3436db6067c891d979508ea073f2
    role: context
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
  - path: history/records/cellular_contraction/2026-10-14T223936Z-codex-5fdb55.yaml
    sha256: c27d8cca7a482933849be9451b8be9407cebfca08ea5e0822254d2b0c3f76ea2
    role: context
  - path: history/records/cellular_contraction/2026-10-15T000059Z-codex-057ea1.yaml
    sha256: aa455dfb438d7f42f2c6e287d8faadde6eddcc4655906e69c17deb70d3eed6a8
    role: context
  - path: history/records/cellular_contraction/2026-10-15T035511Z-codex-f2de8f.yaml
    sha256: dfa02434c33fa78f18a6a0e2a4bbf11e6b42ae130cb6d491280e81a1277fd491
    role: context
  - path: history/records/cellular_contraction/2026-12-16T053540Z-codex-2b7a22.yaml
    sha256: d13651f32f895543ae23cd9de8d2bf928d106869456e6ffd5070cd3b5a7caad7
    role: context
  - path: history/records/cellular_contraction/2026-12-26T094952Z-codex-cbef26.yaml
    sha256: a27e7bee280e705464c9c62a0bf0f5d8dc2caa2214b49131b842a7291d3f6c41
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
    sha256: cefbf59d05642ec37b4873c0e5a884180f95e1dbd982079e7d55a8f2054d6f01
    role: context
  - path: pages/category/ecology.html
    sha256: 1edf71ef6eb44a906938f0f82bc975a69044bc9ffc5d56c64ac27eda2016278c
    role: context
  - path: pages/category/environment.html
    sha256: 5c86fdca6fcc99e763fcb2199e8119e140b8b7b6124d7290487252d207d190b9
    role: context
  - path: pages/category/genomics.html
    sha256: f988ab393747b5ae19d42ac00c981319439a303d5aaa475fe982a50f9787242f
    role: context
  - path: pages/category/metabolism.html
    sha256: 7c908f40ccf85e29674b0e7305fdb72fed3347de9213e78862ef55f2791d172c
    role: context
  - path: pages/category/morphology.html
    sha256: dd4c60310911e2d624e3f58e8cfe2e3f305691cba38f7f7d7c956d03a0eeabba
    role: context
  - path: pages/category/observation.html
    sha256: a0f1732db67e41e1cd62a8730fdc86062a7540f106059b4fea8e76ab76c4c31d
    role: context
  - path: pages/category/other.html
    sha256: 0b8fe802dfe52f24859787b4cdc4652fa8e2b7ffea898091d58484ec7e6f577b
    role: context
  - path: pages/category/physiology.html
    sha256: 9886df011ce90007bd9f217ccf69f6d89b7861c4eb6ca39643d613f62a9f3402
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b689bf67baa91189ff608d4bf319e5dc2c8149ca4b69fb67c240a1728fdf2c5b
    role: context
  - path: pages/category/upper.html
    sha256: 4e5828dc3cb3f1e90b5347650995422014b3d20b43af2e7872e0b777e9d36e76
    role: context
  - path: pages/data/traits.json
    sha256: 9a648af669ab7c7d19da19f7493e3ff33bd163b0f35f561c870a8aa2d0864d59
    role: context
  - path: pages/graph.html
    sha256: e7bc4a251abe8a9d99745cf089599cb2d5ee5682ea3860f3c5034fbadf4bc7be
    role: context
  - path: pages/index.html
    sha256: 0349b2d064f17563244afe1e10ad3e4ba257df6da105ae440e0107423185e560
    role: context
  - path: pages/map.html
    sha256: 4dc556aa528745cb0b2ef8a8e86212b11df783c276e9592e4667b2c9495efea5
    role: context
  - path: pages/sequence-map.html
    sha256: 1bf4f54089d38718c7fb147963358dfcadbc8f79f2e236479c4e3a14320fca67
    role: context
  - path: pages/traits/physiology/cellular_contraction.html
    sha256: 0bf9d26b78102c2811f0b02a4439186b4445b0b171e5e3b45a554d9b20ce5f10
    role: context
  - path: pages/umap.html
    sha256: 6fe548385809c871bd9b40e80da62ea662d2c4e491148df81bdb333096dddf23
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 5648449f485c645402273c631fe9c6dec34959683f7c87c314aa8a4155acc680
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1736a6b9409702e4cb7dc9a1092481953012de37d9271d620a88aafdfa8a1b16
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0fec60380467fe8e89e2af3b6f755b191be8dce1e30b14b3120462ae08ffb46e
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: f708c8478beec23ec2e849da0d52ea5b419e222bfc23d8f31c03efeced4f7380
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-15.md
    sha256: ae55dcf3877cd6d23eed8474de7183455844379e69406a7c0e5eabcea1b76704
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-26.md
    sha256: 5b09b8ae16455b3629b5f9f865d4f00eece1d1815d2155e1f4f5a215e08b1875
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-15.json
    sha256: af8059975937e9ef53d826f593ab9877dc58fd74d1714f5bfdf8d8b453d6c892
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-26.json
    sha256: 6e4dd24fad515fb6d6a2ae04f706097f1353928665c104125bdfae3fa7641a1b
    role: context
  - path: research/stalk_contraction-causal-research-2026-12-26.md
    sha256: fcaf4057d13a7005605127c16a7bd3bcc71fc1572e260654117f08c2b32d4d97
    role: context
  - path: research/stalk_contraction-causal-sources-2026-12-26.json
    sha256: 2796ae132173372952bd6fc907e92642e471890d5c5dc2500f7b7a775bab83fd
    role: context
  - path: research/stalk_contraction-mechanism-assessment-2026-12-17.json
    sha256: b73d78cf74b14b12b58b92edc0632cfd29ec14b6af656578a4f37365cc13865c
    role: context
  - path: research/stalk_contraction-mechanism-assessment-2026-12-17.md
    sha256: 7ed7dad1f83539b18d2d14295e956441cdee55107c3139349d213f1361f29967
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-18.json
    sha256: 65d9887cd1573fccdfcc469689843038db580cc88808e28b09235a14e568b4de
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-18.md
    sha256: 5656b9fc27d49d52825bd471ec214b500b57dc2e6458172d129201965f8b4579
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-19.json
    sha256: fdce1a41b7f437ade1aa42a3bd1a08d5199ad6da02196ea0859d359e8e1afc9e
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-19.md
    sha256: 3e15e097a728547863c96bf4f0d1c899e093a562efc9416c281c4244daeb3402
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/stalk_contraction-source-verification.json
    sha256: a45de675886dc7e6d0063785230e3ed367c2224d0421ad13683470d264f0ad73
    role: context
  - path: reviews/structured/20261216T063526Z-cellular-contraction-stentor-contributions/review.md
    sha256: abaa31b2c22ee33d4ad1269e8fbc6be0c60ccc6bee61a6e7592cb4cf37cff8f7
    role: context
  - path: reviews/structured/20261216T063526Z-cellular-contraction-stentor-contributions/review.yaml
    sha256: 95a1231eb200c81458a7a0f603be7f1cf71c17243093b61db419bcc7216cb011
    role: context
  - path: reviews/structured/20261226T070145Z-vorticella-stalk-coiling-and-drag/review.yaml
    sha256: 7370abf78cd8121dd62dc1238c12c544d10946509f49dc8a858e07501b83d145
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_cellular_contraction_trait.py
    sha256: e924e40ae9145b59f7e6ec4a43c337ff64cf118c0b6f621abb83c4ceb98be5ee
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
  - path: scripts/refine_cellular_contraction_proposal.py
    sha256: fbb44f299bc654bfeaa6c01a17a3bc6d7505f732a828c5b195a591c10945f07b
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
  path: data/traits/physiology/cellular_contraction.yaml
  target_id: traitmech:000729
  label: cell body or cytoplasmic projection contraction
  ownership_note: Authorized microbial causal-graph curation. Preserve active shortening
    scope and distinguish a representative Stentor body response from universal force
    production, stalk coiling or axopodial mechanisms.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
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
  - traitmech:000729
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
  - traitmech:000729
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
  - traitmech:000729
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 333 focused tests passed, including cellular, stalk, body and axopodial
    contraction, the example audit and the physical evidence checks.
  target_ids:
  - traitmech:000729
  command: uv run --offline pytest -q --tb=short tests/test_add_cellular_contraction_trait.py
    tests/test_refine_cellular_contraction_proposal.py tests/test_add_stalk_contraction_trait.py
    tests/test_add_cell_body_contraction_trait.py tests/test_add_axopodial_contraction_trait.py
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
  - traitmech:000729
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000729
  command: just validate-strict data/traits/physiology/cellular_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The corpus example audit passed with ontology resolution disabled. The
    taxon for the new example was checked separately against the archived UniProt
    Taxonomy entry.
  target_ids:
  - traitmech:000729
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The isolated graph passed the connectivity, citation, predicate, grounding,
    snippet and physical scope checks. Two excerpts matched the original PDF captions
    and two matched the primary XML. The previous body graph and the three existing
    record excerpts were preserved. The new species label passed the example check
    with the archived taxonomy record.
  target_ids:
  - traitmech:000729
  command: .venv/bin/python .temp/causal-20261210/span-m5-v1654/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The record and the generated page agree on the physical driver, the edge
    and its four evidence items. The species in the new example and the publication
    on the edge agree. The protein audit classified the new graph as physical and
    attributed no proteins.
  target_ids:
  - traitmech:000729
  command: .venv/bin/python .temp/causal-20261210/span-m5-v1654/verify_products.py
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
  - traitmech:000729
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 111 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000729
  command: .venv/bin/python .temp/causal-20261210/span-m5-v1654/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: ryu2012pdf
  kind: primary_source
  reference: doi:10.1016/j.bpj.2012.07.038
  locator: https://lab.prd.vanderbilt.edu/lang-lab/wp-content/uploads/sites/195/2023/01/MaximalForceCharacteristicsoftheCa2D-PoweredActuatorofVorticellaconvallaria2012.pdf
    — Ryu et al., pages 860–862. Introduction, culture description, side view in Figure
    1A, top view and traces in Figure 2A–B, and Results on stalled contraction.
  accessed_at: '2026-12-26T09:50:13Z'
  support: supports
  summary: The authors identify Vorticella convallaria and describe stalk coiling.
    Side views place the contracted cell body against the surface. In the top view,
    the distance projected along the surface decreases against the imposed flow. The
    modeled force and the length along the stalk are separate quantities.
  snapshot_sha256: ffcfac34712cef3a989f9f6f029ca49b73c396405100749e7908be3bc5c16570
- evidence_id: kamiguri2012xml
  kind: primary_source
  reference: doi:10.2142/biophysics.8.1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5070450.1/PMC5070450.1.xml
    — Kamiguri et al., Results and Discussion, first two paragraphs and captions of
    Figures 3–6.
  accessed_at: '2026-12-26T09:50:13Z'
  support: supports
  summary: In Vorticella sp., coiling progresses from the cell body toward the base.
    The authors describe a delay between the motion of successive turns. Their sum
    of distances along the bends stays constant as the span decreases. Zero in the
    time series is a reference for the fully contracted state. The XML check used
    the text and captions.
  snapshot_sha256: 2fd5843d29548be99f19402d5390dd59a1095d4b72f24fd38af22962e9036758
- evidence_id: vorttax
  kind: database
  reference: source:uniprot:taxonomy-60850-json
  locator: https://rest.uniprot.org/taxonomy/60850.json — UniProt Taxonomy, species
    name, rank and parent under Vorticella.
  accessed_at: '2026-12-26T09:50:13Z'
  support: supports
  summary: The active species entry identifies Vorticella convallaria as taxon 60850.
    It cannot authenticate a particular stock or identify the species observed by
    Kamiguri et al.
  snapshot_sha256: 241c6f62181cddc3a5e68f36f2fb30d923a8b65ea7ba822407a7534a9f6f4cac
- evidence_id: amosabstract
  kind: primary_source
  reference: doi:10.1038/229127a0
  locator: https://www.nature.com/articles/229127a0 — Amos, publisher abstract, second
    sentence.
  accessed_at: '2026-12-26T09:50:13Z'
  support: context_only
  summary: The author places the contractile thread in the cytoplasm within a sheath.
    This provides anatomical context for the projection branch. It does not identify
    the whole sheath as cytoplasm or supply a causal edge.
  snapshot_sha256: 7a4ddbe8954f31ee4dcfd20ba2602be567e35fa16952433e586a72fd0e85ae03
assessments:
- assessment_id: endpoint
  area: identity
  topic: Which part of the cell shortens?
  outcome: supported
  summary: An attached Vorticella can bring its cell body closer to its base by reducing
    the span of its stalk. This meets the projection part of the parent definition.
    A change in position of the cell body does not by itself show a change in body
    length. The thread lies inside a sheath. The hierarchy does not require the whole
    sheath to consist of cytoplasm.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - amosabstract
  - ryu2012pdf
- assessment_id: span
  area: graph
  topic: How can coiling reduce extension while preserving length along the stalk?
  outcome: supported
  summary: Parts of an initially straight stalk turn away from the original axis as
    the coil forms. Kamiguri and colleagues tracked bends appearing first near the
    cell body and later toward the base. The distance summed along those bends stayed
    constant while the ends approached one another. Their zero for the contracted
    state refers to displacement. It cannot be read as a zero contour length.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - kamiguri2012xml
- assessment_id: views
  area: evidence
  topic: What did the species study observe?
  outcome: supported
  summary: Figure 1A shows a contracted zooid against the surface in a side view.
    Figures 1B and 1C are models. Figure 2 shows smaller projected lengths during
    contraction against flow. This observation supports the active reduction in stalk
    span. The geometry relating the two measurements comes from the separate study
    of Vorticella sp. Neither projection alone measures the length along a curved
    stalk.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - ryu2012pdf
  - kamiguri2012xml
- assessment_id: species
  area: grounding
  topic: How precisely can the observations be assigned?
  outcome: supported
  summary: The archived species name and rank match the laboratory culture named by
    Ryu et al. Taxon 60850 identifies Vorticella convallaria. The study gives no strain
    accession here. The record keeps the timing and contour observations from the
    other study at genus level.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - vorttax
  - ryu2012pdf
  - kamiguri2012xml
- assessment_id: scope
  area: scope
  topic: What remains unresolved?
  outcome: supported
  summary: The new edge starts with active coiling. It explains the geometry without
    assigning a molecular origin of force. The separate Stentor graph and the two
    original protein examples were preserved. The checks on that graph were structural.
    This assessment does not resolve heliozoan projection shortening.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - ryu2012pdf
  - kamiguri2012xml
findings: []
actions: []
links:
- research/cellular_contraction-causal-sources-2026-12-26.json
- research/cellular_contraction-causal-research-2026-12-26.md
- history/records/cellular_contraction/2026-12-26T094952Z-codex-cbef26.yaml
- reviews/structured/20261216T063526Z-cellular-contraction-stentor-contributions/review.yaml
- research/stalk_contraction-causal-sources-2026-12-26.json
- research/stalk_contraction-causal-research-2026-12-26.md
- research/cellular_contraction-causal-research-2026-12-15.md
- research/cellular_contraction-causal-sources-2026-12-15.json
limitations:
- The new graph concerns the geometry of projection shortening in an attached ciliate.
  Molecular force generation, other projections and recovery lie outside it.
- The two imaging studies used different material. The contour estimate belongs to
  the genus-level study. The named species supports the change in projected length.
  Neither culture has an authenticated strain accession here.
- The Stentor graph retains its previous source assessment. Its Figure 6 images and
  supplementary controls remain unverified.
- Earlier local receipts recorded three registrations as pending. Registration of
  the article XML remains unverified. The offline identifier checks returned no matching
  catalog rows. No material was retrieved or synchronized.
tags:
- microbiology
- ciliates
- physical-mechanism
```
