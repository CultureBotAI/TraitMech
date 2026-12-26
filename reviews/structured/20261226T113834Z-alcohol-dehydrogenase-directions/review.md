# Can both Zymomonas alcohol dehydrogenases catalyze both reactions?

- Review: 20261226T113834Z-alcohol-dehydrogenase-directions
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T11:31:00Z
- Finished UTC: 2026-12-26T11:38:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Zinc-dependent AdhA and iron-dependent AdhB each catalyze ethanol oxidation and acetaldehyde reduction. The two equations conserve atoms and charge. The ZM4 example has direct support, while the genome comparison distinguishes CP4 from ZM4.

## Scope And Provenance

Check all 17 edges, the two reference proteins, both directions of the reaction and the strain attribution.

Selection: The earlier graph grouped both enzymes under a domain on AdhB, showed only NADH as a product and conflated CP4 with ZM4.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 588b27944de5da347639e649c694605507ccdd9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000165 | data/traits/physiology/nad_dependent_alcohol_dehydrogenase_activity.yaml | maintained | NAD-dependent alcohol dehydrogenase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000165 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000165 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000165 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000165 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000165 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000165 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000165 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000165 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000165 | The two amended examples were checked against the archived protein entries. The incremental audit found zero findings in 612 uses. |
| ground nodes | passed | True | traitmech:000165 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000165 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000165 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000165 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000165 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000165 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000165 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000165 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000165 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000165 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000165 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000165 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000165 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000165 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000165 | The structural canonical example audit passed with ontology lookups disabled. Live NCBITaxon resolution was skipped. Both archived protein entries carry taxon 264203 and include ZM4 in the name. |
| candidate | passed | True | traitmech:000165 | All 30 excerpts match their local sources. The candidate passed round-trip validation, graph, predicate, snippet and discussion checks. Both protein entries match the cited strain taxon. |
| reaction balance | passed | True | traitmech:000165 | The five chemical forms in ChEBI balance for atoms and charge in both directions. The reaction identifiers and chemical participants agree with the archived AdhB reaction. The GO activity name matches GO:0004022. |
| protein snapshots | passed | True | traitmech:000165 | Only the two rows for this record changed. The native UniProt resolver used one archived JSON response per accession. The remaining inventory rows stayed unchanged. |
| product comparison | passed | True | traitmech:000165 | The page reproduces all 11 nodes, 17 edges and two protein examples. The record and priority indexes changed only for this trait. The graph coverage row counts one protein family and one reviewed label. |
| qc | passed | True | traitmech:000165 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000165 | The 93 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which activity does the phenotype cover?

identity: supported. Targets: traitmech:000165.

The cell produces an active NAD-dependent alcohol dehydrogenase. The nomenclature entry describes primary and secondary alcohol reactions. Ethanol illustrates the primary alcohol branch. The graph does not require one enzyme to accept every alcohol. An exact organism-level cross-reference remains open.

### Do both enzymes share a protein family?

grounding: supported. Targets: traitmech:000165.

The earlier graph placed both proteins under IPR001670. This domain occurs on AdhB alone. The reviewed entries and sequence studies distinguish the two gene products. IPR039697 is a family on AdhB. IPR002328 is a conserved site on AdhA and cannot identify the whole protein. A reviewed label preserves that distinction.

### How do the measurements support all four enzyme assignments?

graph: supported. Targets: traitmech:000165.

Table 2 gives separate positive measurements of ethanol oxidation and acetaldehyde reduction for both purified enzymes. The figure caption identifies the direction of each comparison. Both proteins enable both activities. A difference between measured rates cannot support treating either direction as exclusive to one enzyme.

### Which reaction identifiers apply to this example?

graph: supported. Targets: traitmech:000165.

The reviewed AdhB entry identifies RHEA:25291 as ethanol oxidation and RHEA:25292 as acetaldehyde reduction. Both directions cite the purification paper. The AdhA entry lists generic equations, so the specific AdhA assignments rely on Table 2. The two enzymes can share the same reaction nodes.

