# What do kinetocyst filaments tell us about ejection?

- Review: 20261226T203426Z-kinetocyst-filaments
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T20:24:14Z
- Finished UTC: 2026-12-26T20:34:26Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Wan and Suzaki identify Raphidocystis contractilis under its former name. They report ring expansion during ejection and detect MVP on filaments. The origin of the stock, the match to RAC-MVP1 and the cause of release remain unresolved.

## Scope And Provenance

Check the species example, filament structure, antibody evidence and possible drivers of ejection.

Selection: The previous review left the species example pending a culture history. The meeting record identifies the predator independently of a stock accession.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1f087c1231165b7634510ca0b7cda2b8ef84ce53.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000687 | data/traits/physiology/kinetocyst_discharge.yaml | maintained | kinetocyst discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000687 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000687 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000687 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000687 | The incremental audit reused the checked inventory. The reviewed record adds no graph protein or protein example. The unreviewed accession appears in the open discussion only. |
| ground nodes | passed | True | traitmech:000687 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000687 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000687 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000687 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000687 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000687 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000687 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000687 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000687 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000687 | The dashboard reflects the new curation timestamp and 963 records with graphs. |
| focused tests | passed | True | traitmech:000687 | All 363 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000687 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000687 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000687 | The structural canonical example audit passed with live resolution disabled. The local taxonomy comparison is recorded separately. |
| discussion and provenance tests | passed | True | traitmech:000687 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000687 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The definition, hierarchy and original evidence excerpts are unchanged. |
| source check | passed | True | traitmech:000687 | Matched the feeding and structural passages in the meeting abstract and the transport passage in Europe PMC. Checked the separate sequence and strain annotations and the scope of the 2002 metadata. |
| product comparison | passed | True | traitmech:000687 | The example and excerpts appear on the record page. The discussion index reflects the new question and references. The graph audit remained unchanged. |
| qc | passed | True | traitmech:000687 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000687 | The 119 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000687 | The added species label matches the NCBI Taxonomy ontology from 12 July 2026. All 949 example IDs resolved. The same 91 label warnings occur on other records before and after this change. |
| Corpus priority tests | failed | False | traitmech:000687 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000687 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the kinetocyst row changed, and it still requires a graph. |

## Scientific And Domain Assessments

### Which event defines the trait?

identity: supported. Targets: traitmech:000687.

The meeting account describes the contents spreading outside the organelle during ejection. Movement of intact kinetocysts and shortening of cell projections are distinct events.

### Which organism bears the phenotype?

grounding: supported. Targets: traitmech:000687.

The primary observation and both name authorities support a species example for Raphidocystis contractilis. The ciliate is prey.

### Which culture was observed?

scope: unknown. Targets: traitmech:000687.

The authors provide a species name. The pond reports and the RAC1 sequence annotation refer to other observations. A shared species name cannot identify a stock.

### Does the accession identify the antibody target?

evidence: unknown. Targets: traitmech:000687.

The species and protein name make this a plausible match. The account of antibody labelling gives no accession or direct link to the sequence. The title of a sequence citation cannot verify this match.

### What causes release?

graph: unknown. Targets: traitmech:000687.

The evidence shows where the filaments attach and where MVP was detected. It leaves the direction of force open. The prior quotation about discharge during feeding could not be independently rechecked from the available metadata.

## Findings

### release: The cause of kinetocyst discharge remains open

major / open / confirmed; issue key: kinetocyst-discharge-ejection-driver.

No checked source establishes that ring expansion moves the contents or that the labelled protein causes ejection. The link between the observed organism and the stock named in the sequence record is unresolved.

## Recommended Actions And Acceptance Checks

### trace-release

Look for direct evidence of a physical or molecular cause of release in the observed organism.

