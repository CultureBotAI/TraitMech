# How does the I1 arm contribute to algal swimming?

- Review: 20261226T102033Z-algal-swimming-inner-arm
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T10:09:27Z
- Finished UTC: 2026-12-26T10:20:33Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The alpha chain helps assemble inner dynein arm I1. Cells lacking I1 lose much of their forward speed while retaining a nearly normal beat frequency. The evidence supports a contribution to propulsion and leaves the precise link between the recovery stroke and forward speed open.

## Scope And Provenance

Review the new algal swimming graph, all eight evidence excerpts, the DHC1 protein and the species example. Check that the existing overview is preserved.

Selection: The record had an overview of multiple forms of microbial locomotion. Archived observations of the same algal species provide evidence for a specific route from arm assembly to propulsion.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9517b9ece0f7764dbc605aa993b7d29805699648.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000701 | data/traits/morphology/motility.yaml | maintained | motility |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000701 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000701 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000701 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000701 | The maintained command completed successfully. |
| ground nodes | passed | True | METPO:1000701 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000701 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000701 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000701 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000701 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000701 | The maintained command completed successfully. |
| validate history | passed | True | METPO:1000701 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000701 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | METPO:1000701 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | METPO:1000701 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | METPO:1000701 | All 276 focused tests passed, including swimming, UniProt grounding, example and graph audits, evidence checks and rendering. |
| history recheck | passed | True | METPO:1000701 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000701 | The individual record passed strict validation. |
| canonical structure | passed | True | METPO:1000701 | The corpus example audit passed with ontology resolution disabled. The taxon for the new example was checked separately against the archived UniProt Taxonomy entry. |
| candidate | passed | True | METPO:1000701 | The isolated graph passed the connectivity, citation, predicate, grounding, snippet and physical scope checks. All eight excerpts matched the archived abstract or primary XML. The graph audit produced the same findings across the corpus before and after this change. The new species label passed the example check with the archived taxonomy record. |
| product comparison | passed | True | METPO:1000701 | The rendered page matches all four nodes and three edges, with the reviewed protein and its evidence. The previous overview was preserved. The species on the protein matches the new cited example. |
| archived protein | passed | True | METPO:1000701 | The maintained UniProt auditor used the reviewed Q9SMH3 snapshot to check the new use. The entry version, sequence version and species match. The 610 previous uses were retained. Only the number of records using this accession changed for existing rows. |
| qc | passed | True | METPO:1000701 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | METPO:1000701 | The 97 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Does the species example show active movement?

identity: supported. Targets: METPO:1000701.

Coppola and Kantsler describe propulsion by two flagella. Figure 2a reports swimming speeds after the pump stopped. Figure 3 shows tracks of individual swimmers. The example meets the definition of motility without requiring movement toward a stimulus.

### Which part of I1 does the protein example identify?

grounding: supported. Targets: METPO:1000701.

DHC1 encodes the alpha heavy chain. Immunoblotting establishes the subunit identity. The reviewed entry agrees on the species and records PF9 and IDA1 as aliases. A dynein family identifier would also cover the beta chain. The accession represents the intact alpha chain at species level. The reference comments and Table I do not establish that all the studies used the same stock.

### What supports the link from the alpha chain to arm assembly?

graph: supported. Targets: METPO:1000701.

The arm fails to assemble in pf9-3. A shortened alpha chain associates with other subunits at the expected location. The structural contribution to assembly can therefore persist without the alpha motor domain. Toba and colleagues also detected intermediate and light chains in complexes lacking one motor domain.

### Does loss of I1 affect forward swimming?

graph: supported. Targets: METPO:1000701.

With outer arms present, wild type and pf9-3 have very similar mean beat frequencies. The mean swimming speed of pf9-3 is less than half the wild-type value. The two lines with shortened alpha chains recover much of that speed. This supports a contribution of I1 to propulsion. Cells can still swim without it. The later table reuses earlier velocity data.

### How much of the speed difference can be ascribed to the stroke?

scope: supported. Targets: METPO:1000701.