### What happens to the coenzyme and the proton?

evidence: supported. Targets: traitmech:000165.

Ethanol and oxidized NAD yield acetaldehyde, reduced NAD and a proton. Reversing the reaction consumes the proton and regenerates oxidized NAD. The ionic forms carry a total charge of minus one on each side. The balanced equation provides no evidence of proton transport.

### Which evidence applies to ZM4?

scope: supported. Targets: traitmech:000165.

The structure paper names both ZM4 enzymes. Its structures cover enzyme II. The genome study distinguishes CP4 from ZM4 even though the protein entries group their names. The purification paper includes ZM4 and ZM6. The strain and species examples therefore overlap, and the accessions represent ZM4 without identifying each historical preparation.

### Is simultaneous cycling required?

scope: supported. Targets: traitmech:000165.

The proposed redox cycle assigns opposite directions to the isoenzymes. The measurements establish catalytic capacity in both directions. They do not require simultaneous turnover or establish fixed fractions of cellular flux.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| nomenclature | source:iubmb:ec-1-1-1-1-html; https://iubmb.qmul.ac.uk/enzyme/EC1/1/1/1.html — IUBMB EC 1.1.1.1, reactions 1 and 2. | supports | The general function covers primary and secondary alcohols. The products differ between these reaction classes. |
| activities | doi:10.1111/j.1432-1033.1986.tb09366.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=2935393&amp;retmode=xml — Neale et al., abstract, PMID 2935393. | supports | The authors distinguish zinc-associated ZADH-1 and iron-associated ZADH-2. The relative activities depend on the reaction direction. |
| neale1986 | doi:10.1111/j.1432-1033.1986.tb09366.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1986.tb09366.x — Neale et al., pp. 119–120 and 122, Figure 2 and Table 2. | supports | The paper names ZM4 and ZM6. Both rows for purified enzymes have positive entries for ethanol oxidation and acetaldehyde reduction. Estimated contributions to extract activity appear separately. |
| adhia | doi:10.1128/jb.172.5.2491-2497.1990; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=2185223&amp;retmode=xml — PMID 2185223, abstract. | supports | The adhA sequence identifies enzyme I as a member of a zinc alcohol dehydrogenase family. |
| adhib | doi:10.1128/jb.169.6.2591-2597.1987; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=3584063&amp;retmode=xml — PMID 3584063, abstract. | supports | The authors associate adhB with enzyme II. That assignment alone cannot establish identity of an isolate. |
| structure | doi:10.1016/j.jmb.2011.01.045; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=21295587&amp;retmode=xml — PMID 21295587, abstract. | supports | The paper names ZM4 and identifies both metal dependencies. Only enzyme II was examined structurally with NAD+. |
| strains | doi:10.1128/genomea.00845-13; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24407627&amp;retmode=xml — PMID 24407627, abstract. | supports | The genome comparison distinguishes CP4 from ZM4 despite the names grouped in the protein records. |
| coupling | doi:10.1016/s0014-5793(02)02923-x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=12095609&amp;retmode=xml — PMID 12095609, abstract. | supports | The authors propose a cycle with different roles for the two enzymes. The proposal does not establish an obligatory cycle. |
| adhbref | source:uniprot:p0dja2-json; https://rest.uniprot.org/uniprotkb/P0DJA2.json — UniProtKB P0DJA2, entry 67, sequence 1. | supports | ZMO1596 encodes AdhB. The entry cites PMID 2935393 for RHEA:25290 and identifies RHEA:25291 for oxidation and RHEA:25292 for reduction. It lists all five chemical participants. |
| adharef | source:uniprot:p20368-json; https://rest.uniprot.org/uniprotkb/P20368.json — UniProtKB P20368, entry 162, sequence 2. | supports | ZMO1236 encodes AdhA. The general alcohol equations lack the ethanol-specific cross-reference. Direct ethanol evidence comes from the purified enzyme study. |
| ironfamview | source:interpro:ipr039697-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR039697 — InterPro IPR039697, type and description. | supports | AdhB belongs to this iron-type family. The family description supplies the reversible reaction. The family also includes proteins with other substrates. |
| fegld | source:interpro:ipr001670-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001670/ — InterPro IPR001670, type and cross-references on the proteins. | supports | Only AdhB carries this domain. The original shared node assigned it to both proteins. |
| zincsite | source:interpro:ipr002328-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002328/ — InterPro IPR002328, type and cross-reference on AdhA. | supports | A conserved site fails to identify the whole zinc-dependent enzyme. The graph retains a reviewed label for AdhA. |
| metpo | METPO 2026-06-12; Pinned METPO terms 1000059 | supports | The organismal phenotype retains its physiological parent. Molecular function alone does not describe the phenotype. |
| chebi | CHEBI 254; Pinned CHEBI terms 15343, 15378, 16236, 57540, 57945 | supports | The formulas and charges of acetaldehyde, hydron, ethanol, NAD(1−) and NADH(2−) give the same total atoms and charge on each side of the reaction. |
| go | GO releases/2026-07-26; Pinned GO terms 0004022 | supports | The NAD-dependent molecular function encompasses the two directions illustrated by the ethanol reaction. |