- Verify that the proposed cause precedes and accounts for outward movement of the contents. Distinguish recognition and intact organelle transport from ejection.
- For a protein claim, verify the link to a specific sequence and a functional role in release. Restrict any strain claim to a documented stock.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/kinetocyst_discharge.yaml; Definition, examples and the second discussion | supports | The class requires material to pass from a kinetocyst to the exterior. Its identifier, proposed status, phenotype parent and original definition remain unchanged. |
| prior | reviews/structured/20261226T092127Z-kinetocyst-ring-expansion/review.yaml; Ring expansion and culture provenance | context_only | The previous review left the example open pending culture provenance. The newer assessment separates a species observation from the provenance of a particular stock. |
| species | https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf; O-BPA06, pp. 11–12, title and account of feeding | supports | The heliozoan Raphidiophrys contractilis bears the kinetocysts. It ejects material as it captures the ciliate Tetrahymena thermophila. The poster entry on p. 15 refers to this contribution. |
| ring | https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf; O-BPA06, p. 12, structure and ejection | supports | In isolated kinetocysts the filaments connect to a ring around the cores. Ring expansion accompanies spreading of the contents during feeding. The authors give no timing that would establish which change leads. |
| protein | https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf; O-BPA06, p. 12, last two sentences | supports | The antibody signal localizes to filaments. The authors propose a role in recognition. They give no accession, strain or functional demonstration that the labelled protein drives ejection. |
| sequence | https://www.uniprot.org/uniprotkb/A0A3G9DX28/entry; Gene, submitted name, first reference and EMBL cross-reference | context_only | The unreviewed entry links RAC-MVP1 to RAC1 and LC310985. The sequence citation mentions glucan binding and capture. The abstract does not connect the antibody to this sequence. |
| taxa | NCBI Taxonomy ontology 2026-07-12; NCBITaxon:2792838 and NCBITaxon:5911 | supports | The names of the predator resolve to a species in Centroplasthelida. The prey resolves to a separate species in Ciliophora. |
| name | https://rest.uniprot.org/taxonomy/2792838.json; Taxonomy entry 2792838, synonym and accepted name | supports | UniProt Taxonomy independently lists Raphidiophrys contractilis under Raphidocystis contractilis. |
| pond | doi:10.1111/j.1550-7408.1995.tb01581.x; 1995 species description, abstract | context_only | The description traces a culture to a pond in Hiroshima and reports axopodial contraction. It cannot establish that the authors of the 2020 discharge study used that culture. |
| intact | DOI:10.1515/znc-1976-3-418; Bardele, Europe PMC abstract, PMID 134561 | context_only | The author describes an attached organelle moving along an axopodium and proposes a role for the attachment domain in preventing premature release. |
| motion | https://protistology.jp/journal/jjp38/007-108.pdf; Khan, Arikawa and Suzaki (2005), printed p. 44, PDF p. 38 | context_only | The culture has a pond origin. The report describes slower organelle movement, with no direct measurement of the ejection of its contents. |
| tubulin | doi:10.4467/16890027ap.20.001.12157; Ikeda et al., captions for Figs. 1 and 6 | context_only | The authors identify kinetocysts separately from regions of weak tubulin staining. The change followed in the paper is contraction of a cell projection. |
| metadata | DOI:10.1078/0932-4739-00847; Crossref title and DOI, original definition source | context_only | The article title identifies the species and food capture. The archived entry lacks the abstract needed to recheck the original quotation. |
| archive | Archived local sources and library catalog; Organism, organelle, protein and sequence names and identifiers | unknown | The protein search found the taxon query and the meeting abstract. No accessible primary text connected the sequence to discharge or identified the cause of ring expansion. |

## Limits And Additional Notes