Wilson and colleagues observed a shorter recovery stroke in cells with one flagellum. Those cells rotated in place. The waveform comparison cannot establish how much the altered stroke changes forward speed in cells with two flagella. Force inferred from speed provides no independent test. The tracks establish whole-cell movement without isolating the contribution of a single motor.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| dhc1entry | source:uniprot:Q9SMH3-json; https://rest.uniprot.org/uniprotkb/Q9SMH3.json — UniProtKB primary accession, gene names, organism, sequence, entry audit and reference comments for the two Myster papers. | supports | Reviewed Q9SMH3 identifies the 4,625-residue alpha chain in Chlamydomonas reinhardtii. DHC1, IDA1 and PF9 name the same locus. The entry associates the Myster papers with 21gr and a different paper with 137c. Use the species reference without assigning a stock sequence to the swimmers. |
| chlamytaxon | source:uniprot:taxonomy:3055:json; https://rest.uniprot.org/taxonomy/3055.json — UniProt taxonomy record 3055, rank, status and scientific name. | supports | The active species name matches the protein organism and the swimming paper. |
| myster1997med | doi:10.1091/mbc.8.4.607; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9247642%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Myster et al. (1997), indexed abstract, PMID 9247642. | supports | The authors identify the alpha chain by immunoblotting. Axonemes from cells lacking the gene product lack I1. The abstract supports the protein identity and the assembly defect. |
| myster1999xml | doi:10.1083/jcb.146.4.801; https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.xml — Myster et al. (1999), abstract, Results on G4+OA and E2+OA and Tables I and II. | supports | A truncated alpha chain assembled with the beta chain and other subunits. With outer arms present, cells bearing the truncated chain swam faster than pf9-3 and slower than wild type. Table I identifies wild type as 137c. |
| myster1999pdf | doi:10.1083/jcb.146.4.801; https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.pdf — Page 808, Table II, outer arms present, swimming velocity and beat frequency columns. | supports | The wild-type and pf9-3 means were 150.3 and 72.3 µm/s, with beat frequencies of 61.1 and 60.8 Hz. G4+OA and E2+OA averaged 136.9 and 136.7 µm/s. The columns have different sample sizes. They do not give paired measurements of displacement per beat. |
| i1chain2011xml | doi:10.1091/mbc.E10-10-0806; https://pmc-oa-opendata.s3.amazonaws.com/PMC3031465.1/PMC3031465.1.xml — Toba et al. (2011), Table 1, Figure 2A and Table 2 footnotes. | supports | Intermediate and light chains remain assembled in complexes missing a heavy-chain motor domain. The I1β designation identifies the retained motor. The authors credit Myster et al. for the relevant swimming velocity, so this is not an independent speed measurement. |
| force1995med | doi:10.1002/cm.970310205; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7553906%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Minoura and Kamiya (1995), scientific abstract. | context_only | The force estimate uses swimming speed. It cannot serve as a separate direct measurement of propulsive force. |
| stroke2015xml | doi:10.1002/cm.21252; https://pmc-oa-opendata.s3.amazonaws.com/PMC4715568.1/PMC4715568.1.xml — Wilson et al. (2015), Materials and Methods on uniflagellate cells, Figure 12 and Discussion. | supports | The ida1 recovery stroke ends early in cells with one flagellum. These cells rotate in place. The authors discuss alternative explanations for the switch between strokes. |
| swim2021xml | doi:10.1038/s41598-020-79887-7; https://pmc-oa-opendata.s3.amazonaws.com/PMC7801662.1/PMC7801662.1.xml — Coppola and Kantsler (2021), Introduction and Figure 2a and 3 captions. | supports | The authors describe paired flagellar beating, report wild-type swimming speed after the pump stopped and show individual swimming tracks. The short-flagella comparison is separate from the I1 studies. |
| swim2021pdf | doi:10.1038/s41598-020-79887-7; https://pmc-oa-opendata.s3.amazonaws.com/PMC7801662.1/PMC7801662.1.pdf — Coppola and Kantsler (2021), page 3 Figure 2 and page 4 Figure 3. | supports | The upper plot in Figure 2a gives wild-type swimming speeds. The lower panels in Figure 3 show cell trajectories with different scale bars. These views confirm the observations reported in the XML. |

## Limits And Additional Notes