## Limits And Additional Notes

- One paper was examined in full-text form alongside its abstract. Five further papers were checked at abstract level. The table was checked against the original PDF text. Raw measurements were unavailable for this review.
- The ZM4 accessions are representative. Their identity with each historical preparation remains unverified. The species and strain examples overlap.
- The graph models ethanol. The measurements do not establish a universal substrate range, simultaneous cycling or in vivo flux fractions.
- Local catalog queries returned no matches. A historical receipt for the full paper records a local import with publication pending. Current registration of other sources remains unverified. No remote requests were made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T113834Z-alcohol-dehydrogenase-directions
kind: record
repository: CultureBotAI/TraitMech
title: Can both Zymomonas alcohol dehydrogenases catalyze both reactions?
started_at: '2026-12-26T11:31:00Z'
finished_at: '2026-12-26T11:38:34Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the two purified enzyme rows with the gene
    and protein annotations and checked atom and charge balance against the archived
    chemical formulas.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Zinc-dependent AdhA and iron-dependent AdhB each catalyze ethanol oxidation
  and acetaldehyde reduction. The two equations conserve atoms and charge. The ZM4
  example has direct support, while the genome comparison distinguishes CP4 from ZM4.
scope:
  description: Check all 17 edges, the two reference proteins, both directions of
    the reaction and the strain attribution.
  selection: The earlier graph grouped both enzymes under a domain on AdhB, showed
    only NADH as a product and conflated CP4 with ZM4.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000165
  exclusions:
  - target: Identification of each historical preparation
    reason: The purification report covers two strains without an accession for every
      preparation.
  - target: Flux and secondary alcohol specificity
    reason: The purified ethanol measurements cannot establish rates in living cells
      or substrate ranges across the entire class.