- The meeting abstract names the predator and prey. It gives no culture accession or sequence identifier. The poster and talk refer to the same work.
- The RAC1 annotation belongs to a nucleotide sequence. The 2017 paper was available here only as a bibliographic reference in UniProtKB.
- The Crossref record for the 2002 article contains no abstract. Its existing quotation retains the original review as provenance.
- Filament attachment and ring expansion do not establish the direction of force. Antibody labelling alone cannot identify a trigger.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T203426Z-kinetocyst-filaments
kind: record
repository: CultureBotAI/TraitMech
title: What do kinetocyst filaments tell us about ejection?
started_at: '2026-12-26T20:24:14Z'
finished_at: '2026-12-26T20:34:26Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator reread the meeting abstract, compared the labelled
    structure with the sequence annotation and checked the generated record and taxonomy.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Wan and Suzaki identify Raphidocystis contractilis under its former name.
  They report ring expansion during ejection and detect MVP on filaments. The origin
  of the stock, the match to RAC-MVP1 and the cause of release remain unresolved.
scope:
  description: Check the species example, filament structure, antibody evidence and
    possible drivers of ejection.
  selection: The previous review left the species example pending a culture history.
    The meeting record identifies the predator independently of a stock accession.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000687
  exclusions:
  - target: Full 2002 and 2017 articles
    reason: Only metadata for these articles were available in the checked material.
  - target: Other organelles and traits
    reason: The comparison studies inform the boundary of this record only.