- The new graph describes one route to motility in a green alga. The existing overview of other routes is outside this assessment.
- A partial I1 complex can support substantial swimming. The comparison cannot isolate the force produced by one heavy chain.
- The waveform and forward speed measurements involve different cell states. The change in the recovery stroke is one possible contributor to the speed difference.
- Paired formats represent the same articles. Seven prior local registration receipts say pending. Registration of the other three objects is unverified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T102033Z-algal-swimming-inner-arm
kind: record
repository: CultureBotAI/TraitMech
title: How does the I1 arm contribute to algal swimming?
started_at: '2026-12-26T10:09:27Z'
finished_at: '2026-12-26T10:20:33Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked archived article text, the original Table
    II and trajectory figures, the scientific abstracts, and the reviewed protein
    and taxonomy entries against the saved record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The alpha chain helps assemble inner dynein arm I1. Cells lacking I1 lose
  much of their forward speed while retaining a nearly normal beat frequency. The
  evidence supports a contribution to propulsion and leaves the precise link between
  the recovery stroke and forward speed open.
scope:
  description: Review the new algal swimming graph, all eight evidence excerpts, the
    DHC1 protein and the species example. Check that the existing overview is preserved.
  selection: The record had an overview of multiple forms of microbial locomotion.
    Archived observations of the same algal species provide evidence for a specific
    route from arm assembly to propulsion.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000701
  exclusions:
  - target: Earlier overview of microbial locomotion
    reason: The earlier graph retains six missing excerpts recorded in the baseline
      and a warning about the type of the twitching motility node. Its scientific
      claims and the older species examples were outside this review.
  - target: Direction sensing and force from an individual motor
    reason: The swimming tracks and speed measurements do not isolate these mechanisms.