source:
  git_revision: 588b27944de5da347639e649c694605507ccdd9b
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
  - path: app/dashboard/priority.html
    sha256: dcab935db3f2b7de22195e677d75b362a37c5ec43ff11aec43f0d159fb7ff195
    role: context
  - path: app/dashboard/priority.json
    sha256: 9888829b54522f158e71b52ec4d073b2e6aee5020ab71b031d2839698d478ec5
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
    sha256: f5c5bc970797e2a9a99651f83bf80add4e431503635004d0e83bc4c7c8628f6f
    role: context
  - path: data/traits/physiology/nad_dependent_alcohol_dehydrogenase_activity.yaml
    sha256: db8220c4aaf29548bb55bc265db4b9e8cffa9957018de1ef6913013371cf3d4a
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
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
  - path: history/records/nad_dependent_alcohol_dehydrogenase_activity/2026-09-12T101228Z-codex-911649.yaml
    sha256: 5dd4320391653b9f4e08db47505e6de7f4da004ca6d380ad8f1a989773be1a40
    role: context
  - path: history/records/nad_dependent_alcohol_dehydrogenase_activity/2026-09-12T103956Z-codex-fa4214.yaml
    sha256: 4c52c7c4371acdf98be59b9f093e69cc93cbb40f2153241132d353999a2d1ff7
    role: context
  - path: history/records/nad_dependent_alcohol_dehydrogenase_activity/2026-12-26T113244Z-codex-be0067.yaml
    sha256: 69e72bd31897eafa92bfbc782359e96468a3cddcf57589d5a09f598b2525a60c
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
    sha256: a04fe095f80b9eb8d7aa8963f2d8c39b9fb92532832045672142ad42b0909667
    role: context
  - path: pages/category/ecology.html
    sha256: 598545e378d08c3be881a2933be5b20a5cf84246367c0270f9cf7f21461324f6
    role: context
  - path: pages/category/environment.html
    sha256: 234c3479b039cd5aa4ce315d2e9d43b938130162ac82e754c9f14a66d1a84750
    role: context
  - path: pages/category/genomics.html
    sha256: fd996ae01dc2916980e75bdf160fe9426215722736ca3d724fe793b7baa8d523
    role: context
  - path: pages/category/metabolism.html
    sha256: f0fec01267ba7c49211b0bb613d716745a9cb547945923d92b9875271cea06a0
    role: context
  - path: pages/category/morphology.html
    sha256: cd717a1d93a999a7c00e2ade3216fb1aed2b54467b1f6685fac7ee896d726d54
    role: context
  - path: pages/category/observation.html
    sha256: 6a74a3c55805a523aece2d42a20db3f0f121465e1a412d4acdfecf5d9059fed1
    role: context
  - path: pages/category/other.html
    sha256: 9555c9afa37fb382bb8bff6e03d7c6ec0c6c906346e9150bd3654c805ae3a990
    role: context
  - path: pages/category/physiology.html
    sha256: f34d42ccdc4a3bf9bc62399fd1036e192b61d47d83a093ae918e3446772610a0
    role: context
  - path: pages/category/quantitative_property.html
    sha256: a48b85b2632062dad0ac7b2893562264cfa04fc42cdc80a28fc1ad7f7b77bc95
    role: context
  - path: pages/category/upper.html
    sha256: 5091dd53ebfd45aec203c99a319d6d6f0806b833d2ce100f510a16a757802720
    role: context
  - path: pages/data/traits.json
    sha256: 654e6a0bf608fb96e2fd329c2cbd8f391466a62c279355a44b211660b53fa4bf
    role: context
  - path: pages/graph.html
    sha256: ddb382f029df9996112983641f0d5ea304a97067fd540d1694304285a1064db4
    role: context
  - path: pages/index.html
    sha256: a3ac33c2e5bb3894e93e2069e91c28c2de34bd3e2f11b2b6bba3511a512e6a31
    role: context
  - path: pages/map.html
    sha256: 40504e96efdf2b576a98a37f72abfd36af4236c7f84897e82d02537312ed845a
    role: context
  - path: pages/sequence-map.html
    sha256: e6f9d42dcc0726927f640ffce4f26f5107ae7222cd394d35fd829ee3a5ada59e
    role: context
  - path: pages/traits/physiology/nad_dependent_alcohol_dehydrogenase_activity.html
    sha256: b44dca2d7a732375027a85370427f6c181234512a976ab7830c87730cd261a69
    role: context
  - path: pages/umap.html
    sha256: 7e00fade48039c19c5a395d0e3dfd030ced275f428057ec660c9daef7f18268d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e6aa04ba17eb40e029b71942ac77ab5949a86b5d8c350454cb38d3aecebe99bc
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: cb3192aa17a012d37b94fa1bc6afc8ef21b011bfcaac56785f657921a975d249
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e827959b57901229e1ecc4da0b25f25fb9daa109074b22d5d044214c821668a5
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 28083b65817c779b75c0ec82ba2ba8e90bee2e30b9989bf62b9846ffd2eb8fac
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 3d222681f87161c525b4b7b08511e493256b72b02280e331a66297fc22e1473f
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f4f83bf94c2e309417f50a6d34d5ca6fbd53dc3088ca416b6f2996fd6537b2d
    role: context
  - path: research/nad_dependent_alcohol_dehydrogenase_activity-causal-research-2026-12-26.md
    sha256: ca0309fef78a4a83728b57eaf20a5dc16ace1d8a5c393160512e965186fc2a3f
    role: context
  - path: research/nad_dependent_alcohol_dehydrogenase_activity-causal-sources-2026-12-26.json
    sha256: a34891f8de7a4ac1d48a97f200641745381b5ce7fcec88b60e6610d4f2e43f60
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_nad_dependent_alcohol_dehydrogenase_activity_trait.py
    sha256: bd0ba1f492aac7da13a7966ef48628efce80b0d70b90c2ff7bb8bff3927716a4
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
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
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
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_ground_causal_nodes.py
    sha256: ffabd715356cac3873189ab2382678404bcbcb44152b63ad61117c27c4c5d1fd
    role: context
  - path: tests/test_ground_causal_predicates.py
    sha256: 2263b2ac30e309f775341ec0e7c527a4fb61dede0bdf96592aaafdc07f40bb16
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
  path: data/traits/physiology/nad_dependent_alcohol_dehydrogenase_activity.yaml
  target_id: traitmech:000165
  label: NAD-dependent alcohol dehydrogenase activity
  ownership_note: Distinguish the two reaction directions and the corresponding cofactor
    states. Check which measurements and accessions apply to each alcohol dehydrogenase.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The two amended examples were checked against the archived protein entries.
    The incremental audit found zero findings in 612 uses.
  target_ids:
  - traitmech:000165
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000165
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000165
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
  - traitmech:000165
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
  - traitmech:000165
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 321 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation and guarded writes.
  target_ids:
  - traitmech:000165
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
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
  - traitmech:000165
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000165
  command: just validate-strict data/traits/physiology/nad_dependent_alcohol_dehydrogenase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    Live NCBITaxon resolution was skipped. Both archived protein entries carry taxon
    264203 and include ZM4 in the name.
  target_ids:
  - traitmech:000165
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All 30 excerpts match their local sources. The candidate passed round-trip
    validation, graph, predicate, snippet and discussion checks. Both protein entries
    match the cited strain taxon.
  target_ids:
  - traitmech:000165
  command: .venv/bin/python .temp/causal-20261210/alcohol-pair-m5-v1662/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reaction-balance
  name: reaction balance
  status: passed
  required: true
  summary: The five chemical forms in ChEBI balance for atoms and charge in both directions.
    The reaction identifiers and chemical participants agree with the archived AdhB
    reaction. The GO activity name matches GO:0004022.
  target_ids:
  - traitmech:000165
  command: .venv/bin/python .temp/causal-20261210/alcohol-pair-m5-v1662/terms.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-snapshots
  name: protein snapshots
  status: passed
  required: true
  summary: Only the two rows for this record changed. The native UniProt resolver
    used one archived JSON response per accession. The remaining inventory rows stayed
    unchanged.
  target_ids:
  - traitmech:000165
  command: .venv/bin/python .temp/causal-20261210/alcohol-pair-m5-v1662/local_protein.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The page reproduces all 11 nodes, 17 edges and two protein examples. The
    record and priority indexes changed only for this trait. The graph coverage row
    counts one protein family and one reviewed label.
  target_ids:
  - traitmech:000165
  command: .venv/bin/python .temp/causal-20261210/alcohol-pair-m5-v1662/verify_products.py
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
  - traitmech:000165
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 93 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000165
  command: .venv/bin/python .temp/causal-20261210/alcohol-pair-m5-v1662/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: nomenclature
  kind: authority
  reference: source:iubmb:ec-1-1-1-1-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC1/1/1/1.html — IUBMB EC 1.1.1.1, reactions
    1 and 2.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: The general function covers primary and secondary alcohols. The products
    differ between these reaction classes.
  snapshot_sha256: a8e94eb8bf52faeaf6dfc96df314c4f461739d38bd28a93607df630c3b131510