source:
  git_revision: 1f087c1231165b7634510ca0b7cda2b8ef84ce53
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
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
    sha256: a4dad101f9b2e05ac01c573fb291dae8e6dd4a90f8c780b08a958bb6256186e4
    role: context
  - path: app/dashboard/priority.html
    sha256: 7446ac461ea7287476c777642bb82d3ccb10aa1c6ec0bd3b12e5df7ed4768be9
    role: context
  - path: app/dashboard/priority.json
    sha256: 80d57b4e44a7f0d947aaa59dff42f173eef83907512985a4ea4549a2d13d5aad
    role: context
  - path: app/discussions/data.js
    sha256: b7f1a34926c54c49762eaa8f7b979ecf87c72085f1a651c497360ee00585d77c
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
    sha256: c0277e989a64cd45ca11798c2dda7b61e82bfe73b37fca8db5bc0efc2f6a0229
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
    role: context
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: 10cda5738e472d2121fc8296a433362979634a734cc928adbacaf0531d8fbbad
    role: context
  - path: data/traits/physiology/kinetocyst_discharge.yaml
    sha256: a62eed7064504f8b445a730431361084d5ef534585e9687ee3d5f588f1e51040
    role: target
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 01fa93d47af8678cb058c0b4e4218978b7efc8c487bd2ce4c8ca29aa36038bd4
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 5cd6d3ea4a4cd13b9b3896d549bb1229960602c780087d56c60a073103310902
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/kinetocyst_discharge/2026-10-10T040828Z-codex-84fa36.yaml
    sha256: 4fddebe2ab6f3f557f954d11c4a83ad3f4c715e6523585ad660fb2804477992c
    role: context
  - path: history/records/kinetocyst_discharge/2026-12-26T091606Z-codex-c3e3d8.yaml
    sha256: 8e0a812092766a64ebad8ff48fa0d5b96b9ec19f2bc24aa191b7ec8993b2b226
    role: context
  - path: history/records/kinetocyst_discharge/2026-12-26T202906Z-codex-e70229.yaml
    sha256: 3a90a50b85e7a93977ff31a00e4f4b0dd99b4e56daa523e28f4400f5c2b508fe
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
    sha256: 07f308dd5ca4a4f09a337a9422a64713707ccd17b3ff0caed20260d258f52ab9
    role: context
  - path: pages/category/ecology.html
    sha256: 4c6a9bca1b12310df662623c938e4f00d11d861f964db0a2bc805b66f346b2a6
    role: context
  - path: pages/category/environment.html
    sha256: a3858be147b3387ce1a35b66bab4926db722736ff225537f5505e6b00e56ae0c
    role: context
  - path: pages/category/genomics.html
    sha256: 3ae50632fef9c832bde06b6866d0c0677551eeb465d430d4bdde438a93e68f76
    role: context
  - path: pages/category/metabolism.html
    sha256: 47e6c17fc0975fe69b73f0d8dad1af5c72341606257d0bb2beade2bbbfd23acc
    role: context
  - path: pages/category/morphology.html
    sha256: 99690f6e7329da8884d126e410240c39de319551f9564b819cda020b8097059f
    role: context
  - path: pages/category/observation.html
    sha256: 9e4d32d77fcda45e75c36752f89006b15cbf8b26d81ae193838d5b1318d46dfe
    role: context
  - path: pages/category/other.html
    sha256: e997b1788f6d8b49b8a259234e72a05042cb968d7160af92f8a11213f574a344
    role: context
  - path: pages/category/physiology.html
    sha256: 98bc569fce8eb155e1fa792912952c5517f1a1610b5dc80b2ee86e95cbaf7c8b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 3d46d84f409eee0925d32777a117c7c67cb333677790863954bf6db8fe11e20f
    role: context
  - path: pages/category/upper.html
    sha256: 8dfacded2f8ee5531cdfc2a556d8fd1e3c3c85a3f165821e51c4a485b53f0c29
    role: context
  - path: pages/data/traits.json
    sha256: 8e03ce0d825885149ef0132279ceb4106897312fdb337ff47cda417d0f27abfe
    role: context
  - path: pages/graph.html
    sha256: e57ff08bb1bf1eabf2e07b0877ad022f45e97c5409b5d719ebec5944bda115b0
    role: context
  - path: pages/index.html
    sha256: c096b5b33ee51f852ca59dcd8defc38363f9070fb8b63522929b0908003f355e
    role: context
  - path: pages/map.html
    sha256: cf7243c856ec3223ed5e937b012528b0f714a12da998d5caa6f57ba89195c965
    role: context
  - path: pages/sequence-map.html
    sha256: 4f4e2daacc84b67a4a57a1c89aac4ef616381cb604cd402c15917d889c134649
    role: context
  - path: pages/traits/physiology/kinetocyst_discharge.html
    sha256: 73e42e6d8c888c876a5918959ca355c18647a0689a7dc96dc4defd0a8543f555
    role: context
  - path: pages/umap.html
    sha256: 0de6c5e39694f30b53da2d6da0f20a65837e4c8904c0eda7decdc4bb32944834
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 03e11e35a37433f317a245daf577195322e4039fff766c5ca39c222d68088028
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1a6de13f57a214c362ace0b4343fd634aaf369cad5e1480a24ced3c96c0d156a
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ec26c3c3c32a3b004a52235547066e8815e2d5748645458ad6920e579b0ec672
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/haptocyst_discharge-membranes-sources-2026-12-26.json
    sha256: 3b7eee5247bafb6be297a29eec54c281060ca196f10d95e8bad6fd8fadc24806
    role: context
  - path: research/kinetocyst_discharge-cargo-research-2026-12-26.md
    sha256: a62aeb095410b9f1bf2b95acc1b4545ccc819a280471070645328e61f974365c
    role: context
  - path: research/kinetocyst_discharge-cargo-sources-2026-12-26.json
    sha256: 919d7fca9bcb7aa66ca60afc0b5b2d66e9f329ad30a148004c58eca2c0158e06
    role: context
  - path: research/kinetocyst_discharge-evidence-research-2026-12-26.md
    sha256: cfa972c3fa1dc72ca8e30012e435d140a98c016457e367cd90d8514f2696c72f
    role: context
  - path: research/kinetocyst_discharge-evidence-sources-2026-12-26.json
    sha256: 30cb6ffe6a55f34064207221ad411f8d9adace8a78ec24a7cc40654690d91ebf
    role: context
  - path: research/kinetocyst_discharge-mechanism-assessment-2026-12-17.json
    sha256: 2ba685dc6a90fe7ed89899d9ee1ca27667262d884c4ca05483103ee7f46ee827
    role: context
  - path: research/kinetocyst_discharge-mechanism-assessment-2026-12-17.md
    sha256: 82b1fba905833838d8208b5165dc04e405fb0b05f159a49c3f097da8c20dc23b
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
  - path: research/stalk_contraction-mechanism-followup-2026-12-19.json
    sha256: fdce1a41b7f437ade1aa42a3bd1a08d5199ad6da02196ea0859d359e8e1afc9e
    role: context
  - path: reviews/structured/20261010T042421Z-kinetocyst-discharge/review.md
    sha256: c6722b4a3103c925862c51a6b2127ba2b1402b156e423d5afe22d9bcbf87885f
    role: context
  - path: reviews/structured/20261010T042421Z-kinetocyst-discharge/review.yaml
    sha256: 760f28b25e7cf8c149e20cc93235767832b0a04b9007c1d9bccec7f90da594da
    role: context
  - path: reviews/structured/20261226T092127Z-kinetocyst-ring-expansion/review.md
    sha256: 2a53e31edbd13f85a2ef6e6210cf33e78c6fc28407fb982b263a7b2ccef63d46
    role: context
  - path: reviews/structured/20261226T092127Z-kinetocyst-ring-expansion/review.yaml
    sha256: 8878111f8b0665593b2c6cccd1c7641552d5a6049017d94403eeda95b4606de6
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_kinetocyst_discharge_trait.py
    sha256: 6c152f7da5117d5ee7c5e82b49c72e1a85a36dd8d93553b7be86d4998a11fcf6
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
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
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
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: scripts/verify_snippets.py
    sha256: 721c1c5f5ef975c0f12c156fe2826dca5c2da109d6813175bb013b0512f94c1a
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
  - path: tests/test_add_kinetocyst_discharge_trait.py
    sha256: 5989ec0e9d6eaf7dcbbaa5dee2d4dadb327e44ceac6d8a8adcbba699e6a5a0d6
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_discussions_data.py
    sha256: e359ae8691dfc6284cc04d2320d6e76df03a35795e085e5914b7fa616dac26d3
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
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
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
  - path: tests/test_render_trait_pages.py
    sha256: e785b78484951c64f54b00021f200169ca1280b034e18dd687e3f1cac118807a
    role: context
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_verify_snippets.py
    sha256: b63833cef2b056d8d482edb2d918d37cb2149882205f7e799bf704ae326a88c5
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/kinetocyst_discharge.yaml
  target_id: traitmech:000687
  label: kinetocyst discharge
  ownership_note: Test whether the observation in the feeding heliozoan establishes
    a driver of release, identify the taxon directly supported, and distinguish movement
    of the axopodium from ejection.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The reviewed record
    adds no graph protein or protein example. The unreviewed accession appears in
    the open discussion only.
  target_ids:
  - traitmech:000687
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000687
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
  - traitmech:000687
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
  - traitmech:000687
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 963 records with
    graphs.
  target_ids:
  - traitmech:000687
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 363 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000687
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_kinetocyst_discharge_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000687
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000687
  command: just validate-strict data/traits/physiology/kinetocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The local taxonomy comparison is recorded separately.
  target_ids:
  - traitmech:000687
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
  target_ids:
  - traitmech:000687
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The definition,
    hierarchy and original evidence excerpts are unchanged.
  target_ids:
  - traitmech:000687
  command: .venv/bin/python .temp/causal-20261210/kinetocyst-cargo-m5-v1713/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched the feeding and structural passages in the meeting abstract and
    the transport passage in Europe PMC. Checked the separate sequence and strain
    annotations and the scope of the 2002 metadata.
  target_ids:
  - traitmech:000687
  command: .venv/bin/python .temp/causal-20261210/kinetocyst-cargo-m5-v1713/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The example and excerpts appear on the record page. The discussion index
    reflects the new question and references. The graph audit remained unchanged.
  target_ids:
  - traitmech:000687
  command: .venv/bin/python .temp/causal-20261210/kinetocyst-cargo-m5-v1713/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000687
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 119 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000687
  command: .venv/bin/python .temp/causal-20261210/kinetocyst-cargo-m5-v1713/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: The added species label matches the NCBI Taxonomy ontology from 12 July
    2026. All 949 example IDs resolved. The same 91 label warnings occur on other
    records before and after this change.
  target_ids:
  - traitmech:000687
  command: .venv/bin/python .temp/causal-20261210/kinetocyst-cargo-m5-v1713/resolve.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - traitmech:000687
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the kinetocyst row changed, and it still requires a
    graph.
  target_ids:
  - traitmech:000687
  command: .venv/bin/python .temp/causal-20261210/kinetocyst-cargo-m5-v1713/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/kinetocyst_discharge.yaml
  locator: Definition, examples and the second discussion
  accessed_at: '2026-12-26T20:34:26Z'
  support: supports
  summary: The class requires material to pass from a kinetocyst to the exterior.
    Its identifier, proposed status, phenotype parent and original definition remain
    unchanged.
  snapshot_sha256: a62eed7064504f8b445a730431361084d5ef534585e9687ee3d5f588f1e51040
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T092127Z-kinetocyst-ring-expansion/review.yaml
  locator: Ring expansion and culture provenance
  accessed_at: '2026-12-26T20:34:26Z'
  support: context_only
  summary: The previous review left the example open pending culture provenance. The
    newer assessment separates a species observation from the provenance of a particular
    stock.
  snapshot_sha256: 8878111f8b0665593b2c6cccd1c7641552d5a6049017d94403eeda95b4606de6