source:
  git_revision: 9517b9ece0f7764dbc605aa993b7d29805699648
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
  - path: README.md
    sha256: 79dafd0107651898e038b7438bdf7c440935bb150ee56e9293a0074182f44575
    role: context
  - path: app/dashboard/priority.html
    sha256: fea1e2c0dbe1dd262b0892b8f63c5e05fd03fa2c3594ead233b661dc50b7ac4a
    role: context
  - path: app/dashboard/priority.json
    sha256: 5bb01c48c50b2c9e80fb035e4f6f8dd4d1587b54d34bd92ee2b9e4b455c904c3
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
    sha256: b7f476b1b97c4ebf603e93affbf7e1977120b610b2c3bcd8282322915bdf94eb
    role: context
  - path: data/traits/morphology/motile.yaml
    sha256: 30a0170e8c345d8cff5af44132079765d6b1315a8529a0c8113ce6b996b14c0a
    role: context
  - path: data/traits/morphology/motility.yaml
    sha256: 9ed3f6793e6685dc63ef88ea0a01f5d1551f35bbcba289a7449b2efe33ef8147
    role: target
  - path: data/traits/morphology/swimming_motility.yaml
    sha256: 9c18275bc484797071c332d273b5ca67f5691e0cf8b873f260bac51fc85cac50
    role: context
  - path: data/traits/physiology/gravitaxis.yaml
    sha256: ff19ad3baa656304bf730eeabf64c90f198e7e17938b7bbd2da9de03ba118198
    role: context
  - path: data/traits/physiology/viscotaxis.yaml
    sha256: c4c43c7199bd098ed1fc2f0845521a24d735a7b538569d1b37d9fb5047effb08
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
  - path: history/records/motility/2026-12-26T101439Z-codex-081a4d.yaml
    sha256: 7c7f4503ecfa9a46112441816c269cbf4258ccc180d94fa982104c45a3c92005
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
    sha256: fb180d3054023d03cd048b63c9c476ec94fe5cf4647d48288a6f53137a48a99a
    role: context
  - path: pages/category/ecology.html
    sha256: 756dc05f3ff75464566cdd4cfe6c0b3cd13665b2c58fe069ef02e8d34bce0bb7
    role: context
  - path: pages/category/environment.html
    sha256: dd97792e153fbaf1acdded5e1a19a4b1299f1a034da8c891100dee52437be011
    role: context
  - path: pages/category/genomics.html
    sha256: 22947ae53ac7404836c85811d40f7dad492f1dfcc5e18d804467100cf245327e
    role: context
  - path: pages/category/metabolism.html
    sha256: 8fa5106241fa228bc9c1170b75a0a443ed9fc7e7dc301c8cf02f8db9556182db
    role: context
  - path: pages/category/morphology.html
    sha256: 839ee8fe950d4a49c9f6a8e499291033a33bd23f5c1a9de791a633c1664fa9cf
    role: context
  - path: pages/category/observation.html
    sha256: 86df28b61bbd03841a55ea9ef3e2a1cc2c017667b58d5f012f149f0b14a5ca7a
    role: context
  - path: pages/category/other.html
    sha256: 1f47d04785c382794ad8e9a0d3a5f483018b0945a9e892551a88ff02e1d8d1b8
    role: context
  - path: pages/category/physiology.html
    sha256: b17dc42ddba82c7eade79ca06157a13c3c4b4dcf23b1dc66fcf40f1e0bc4584b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: fdd8f3d84d5bc21bbf7b74486ab3649b8cecaaa07f272247ab32635cbead3e17
    role: context
  - path: pages/category/upper.html
    sha256: b20694573082fa30d8f4e86dfb681d44b1d909f8dd3fb72f1852afe36ab69e85
    role: context
  - path: pages/data/traits.json
    sha256: 56ff6e4d04d995f15c3578239fd2dbf75c8f4372c645525d73c4b802c8563d0f
    role: context
  - path: pages/graph.html
    sha256: a4d2a5d9657c8a9a44e6e62de24c5574bfcb168a661fe65fc50479b0d346da96
    role: context
  - path: pages/index.html
    sha256: a64e5cbb8aefc08e466f25e915a23d5a446ce02f1c3728296e467e4cff435996
    role: context
  - path: pages/map.html
    sha256: b96aac7be7389316442f94904c7b543971bd11a4e03f6b1621a59b9c568d8d06
    role: context
  - path: pages/sequence-map.html
    sha256: ae8990ca9a7e5d0274dc87c4d5dff7965cb02d247dfab6288e8f9747d6e21721
    role: context
  - path: pages/traits/morphology/motility.html
    sha256: 2636fe9ab7e5c55f4249e5a3c9d86d6aee6f7854c48070e2419dfa052f8a52c9
    role: context
  - path: pages/umap.html
    sha256: a4f53e3b914bb9b3c4bd6ec903012a263ba39204d00856abac13079a726ebedd
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8cad54158dadf23417ca6ac447ab6775a8490307b560a8917165fb9b50dfaae0
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 9cfcf380a50038ff2090af2b3f77dad1821392b94461664a5f648e8b301c044b
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b2f84e7c6aa647e2bb5f048edd67fff3bd6dae6c6852b769bf8e26a5405c9127
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 0c49a10f18bc7873ef85b4d639defed8f24463547f03dddd8ff1950bb4aa3fa1
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3f30f64d042d8c831409f80c4baf38e193bedee36b2eb4b671d1b74580e09e27
    role: context
  - path: research/gravitaxis-causal-research-2026-12-16.md
    sha256: ee44816809abf7b7ca3a6e2028b063d80174da8f4bddf4e36a40e51d4688bc2f
    role: context
  - path: research/gravitaxis-causal-research-2026-12-20.md
    sha256: e6c16abbb3e2b851fe707a0bf5f2449faaa29fc8e6ddfc858a414597bfaee424
    role: context
  - path: research/gravitaxis-causal-sources-2026-12-16.json
    sha256: 9c72e97856358dd17b35fd9e399e5350fb12912040a0a8f218b5d26677e88e54
    role: context
  - path: research/gravitaxis-causal-sources-2026-12-20.json
    sha256: 5b91c8b42227509dc89e4eb6ce65d1ba16db770d6b5e74d024e1e12ac4d00be6
    role: context
  - path: research/motility-causal-research-2026-12-26.md
    sha256: be3481ef0930c5d370f120a025579bef9c1d823d8b5330815f40ace60b7002db
    role: context
  - path: research/motility-causal-sources-2026-12-26.json
    sha256: 524a53d2d0756fe3b17b2bf0770bf32fbe3f3818b4437d1e1202d2c01fb86815
    role: context
  - path: research/viscotaxis-causal-research-2026-12-16.md
    sha256: 06a3f85049c40ecdb8361f594a817825a793cc213062fd72bbd88f377d2bc0e0
    role: context
  - path: research/viscotaxis-causal-sources-2026-12-16.json
    sha256: a827cc5f3ac1d73378a22f582824286637f9a2ecdf603e98d5f43989da7c9b98
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_morphology_motility_exemplars.py
    sha256: 2e908ab31cac7092e80b8e7a9a9092786075851e7073c942faaed02ce3b96035
    role: context
  - path: scripts/add_swimming_motility_trait.py
    sha256: 517ce4f20c14210cd0b639cd8c3dc42a53f037189b66d67e629239283a7540b5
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
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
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
  - path: tests/test_add_swimming_motility_trait.py
    sha256: 76ea1368232a9c5711d7486ddc79d0b916c6442124cf1295f3808fe9c7d35076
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
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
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
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/motility.yaml
  target_id: METPO:1000701
  label: motility
  ownership_note: Check how inner arm dynein contributes to propulsion in the green
    alga Chlamydomonas. Preserve the independent upper classification and earlier
    examples. Limit the review to this one record.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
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
  - METPO:1000701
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
  - METPO:1000701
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
  - METPO:1000701
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 276 focused tests passed, including swimming, UniProt grounding, example
    and graph audits, evidence checks and rendering.
  target_ids:
  - METPO:1000701
  command: uv run --offline pytest -q --tb=short tests/test_add_swimming_motility_trait.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py
    tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py
    tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py tests/test_write_validated_round_trip.py
    tests/test_qc_dashboard_artifacts.py tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - METPO:1000701
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - METPO:1000701
  command: just validate-strict data/traits/morphology/motility.yaml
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
  - METPO:1000701
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The isolated graph passed the connectivity, citation, predicate, grounding,
    snippet and physical scope checks. All eight excerpts matched the archived abstract
    or primary XML. The graph audit produced the same findings across the corpus before
    and after this change. The new species label passed the example check with the
    archived taxonomy record.
  target_ids:
  - METPO:1000701
  command: .venv/bin/python .temp/causal-20261210/algal-locomotion-m5-v1656/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page matches all four nodes and three edges, with the reviewed
    protein and its evidence. The previous overview was preserved. The species on
    the protein matches the new cited example.
  target_ids:
  - METPO:1000701
  command: .venv/bin/python .temp/causal-20261210/algal-locomotion-m5-v1656/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: archived-protein
  name: archived protein
  status: passed
  required: true
  summary: The maintained UniProt auditor used the reviewed Q9SMH3 snapshot to check
    the new use. The entry version, sequence version and species match. The 610 previous
    uses were retained. Only the number of records using this accession changed for
    existing rows.
  target_ids:
  - METPO:1000701
  command: .venv/bin/python .temp/causal-20261210/algal-locomotion-m5-v1656/uniprot.py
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
  - METPO:1000701
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 97 recorded inputs matched their Git blobs.
  target_ids:
  - METPO:1000701
  command: .venv/bin/python .temp/causal-20261210/algal-locomotion-m5-v1656/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: dhc1entry
  kind: database
  reference: source:uniprot:Q9SMH3-json
  locator: https://rest.uniprot.org/uniprotkb/Q9SMH3.json — UniProtKB primary accession,
    gene names, organism, sequence, entry audit and reference comments for the two
    Myster papers.
  accessed_at: '2026-12-26T10:15:14Z'
  support: supports
  summary: Reviewed Q9SMH3 identifies the 4,625-residue alpha chain in Chlamydomonas
    reinhardtii. DHC1, IDA1 and PF9 name the same locus. The entry associates the
    Myster papers with 21gr and a different paper with 137c. Use the species reference
    without assigning a stock sequence to the swimmers.
  snapshot_sha256: 00ef23a156b891dbf6d8ee098bb8158ea51beaeb2d239f626ceccbee509357c6