- evidence_id: activities
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1986.tb09366.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2935393&retmode=xml
    — Neale et al., abstract, PMID 2935393.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: The authors distinguish zinc-associated ZADH-1 and iron-associated ZADH-2.
    The relative activities depend on the reaction direction.
  snapshot_sha256: 10c90af21ba36d53b5a54c8fefdb06c98114aef3a0f8b9083cf5553e6ec26b71
- evidence_id: neale1986
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1986.tb09366.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1986.tb09366.x
    — Neale et al., pp. 119–120 and 122, Figure 2 and Table 2.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: The paper names ZM4 and ZM6. Both rows for purified enzymes have positive
    entries for ethanol oxidation and acetaldehyde reduction. Estimated contributions
    to extract activity appear separately.
  snapshot_sha256: d44396ec852728e20ea8aadfb8cdf9fd8fc58ddede9438707ff0c62fc0d410f9
- evidence_id: adhia
  kind: primary_source
  reference: doi:10.1128/jb.172.5.2491-2497.1990
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2185223&retmode=xml
    — PMID 2185223, abstract.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: The adhA sequence identifies enzyme I as a member of a zinc alcohol dehydrogenase
    family.
  snapshot_sha256: d0f689fb2d0210a5d541f9bd84300f8bd0977fb379d8f3559114c59d9eefb1ba