- evidence_id: species
  kind: primary_source
  reference: https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf
  locator: O-BPA06, pp. 11–12, title and account of feeding
  accessed_at: '2026-12-26T20:34:26Z'
  support: supports
  summary: The heliozoan Raphidiophrys contractilis bears the kinetocysts. It ejects
    material as it captures the ciliate Tetrahymena thermophila. The poster entry
    on p. 15 refers to this contribution.
  snapshot_sha256: e839a6d6159d92fcf2fff46eaa3dff72546e9ba18d41960f93d1181eadb3e5b8
- evidence_id: ring
  kind: primary_source
  reference: https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf
  locator: O-BPA06, p. 12, structure and ejection
  accessed_at: '2026-12-26T20:34:26Z'
  support: supports
  summary: In isolated kinetocysts the filaments connect to a ring around the cores.
    Ring expansion accompanies spreading of the contents during feeding. The authors
    give no timing that would establish which change leads.
  snapshot_sha256: e839a6d6159d92fcf2fff46eaa3dff72546e9ba18d41960f93d1181eadb3e5b8
- evidence_id: protein
  kind: primary_source
  reference: https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf
  locator: O-BPA06, p. 12, last two sentences
  accessed_at: '2026-12-26T20:34:26Z'
  support: supports
  summary: The antibody signal localizes to filaments. The authors propose a role
    in recognition. They give no accession, strain or functional demonstration that
    the labelled protein drives ejection.
  snapshot_sha256: e839a6d6159d92fcf2fff46eaa3dff72546e9ba18d41960f93d1181eadb3e5b8