- evidence_id: chlamytaxon
  kind: database
  reference: source:uniprot:taxonomy:3055:json
  locator: https://rest.uniprot.org/taxonomy/3055.json — UniProt taxonomy record 3055,
    rank, status and scientific name.
  accessed_at: '2026-12-26T10:15:14Z'
  support: supports
  summary: The active species name matches the protein organism and the swimming paper.
  snapshot_sha256: 0be9844bd6667ea384bc979e24930541ec08ccd3595f0ef83d92ebd7bebac38b
- evidence_id: myster1997med
  kind: primary_source
  reference: doi:10.1091/mbc.8.4.607
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9247642%20AND%20SRC%3AMED&resultType=core&format=json
    — Myster et al. (1997), indexed abstract, PMID 9247642.
  accessed_at: '2026-12-26T10:15:14Z'
  support: supports
  summary: The authors identify the alpha chain by immunoblotting. Axonemes from cells
    lacking the gene product lack I1. The abstract supports the protein identity and
    the assembly defect.
  snapshot_sha256: 83ebff660ddf9b762159c1c0c7470580f4224ea9e61b773cf88dc919ed68a92b
- evidence_id: myster1999xml
  kind: primary_source
  reference: doi:10.1083/jcb.146.4.801
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.xml
    — Myster et al. (1999), abstract, Results on G4+OA and E2+OA and Tables I and
    II.
  accessed_at: '2026-12-26T10:15:14Z'
  support: supports
  summary: A truncated alpha chain assembled with the beta chain and other subunits.
    With outer arms present, cells bearing the truncated chain swam faster than pf9-3
    and slower than wild type. Table I identifies wild type as 137c.
  snapshot_sha256: 55ddabac60b4f08565aa844ba37a6dc573351e58a92ecc51685f0478a17a53f8