- evidence_id: adhib
  kind: primary_source
  reference: doi:10.1128/jb.169.6.2591-2597.1987
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=3584063&retmode=xml
    — PMID 3584063, abstract.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: The authors associate adhB with enzyme II. That assignment alone cannot
    establish identity of an isolate.
  snapshot_sha256: 922810ad6fdf1697a0a95ab49ffc4a929a162e19cf00943fcd77edea9541e3c4
- evidence_id: structure
  kind: primary_source
  reference: doi:10.1016/j.jmb.2011.01.045
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21295587&retmode=xml
    — PMID 21295587, abstract.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: The paper names ZM4 and identifies both metal dependencies. Only enzyme
    II was examined structurally with NAD+.
  snapshot_sha256: 33f4ce557e8be0dee77c23afe8bec981c2ad68575cd9a4bce1560032575a90fd
- evidence_id: strains
  kind: primary_source
  reference: doi:10.1128/genomea.00845-13
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24407627&retmode=xml
    — PMID 24407627, abstract.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: The genome comparison distinguishes CP4 from ZM4 despite the names grouped
    in the protein records.
  snapshot_sha256: 9224f674e1c40c176d049a73bc56a9ed9e877bcc1459a33bcb6fd1186d46c758
- evidence_id: coupling
  kind: primary_source
  reference: doi:10.1016/s0014-5793(02)02923-x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=12095609&retmode=xml
    — PMID 12095609, abstract.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: The authors propose a cycle with different roles for the two enzymes. The
    proposal does not establish an obligatory cycle.
  snapshot_sha256: 3b3bec38663b0bc2ab6e7fbb9dd1c0f6d4a90b164d714d4ad3d76e7a1ca7be8f