- evidence_id: sequence
  kind: authority
  reference: https://www.uniprot.org/uniprotkb/A0A3G9DX28/entry
  locator: Gene, submitted name, first reference and EMBL cross-reference
  accessed_at: '2026-12-26T20:34:26Z'
  support: context_only
  summary: The unreviewed entry links RAC-MVP1 to RAC1 and LC310985. The sequence
    citation mentions glucan binding and capture. The abstract does not connect the
    antibody to this sequence.
  snapshot_sha256: c05111fbaef389362b3beebe67225b0021cd94145f91344d11d5727bb917e16a
- evidence_id: taxa
  kind: authority
  reference: NCBI Taxonomy ontology 2026-07-12
  locator: NCBITaxon:2792838 and NCBITaxon:5911
  accessed_at: '2026-12-26T20:34:26Z'
  support: supports
  summary: The names of the predator resolve to a species in Centroplasthelida. The
    prey resolves to a separate species in Ciliophora.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: name
  kind: authority
  reference: https://rest.uniprot.org/taxonomy/2792838.json
  locator: Taxonomy entry 2792838, synonym and accepted name
  accessed_at: '2026-12-26T20:34:26Z'
  support: supports
  summary: UniProt Taxonomy independently lists Raphidiophrys contractilis under Raphidocystis
    contractilis.
  snapshot_sha256: 4cffba825c0a9cf3d44d0def3932f8ddcf9bbdbb677dfc9af2f0a3930780bdd8