- evidence_id: myster1999pdf
  kind: primary_source
  reference: doi:10.1083/jcb.146.4.801
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.pdf
    — Page 808, Table II, outer arms present, swimming velocity and beat frequency
    columns.
  accessed_at: '2026-12-26T10:15:14Z'
  support: supports
  summary: The wild-type and pf9-3 means were 150.3 and 72.3 µm/s, with beat frequencies
    of 61.1 and 60.8 Hz. G4+OA and E2+OA averaged 136.9 and 136.7 µm/s. The columns
    have different sample sizes. They do not give paired measurements of displacement
    per beat.
  snapshot_sha256: 259ad17becf59c63fa738c06796498f8dc7ac360c4b7c9136addac9de81b27fe
- evidence_id: i1chain2011xml
  kind: primary_source
  reference: doi:10.1091/mbc.E10-10-0806
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3031465.1/PMC3031465.1.xml
    — Toba et al. (2011), Table 1, Figure 2A and Table 2 footnotes.
  accessed_at: '2026-12-26T10:15:14Z'
  support: supports
  summary: Intermediate and light chains remain assembled in complexes missing a heavy-chain
    motor domain. The I1β designation identifies the retained motor. The authors credit
    Myster et al. for the relevant swimming velocity, so this is not an independent
    speed measurement.
  snapshot_sha256: ebec43336a0bda7916c77cf396e1f16a481899d6dbaa7dc0ac7d1ed8d5ddc19e
- evidence_id: force1995med
  kind: primary_source
  reference: doi:10.1002/cm.970310205
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7553906%20AND%20SRC%3AMED&resultType=core&format=json
    — Minoura and Kamiya (1995), scientific abstract.
  accessed_at: '2026-12-26T10:15:14Z'
  support: context_only
  summary: The force estimate uses swimming speed. It cannot serve as a separate direct
    measurement of propulsive force.
  snapshot_sha256: c358e79bc447487b4f16559294139f8958a87013393446846b6c98b61a2a073c
- evidence_id: stroke2015xml
  kind: primary_source
  reference: doi:10.1002/cm.21252
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4715568.1/PMC4715568.1.xml
    — Wilson et al. (2015), Materials and Methods on uniflagellate cells, Figure 12
    and Discussion.
  accessed_at: '2026-12-26T10:15:14Z'
  support: supports
  summary: The ida1 recovery stroke ends early in cells with one flagellum. These
    cells rotate in place. The authors discuss alternative explanations for the switch
    between strokes.
  snapshot_sha256: 641ac15aabd9683ddf84818fdac317a85e2e9e2c489f7819f07ae8cdb391d293
- evidence_id: swim2021xml
  kind: primary_source
  reference: doi:10.1038/s41598-020-79887-7
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7801662.1/PMC7801662.1.xml
    — Coppola and Kantsler (2021), Introduction and Figure 2a and 3 captions.
  accessed_at: '2026-12-26T10:15:14Z'
  support: supports
  summary: The authors describe paired flagellar beating, report wild-type swimming
    speed after the pump stopped and show individual swimming tracks. The short-flagella
    comparison is separate from the I1 studies.
  snapshot_sha256: 605bfc619b99beabeac89d3a695f771acd4361f2a97bf997e821c8862adbf5c8