- evidence_id: adhbref
  kind: database
  reference: source:uniprot:p0dja2-json
  locator: https://rest.uniprot.org/uniprotkb/P0DJA2.json — UniProtKB P0DJA2, entry
    67, sequence 1.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: ZMO1596 encodes AdhB. The entry cites PMID 2935393 for RHEA:25290 and identifies
    RHEA:25291 for oxidation and RHEA:25292 for reduction. It lists all five chemical
    participants.
  snapshot_sha256: 70fbce30a16c2cabf4e81c2ac41c44abc553ceddeb215fd34f8d57f9093781d2
- evidence_id: adharef
  kind: database
  reference: source:uniprot:p20368-json
  locator: https://rest.uniprot.org/uniprotkb/P20368.json — UniProtKB P20368, entry
    162, sequence 2.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: ZMO1236 encodes AdhA. The general alcohol equations lack the ethanol-specific
    cross-reference. Direct ethanol evidence comes from the purified enzyme study.
  snapshot_sha256: 984a52e99ddf1fdc67ef17d2d57c9bc885d2e8c940d181f2374d4534b357de1e
- evidence_id: ironfamview
  kind: database
  reference: source:interpro:ipr039697-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR039697 — InterPro
    IPR039697, type and description.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: AdhB belongs to this iron-type family. The family description supplies
    the reversible reaction. The family also includes proteins with other substrates.
  snapshot_sha256: 5377329307a0fa8122b2e52a03b5604a79540dce5e63eea79bd6a21bc2af0d08
- evidence_id: fegld
  kind: database
  reference: source:interpro:ipr001670-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001670/ — InterPro
    IPR001670, type and cross-references on the proteins.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: Only AdhB carries this domain. The original shared node assigned it to
    both proteins.
  snapshot_sha256: ca39838f98fd4a71ee2cbbcde6bda17ee4228ced6323a4457c2c50a387738fd1
- evidence_id: zincsite
  kind: database
  reference: source:interpro:ipr002328-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002328/ — InterPro
    IPR002328, type and cross-reference on AdhA.
  accessed_at: '2026-12-26T11:33:10Z'
  support: supports
  summary: A conserved site fails to identify the whole zinc-dependent enzyme. The
    graph retains a reviewed label for AdhA.
  snapshot_sha256: a34f9efb5da7ce0bb382b259d33ddea99a1aee148c3b53c77a025d79ea73aabd
- evidence_id: metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: Pinned METPO terms 1000059
  accessed_at: '2026-12-26T11:31:01Z'
  support: supports
  summary: The organismal phenotype retains its physiological parent. Molecular function
    alone does not describe the phenotype.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: chebi
  kind: authority
  reference: CHEBI 254
  locator: Pinned CHEBI terms 15343, 15378, 16236, 57540, 57945
  accessed_at: '2026-12-26T11:31:01Z'
  support: supports
  summary: The formulas and charges of acetaldehyde, hydron, ethanol, NAD(1−) and
    NADH(2−) give the same total atoms and charge on each side of the reaction.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: go
  kind: authority
  reference: GO releases/2026-07-26
  locator: Pinned GO terms 0004022
  accessed_at: '2026-12-26T11:31:01Z'
  support: supports
  summary: The NAD-dependent molecular function encompasses the two directions illustrated
    by the ethanol reaction.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: phenotype
  area: identity
  topic: Which activity does the phenotype cover?
  outcome: supported
  summary: The cell produces an active NAD-dependent alcohol dehydrogenase. The nomenclature
    entry describes primary and secondary alcohol reactions. Ethanol illustrates the
    primary alcohol branch. The graph does not require one enzyme to accept every
    alcohol. An exact organism-level cross-reference remains open.
  target_ids:
  - traitmech:000165
  evidence_ids:
  - nomenclature
  - go
  - metpo