- evidence_id: pond
  kind: primary_source
  reference: doi:10.1111/j.1550-7408.1995.tb01581.x
  locator: 1995 species description, abstract
  accessed_at: '2026-12-26T20:34:26Z'
  support: context_only
  summary: The description traces a culture to a pond in Hiroshima and reports axopodial
    contraction. It cannot establish that the authors of the 2020 discharge study
    used that culture.
  snapshot_sha256: ddc6fbce17e907a44f54dadfe1cceef402c0ec83c9469ee9c0c066b4dd114d23
- evidence_id: intact
  kind: primary_source
  reference: DOI:10.1515/znc-1976-3-418
  locator: Bardele, Europe PMC abstract, PMID 134561
  accessed_at: '2026-12-26T20:34:26Z'
  support: context_only
  summary: The author describes an attached organelle moving along an axopodium and
    proposes a role for the attachment domain in preventing premature release.
  snapshot_sha256: 82c380a9063e936e0814a3b3f828959f1816eadf88f44cc08133231dd98f57e5
- evidence_id: motion
  kind: primary_source
  reference: https://protistology.jp/journal/jjp38/007-108.pdf
  locator: Khan, Arikawa and Suzaki (2005), printed p. 44, PDF p. 38
  accessed_at: '2026-12-26T20:34:26Z'
  support: context_only
  summary: The culture has a pond origin. The report describes slower organelle movement,
    with no direct measurement of the ejection of its contents.
  snapshot_sha256: 651f205e67fd21a9bec36223e4bc2df6ed0961f1a38087536c8aefa8237812ac
- evidence_id: tubulin
  kind: primary_source
  reference: doi:10.4467/16890027ap.20.001.12157
  locator: Ikeda et al., captions for Figs. 1 and 6
  accessed_at: '2026-12-26T20:34:26Z'
  support: context_only
  summary: The authors identify kinetocysts separately from regions of weak tubulin
    staining. The change followed in the paper is contraction of a cell projection.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: metadata
  kind: authority
  reference: DOI:10.1078/0932-4739-00847
  locator: Crossref title and DOI, original definition source
  accessed_at: '2026-12-26T20:34:26Z'
  support: context_only
  summary: The article title identifies the species and food capture. The archived
    entry lacks the abstract needed to recheck the original quotation.
  snapshot_sha256: ab70ece93848de3d812cdc225f9e9a49193527f4be6d87c25a2bdc3639bc5bb6
- evidence_id: archive
  kind: search
  reference: Archived local sources and library catalog
  locator: Organism, organelle, protein and sequence names and identifiers
  accessed_at: '2026-12-26T20:34:26Z'
  support: unknown
  summary: The protein search found the taxon query and the meeting abstract. No accessible
    primary text connected the sequence to discharge or identified the cause of ring
    expansion.
  snapshot_sha256: 6ebfdb1e598450edc26ec256f67ef01fc51b23f0558335e0a5d2e8fb6e8a9a80
  search_scope: Two searches over the same 4,966 local text extractions including
    ignored paths and 1,486 additional local catalog objects. Checked historical and
    accepted names, kinetocyst and conicyst, MVP, RAC-MVP1, A0A3G9DX28, LC310985,
    BBB87256 and citation variants. Uncached objects, unsupported formats, incomplete
    text layers and image-only content restrict coverage.