- evidence_id: swim2021pdf
  kind: primary_source
  reference: doi:10.1038/s41598-020-79887-7
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7801662.1/PMC7801662.1.pdf
    — Coppola and Kantsler (2021), page 3 Figure 2 and page 4 Figure 3.
  accessed_at: '2026-12-26T10:15:14Z'
  support: supports
  summary: The upper plot in Figure 2a gives wild-type swimming speeds. The lower
    panels in Figure 3 show cell trajectories with different scale bars. These views
    confirm the observations reported in the XML.
  snapshot_sha256: eb68c875211f7d9a93ee5389bfbb5978d4dd823c6c103da213d180ac435dd05d
assessments:
- assessment_id: motility
  area: identity
  topic: Does the species example show active movement?
  outcome: supported
  summary: Coppola and Kantsler describe propulsion by two flagella. Figure 2a reports
    swimming speeds after the pump stopped. Figure 3 shows tracks of individual swimmers.
    The example meets the definition of motility without requiring movement toward
    a stimulus.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - chlamytaxon
  - swim2021xml
  - swim2021pdf
- assessment_id: chain
  area: grounding
  topic: Which part of I1 does the protein example identify?
  outcome: supported
  summary: DHC1 encodes the alpha heavy chain. Immunoblotting establishes the subunit
    identity. The reviewed entry agrees on the species and records PF9 and IDA1 as
    aliases. A dynein family identifier would also cover the beta chain. The accession
    represents the intact alpha chain at species level. The reference comments and
    Table I do not establish that all the studies used the same stock.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - dhc1entry
  - chlamytaxon
  - myster1997med
  - myster1999xml
- assessment_id: assembly
  area: graph
  topic: What supports the link from the alpha chain to arm assembly?
  outcome: supported
  summary: The arm fails to assemble in pf9-3. A shortened alpha chain associates
    with other subunits at the expected location. The structural contribution to assembly
    can therefore persist without the alpha motor domain. Toba and colleagues also
    detected intermediate and light chains in complexes lacking one motor domain.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - myster1997med
  - myster1999xml
  - i1chain2011xml
- assessment_id: speed
  area: graph
  topic: Does loss of I1 affect forward swimming?
  outcome: supported
  summary: With outer arms present, wild type and pf9-3 have very similar mean beat
    frequencies. The mean swimming speed of pf9-3 is less than half the wild-type
    value. The two lines with shortened alpha chains recover much of that speed. This
    supports a contribution of I1 to propulsion. Cells can still swim without it.
    The later table reuses earlier velocity data.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - myster1999xml
  - myster1999pdf
  - i1chain2011xml
- assessment_id: limits
  area: scope
  topic: How much of the speed difference can be ascribed to the stroke?
  outcome: supported
  summary: Wilson and colleagues observed a shorter recovery stroke in cells with
    one flagellum. Those cells rotated in place. The waveform comparison cannot establish
    how much the altered stroke changes forward speed in cells with two flagella.
    Force inferred from speed provides no independent test. The tracks establish whole-cell
    movement without isolating the contribution of a single motor.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - stroke2015xml
  - myster1999pdf
  - force1995med
  - swim2021pdf
findings: []
actions: []
links:
- research/motility-causal-sources-2026-12-26.json
- research/motility-causal-research-2026-12-26.md
- history/records/motility/2026-12-26T101439Z-codex-081a4d.yaml
- research/viscotaxis-causal-sources-2026-12-16.json
- research/gravitaxis-causal-sources-2026-12-16.json
limitations:
- The new graph describes one route to motility in a green alga. The existing overview
  of other routes is outside this assessment.
- A partial I1 complex can support substantial swimming. The comparison cannot isolate
  the force produced by one heavy chain.
- The waveform and forward speed measurements involve different cell states. The change
  in the recovery stroke is one possible contributor to the speed difference.
- Paired formats represent the same articles. Seven prior local registration receipts
  say pending. Registration of the other three objects is unverified.
tags:
- microbiology
- green-algae
- motility
```