- assessment_id: proteins
  area: grounding
  topic: Do both enzymes share a protein family?
  outcome: supported
  summary: The earlier graph placed both proteins under IPR001670. This domain occurs
    on AdhB alone. The reviewed entries and sequence studies distinguish the two gene
    products. IPR039697 is a family on AdhB. IPR002328 is a conserved site on AdhA
    and cannot identify the whole protein. A reviewed label preserves that distinction.
  target_ids:
  - traitmech:000165
  evidence_ids:
  - adhia
  - adhib
  - adharef
  - adhbref
  - ironfamview
  - fegld
  - zincsite
- assessment_id: activity
  area: graph
  topic: How do the measurements support all four enzyme assignments?
  outcome: supported
  summary: Table 2 gives separate positive measurements of ethanol oxidation and acetaldehyde
    reduction for both purified enzymes. The figure caption identifies the direction
    of each comparison. Both proteins enable both activities. A difference between
    measured rates cannot support treating either direction as exclusive to one enzyme.
  target_ids:
  - traitmech:000165
  evidence_ids:
  - activities
  - neale1986
  - structure
- assessment_id: direction
  area: graph
  topic: Which reaction identifiers apply to this example?
  outcome: supported
  summary: The reviewed AdhB entry identifies RHEA:25291 as ethanol oxidation and
    RHEA:25292 as acetaldehyde reduction. Both directions cite the purification paper.
    The AdhA entry lists generic equations, so the specific AdhA assignments rely
    on Table 2. The two enzymes can share the same reaction nodes.
  target_ids:
  - traitmech:000165
  evidence_ids:
  - adhbref
  - adharef
  - neale1986
  - nomenclature
- assessment_id: balance
  area: evidence
  topic: What happens to the coenzyme and the proton?
  outcome: supported
  summary: Ethanol and oxidized NAD yield acetaldehyde, reduced NAD and a proton.
    Reversing the reaction consumes the proton and regenerates oxidized NAD. The ionic
    forms carry a total charge of minus one on each side. The balanced equation provides
    no evidence of proton transport.
  target_ids:
  - traitmech:000165
  evidence_ids:
  - adhbref
  - chebi
  - nomenclature
- assessment_id: strainscope
  area: scope
  topic: Which evidence applies to ZM4?
  outcome: supported
  summary: The structure paper names both ZM4 enzymes. Its structures cover enzyme
    II. The genome study distinguishes CP4 from ZM4 even though the protein entries
    group their names. The purification paper includes ZM4 and ZM6. The strain and
    species examples therefore overlap, and the accessions represent ZM4 without identifying
    each historical preparation.
  target_ids:
  - traitmech:000165
  evidence_ids:
  - strains
  - structure
  - neale1986
  - adharef
  - adhbref
- assessment_id: flux
  area: scope
  topic: Is simultaneous cycling required?
  outcome: supported
  summary: The proposed redox cycle assigns opposite directions to the isoenzymes.
    The measurements establish catalytic capacity in both directions. They do not
    require simultaneous turnover or establish fixed fractions of cellular flux.
  target_ids:
  - traitmech:000165
  evidence_ids:
  - coupling
  - activities
  - neale1986
findings: []
actions: []
links:
- research/nad_dependent_alcohol_dehydrogenase_activity-causal-sources-2026-12-26.json
- research/nad_dependent_alcohol_dehydrogenase_activity-causal-research-2026-12-26.md
- history/records/nad_dependent_alcohol_dehydrogenase_activity/2026-12-26T113244Z-codex-be0067.yaml
limitations:
- One paper was examined in full-text form alongside its abstract. Five further papers
  were checked at abstract level. The table was checked against the original PDF text.
  Raw measurements were unavailable for this review.
- The ZM4 accessions are representative. Their identity with each historical preparation
  remains unverified. The species and strain examples overlap.
- The graph models ethanol. The measurements do not establish a universal substrate
  range, simultaneous cycling or in vivo flux fractions.
- Local catalog queries returned no matches. A historical receipt for the full paper
  records a local import with publication pending. Current registration of other sources
  remains unverified. No remote requests were made.
tags:
- microbiology
- physiology
- alcohol-dehydrogenase
```