assessments:
- assessment_id: scope
  area: identity
  topic: Which event defines the trait?
  outcome: supported
  summary: The meeting account describes the contents spreading outside the organelle
    during ejection. Movement of intact kinetocysts and shortening of cell projections
    are distinct events.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - record
  - species
  - intact
  - motion
  - tubulin
- assessment_id: taxon
  area: grounding
  topic: Which organism bears the phenotype?
  outcome: supported
  summary: The primary observation and both name authorities support a species example
    for Raphidocystis contractilis. The ciliate is prey.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - taxa
  - name
  - species
- assessment_id: origin
  area: scope
  topic: Which culture was observed?
  outcome: unknown
  summary: The authors provide a species name. The pond reports and the RAC1 sequence
    annotation refer to other observations. A shared species name cannot identify
    a stock.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - species
  - sequence
  - pond
  - motion
  - prior
- assessment_id: sequence
  area: evidence
  topic: Does the accession identify the antibody target?
  outcome: unknown
  summary: The species and protein name make this a plausible match. The account of
    antibody labelling gives no accession or direct link to the sequence. The title
    of a sequence citation cannot verify this match.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - protein
  - sequence
  - archive
- assessment_id: driver
  area: graph
  topic: What causes release?
  outcome: unknown
  summary: The evidence shows where the filaments attach and where MVP was detected.
    It leaves the direction of force open. The prior quotation about discharge during
    feeding could not be independently rechecked from the available metadata.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - ring
  - protein
  - metadata
  - archive
findings:
- finding_id: release
  issue_key: kinetocyst-discharge-ejection-driver
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of kinetocyst discharge remains open
  description: No checked source establishes that ring expansion moves the contents
    or that the labelled protein causes ejection. The link between the observed organism
    and the stock named in the sequence record is unresolved.
  target_ids:
  - traitmech:000687
  field_paths:
  - causal_graphs
  - discussions#kinetocyst-discharge-exemplars-and-mechanism
  evidence_ids:
  - ring
  - species
  - protein
  - sequence
  - archive
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/kinetocyst_discharge.yaml
    role: authoritative trait record
actions:
- action_id: trace-release
  description: Look for direct evidence of a physical or molecular cause of release
    in the observed organism.
  finding_ids:
  - release
  target_ids:
  - traitmech:000687
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/kinetocyst_discharge.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify that the proposed cause precedes and accounts for outward movement of the
    contents. Distinguish recognition and intact organelle transport from ejection.
  - For a protein claim, verify the link to a specific sequence and a functional role
    in release. Restrict any strain claim to a documented stock.
links:
- research/kinetocyst_discharge-cargo-sources-2026-12-26.json
- research/kinetocyst_discharge-cargo-research-2026-12-26.md
- history/records/kinetocyst_discharge/2026-12-26T202906Z-codex-e70229.yaml
- reviews/structured/20261010T042421Z-kinetocyst-discharge/review.yaml
- research/kinetocyst_discharge-evidence-sources-2026-12-26.json
- reviews/structured/20261226T092127Z-kinetocyst-ring-expansion/review.yaml
limitations:
- The meeting abstract names the predator and prey. It gives no culture accession
  or sequence identifier. The poster and talk refer to the same work.
- The RAC1 annotation belongs to a nucleotide sequence. The 2017 paper was available
  here only as a bibliographic reference in UniProtKB.
- The Crossref record for the 2002 article contains no abstract. Its existing quotation
  retains the original review as provenance.
- Filament attachment and ring expansion do not establish the direction of force.
  Antibody labelling alone cannot identify a trigger.
tags:
- microbiology
- centrohelids
- taxonomy
- kinetocysts
```
