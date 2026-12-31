# What does ring expansion tell us about kinetocyst discharge?

- Review: 20261226T092127Z-kinetocyst-ring-expansion
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T09:15:16Z
- Finished UTC: 2026-12-26T09:21:27Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The corrected meeting citation now points to the observation of the material spreading during ejection. Ring expansion accompanies discharge. The order and cause remain unresolved. The species synonym does not establish the identity of the study culture.

## Scope And Provenance

Check what was released, which organism bore the kinetocyst and whether the evidence explains ejection.

Selection: The earlier quotation described microscopy and the citation omitted the archived file extension. The primary abstract contains a direct report of the outcome.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base df28dcca905267816bacd0ca2a81372c47eea429.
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
| audit uniprot | passed | True | traitmech:000687 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000687 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000687 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000687 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000687 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000687 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000687 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000687 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000687 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000687 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000687 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000687 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000687 | All 268 focused tests passed, including kinetocyst discharge, haptocyst discharge, canonical examples and physical evidence checks. |
| history recheck | passed | True | traitmech:000687 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000687 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000687 | The structural canonical example audit passed with ontology lookups disabled. This target has no canonical example. |
| candidate | passed | True | traitmech:000687 | The membrane excerpt and the new ejection excerpt matched the archived abstract and PDF respectively. The old methods sentence also matches page 12. The Crossref metadata for the 2002 paper contain no abstract. |
| product comparison | passed | True | traitmech:000687 | The rendered record links to the same PDF as the archive. Only the URL changed in the citation report. The priority dashboard and graph reports were unchanged. Only this target changed in the record index. |
| qc | passed | True | traitmech:000687 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000687 | The 93 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which event does the new quotation describe?

identity: supported. Targets: traitmech:000687.

The 2020 abstract describes the contents of a kinetocyst spreading as it discharges during food capture. The host is the heliozoan named Raphidiophrys contractilis. Tetrahymena thermophila is the prey. The 1976 observation concerns the attached organelle moving along a projection. It cannot by itself demonstrate release.

### Does the cited source contain the observation?

evidence: supported. Targets: traitmech:000687.

The archived meeting book has the PDF extension missing from the earlier record. Page 11 identifies the authors and organism. Page 12 contains both the earlier sentence about microscopy and the replacement clause about ejection. On page 15 the poster listing points to O-BPA06. The title of the separate 2002 article is consistent with the topic, but its Crossref record cannot verify evidence[0].

### Can the feeding observation be assigned to the original pond isolate?

grounding: supported. Targets: traitmech:000687.

UniProt Taxonomy 2792838 links Raphidiophrys contractilis to Raphidocystis contractilis. The original description identifies an isolate from a brackish pond in Hiroshima and reports contraction of its axopodia. The meeting abstract does not trace the organism in the discharge assay to that isolate. A species synonym alone cannot supply that history.

### What is known about the membrane and the filaments?

scope: supported. Targets: traitmech:000687.

Bardele proposed that membrane attachment prevents premature discharge. Wan and Suzaki located MVP on the filaments and proposed a recognition function. These interpretations address distinct events. Neither the movement of an attached organelle nor prey recognition supplies a demonstrated cause of ejection. The exocytosis and mucocyst placement remains open.

### What causes extrusion?

graph: concern. Targets: traitmech:000687.

The meeting report places expansion of the ring and spreading of the contents at discharge. It does not establish which occurs first or show that one causes the other. The evidence also leaves the causal role of MVP in ejection unresolved. A physical or molecular assignment would exceed the evidence reviewed.

## Findings

### discharge-driver: The evidence leaves the driver of kinetocyst discharge open

major / open / confirmed; issue key: kinetocyst-discharge-cause.

The observed expansion accompanies ejection. The studies checked here do not establish a causal sequence or identify a verified natural stock for the discharge experiment.

## Recommended Actions And Acceptance Checks

### check-release-sequence

Check the original discharge observations for a cause of ejection and the provenance of the observed organism.

- Establish the source of the organism in the release study. Keep the species synonym separate from stock provenance.
- Verify the ordering and causal relationship of the local changes in a primary study tied to the example. For a molecular assignment verify the taxon, protein identity and direct functional role in ejection.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| kobe | https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf; https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf — Wan and Suzaki, JSP/KSOP 2020 meeting abstract O-BPA06 on printed pp. 11–12. Cross-reference P-1A01 on p. 15. | supports | The authors describe stretching of the contents and expansion of the ring during discharge. Tetrahymena thermophila was the prey. The authors detected MVP on the filaments and proposed a role in recognition. The poster listing points to the same study. |
| bardmed | doi:10.1515/znc-1976-3-418; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A134561%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Bardele (1976), Europe PMC abstract, PMID 134561. | supports | The organelle attaches to a membrane domain during movement along an axopodium. The author proposes that this attachment prevents premature discharge. Movement of the whole organelle and ejection of its contents are distinct. |
| capture | doi:10.1078/0932-4739-00847; https://api.crossref.org/works/10.1078/0932-4739-00847 — Sakaguchi et al. (2002), article metadata in Crossref. | context_only | The title identifies food capture by kinetocysts in Raphidiophrys contractilis. The archived metadata contain no abstract and cannot verify the existing quotation or identify the culture. |
| kin95cross | doi:10.1111/j.1550-7408.1995.tb01581.x; https://api.crossref.org/works/10.1111/j.1550-7408.1995.tb01581.x — Kinoshita et al. (1995), original species description, Crossref abstract. | context_only | The authors name the organism from a brackish pond in Hiroshima and report rapid axopodial contraction during food uptake. That observation concerns shortening of a projection. It does not identify the material in the discharge assay. |
| tax2792838 | source:uniprot:taxonomy-2792838-json; https://rest.uniprot.org/taxonomy/2792838.json — UniProt Taxonomy 2792838, scientific name and synonyms. | context_only | The species entry lists Raphidiophrys contractilis under Raphidocystis contractilis. The entry does not trace the 2020 experimental stock to the 1995 isolate. |

## Limits And Additional Notes

- The conference PDF was verified locally. The corrected link matches the archived source URL. Its current availability was not tested. Pages 11 and 12 were inspected visually, and the poster cross-reference was checked in the text of page 15.
- The 1976 and 1995 papers were checked through their abstracts. The 2002 archive contains bibliographic metadata only. The earlier source note for evidence[0] remains in place without a new excerpt check.
- The taxonomic synonym does not establish shared stock. No canonical example, causal role for MVP or physical driver was assigned.
- Earlier local receipts for four objects recorded pending publication. Registration of the taxonomy record remains unverified. All checks used local material.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T092127Z-kinetocyst-ring-expansion
kind: record
repository: CultureBotAI/TraitMech
title: What does ring expansion tell us about kinetocyst discharge?
started_at: '2026-12-26T09:15:16Z'
finished_at: '2026-12-26T09:21:27Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the meeting text and printed pages, article
    metadata, two abstracts, taxonomy record and rendered citation.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The corrected meeting citation now points to the observation of the material
  spreading during ejection. Ring expansion accompanies discharge. The order and cause
  remain unresolved. The species synonym does not establish the identity of the study
  culture.
scope:
  description: Check what was released, which organism bore the kinetocyst and whether
    the evidence explains ejection.
  selection: The earlier quotation described microscopy and the citation omitted the
    archived file extension. The primary abstract contains a direct report of the
    outcome.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000687
  exclusions:
  - target: Full 2002 article and original microscopy
    reason: The accessible local record provides bibliographic metadata. The conference
      source provides a text abstract.
  - target: Independent verification of culture provenance
    reason: The original description and taxonomy record do not trace the stock used
      in the meeting study.
source:
  git_revision: df28dcca905267816bacd0ca2a81372c47eea429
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
    sha256: 753b9f84e9a0e2bc0666ac9233236c955d7695bd71058cbadaa47f5444d86857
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
    sha256: 8b40d1b3e84d1a71c0e6db5560137f56cd39aa0d04ebc5bc9c40c50479b29824
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
    role: context
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: bb52b273be59f347628c18aebfbd4ce2a9811eeab9188dd1964a4646633b4e49
    role: context
  - path: data/traits/physiology/kinetocyst_discharge.yaml
    sha256: 0e7c6d1b1f72d413f845a0bb2a10a8b60821e1dbb9cd9758b064c1691bea80a0
    role: target
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 01fa93d47af8678cb058c0b4e4218978b7efc8c487bd2ce4c8ca29aa36038bd4
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 82b63dc1101752572c5277bea52abf624f4e3436db6067c891d979508ea073f2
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
  - path: history/records/kinetocyst_discharge/2026-10-10T040828Z-codex-84fa36.yaml
    sha256: 4fddebe2ab6f3f557f954d11c4a83ad3f4c715e6523585ad660fb2804477992c
    role: context
  - path: history/records/kinetocyst_discharge/2026-12-26T091606Z-codex-c3e3d8.yaml
    sha256: 8e0a812092766a64ebad8ff48fa0d5b96b9ec19f2bc24aa191b7ec8993b2b226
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
    sha256: feb9b8baddbf9674cf25fc858659023c84ad68ac82925d4f4eaddbf3f708efa2
    role: context
  - path: pages/category/ecology.html
    sha256: 2fe91d88489c5da3f5fb8c0ed44c1f45954dec21d007ead8c6ecbabb644834e1
    role: context
  - path: pages/category/environment.html
    sha256: 11ee9e61f01a799b4c466440f9b5d42e3cabf94af07fbb5050af7af1d886078b
    role: context
  - path: pages/category/genomics.html
    sha256: 67cf3b95f0437cd86c6247bba842a4d175598ad2d96d760dc3af17f3008f2a11
    role: context
  - path: pages/category/metabolism.html
    sha256: 63a4e96fa72d24c8aaeeca156db5ac6ea9664cef0ca057bbbcdb2f8ae483cf01
    role: context
  - path: pages/category/morphology.html
    sha256: b542dee92d25613a635e3e34382171abf1715a3149bd7cc5d3cbf340a080a3ce
    role: context
  - path: pages/category/observation.html
    sha256: d3d119cbec9954bdbc6cffbd780a783fbb782bd97d29b021a469bd156b0a2a06
    role: context
  - path: pages/category/other.html
    sha256: d865c1bea12418f53c6c66a21f329a3bcdc69e70652a04f2032e7554d72e9ec3
    role: context
  - path: pages/category/physiology.html
    sha256: d06dc93dbeda03295a70791aed0859a92777a8770db917eb54b99746c8a085ea
    role: context
  - path: pages/category/quantitative_property.html
    sha256: ed33a0dbf8025c6fb5842bc164688307ddd4fd02d9118569c7d6a13998978601
    role: context
  - path: pages/category/upper.html
    sha256: 0a0cd70824b240902be682aa2ac2d8c1022088f85f155eaa441006033c66970d
    role: context
  - path: pages/data/traits.json
    sha256: 3da2cade7e43a40add451b97fc796b0391a5263e1c049b43e939859852d3ba46
    role: context
  - path: pages/graph.html
    sha256: 6116fd764fe61b2fbec8440f0e6573cb1d5e36c8de25d20114e0a5cae1440bc9
    role: context
  - path: pages/index.html
    sha256: 952b2a2dd9238be5f4cec7e77a24c984c3594289d524e8bfd70a2b4bf72f8c9f
    role: context
  - path: pages/map.html
    sha256: b366f2bd8ccd2068dcd804f067a7a375792497440dfa0b8b7c12c9470b0994fa
    role: context
  - path: pages/sequence-map.html
    sha256: 8c686222063390ff91ecdddc2f203246067ff90a048f4c7263bf96641df36eff
    role: context
  - path: pages/traits/physiology/kinetocyst_discharge.html
    sha256: f02b318616ef39eb33c791cd746f6056682bb6cf98c9192740bb668a4b06f29f
    role: context
  - path: pages/umap.html
    sha256: 06c3fb9ec87d55ce9819b1ca19db1e477a13380b8a72e09d131e45e37b6533f0
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 970c527f3bc3b98d4e1425f093a3e1a54da05cba9ebdf60bbb0df3ea4b30d990
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: cdfaa62211da33eccc87eef0fdea4d35785014f4cd01bff6e748be09c7e04794
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c3d7c9a454d06ae52c8663a37acfa04e16c463737bc21c23f8ca8aa10bb2de12
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 885ce3e9e6f233d3f46160a28c0b7481ed31e8de70be2b706cf8ca622e5e8a54
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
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
  - path: tests/test_add_haptocyst_discharge_trait.py
    sha256: 735e222166e40c6dc37ba483be5b90043391aa8f69a52ee4414a50c75c0330c1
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
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/kinetocyst_discharge.yaml
  target_id: traitmech:000687
  label: kinetocyst discharge
  ownership_note: Resolve the named culture and the observed release of kinetocyst
    material separately from organelle transport and prey-associated shortening.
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
  summary: The maintained command completed successfully.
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
    an adapter. The default adapter locations require uncached resources. The correspondence
    policies, targets and exceptions were unchanged.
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
  summary: The dashboard reflects the new curation timestamp and 947 records with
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
  summary: All 268 focused tests passed, including kinetocyst discharge, haptocyst
    discharge, canonical examples and physical evidence checks.
  target_ids:
  - traitmech:000687
  command: uv run --offline pytest -q --tb=short tests/test_add_kinetocyst_discharge_trait.py
    tests/test_add_haptocyst_discharge_trait.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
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
  summary: The structural canonical example audit passed with ontology lookups disabled.
    This target has no canonical example.
  target_ids:
  - traitmech:000687
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The membrane excerpt and the new ejection excerpt matched the archived
    abstract and PDF respectively. The old methods sentence also matches page 12.
    The Crossref metadata for the 2002 paper contain no abstract.
  target_ids:
  - traitmech:000687
  command: .venv/bin/python .temp/causal-20261210/kinetocyst-m5-v1649/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered record links to the same PDF as the archive. Only the URL
    changed in the citation report. The priority dashboard and graph reports were
    unchanged. Only this target changed in the record index.
  target_ids:
  - traitmech:000687
  command: .venv/bin/python .temp/causal-20261210/kinetocyst-m5-v1649/verify_products.py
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
  - traitmech:000687
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 93 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000687
  command: .venv/bin/python .temp/causal-20261210/kinetocyst-m5-v1649/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: kobe
  kind: primary_source
  reference: https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf
  locator: https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf
    — Wan and Suzaki, JSP/KSOP 2020 meeting abstract O-BPA06 on printed pp. 11–12.
    Cross-reference P-1A01 on p. 15.
  accessed_at: '2026-12-26T09:16:25Z'
  support: supports
  summary: The authors describe stretching of the contents and expansion of the ring
    during discharge. Tetrahymena thermophila was the prey. The authors detected MVP
    on the filaments and proposed a role in recognition. The poster listing points
    to the same study.
  snapshot_sha256: e839a6d6159d92fcf2fff46eaa3dff72546e9ba18d41960f93d1181eadb3e5b8
- evidence_id: bardmed
  kind: primary_source
  reference: doi:10.1515/znc-1976-3-418
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A134561%20AND%20SRC%3AMED&resultType=core&format=json
    — Bardele (1976), Europe PMC abstract, PMID 134561.
  accessed_at: '2026-12-26T09:16:25Z'
  support: supports
  summary: The organelle attaches to a membrane domain during movement along an axopodium.
    The author proposes that this attachment prevents premature discharge. Movement
    of the whole organelle and ejection of its contents are distinct.
  snapshot_sha256: 82c380a9063e936e0814a3b3f828959f1816eadf88f44cc08133231dd98f57e5
- evidence_id: capture
  kind: database
  reference: doi:10.1078/0932-4739-00847
  locator: https://api.crossref.org/works/10.1078/0932-4739-00847 — Sakaguchi et al.
    (2002), article metadata in Crossref.
  accessed_at: '2026-12-26T09:16:25Z'
  support: context_only
  summary: The title identifies food capture by kinetocysts in Raphidiophrys contractilis.
    The archived metadata contain no abstract and cannot verify the existing quotation
    or identify the culture.
  snapshot_sha256: ab70ece93848de3d812cdc225f9e9a49193527f4be6d87c25a2bdc3639bc5bb6
- evidence_id: kin95cross
  kind: primary_source
  reference: doi:10.1111/j.1550-7408.1995.tb01581.x
  locator: https://api.crossref.org/works/10.1111/j.1550-7408.1995.tb01581.x — Kinoshita
    et al. (1995), original species description, Crossref abstract.
  accessed_at: '2026-12-26T09:16:25Z'
  support: context_only
  summary: The authors name the organism from a brackish pond in Hiroshima and report
    rapid axopodial contraction during food uptake. That observation concerns shortening
    of a projection. It does not identify the material in the discharge assay.
  snapshot_sha256: ddc6fbce17e907a44f54dadfe1cceef402c0ec83c9469ee9c0c066b4dd114d23
- evidence_id: tax2792838
  kind: database
  reference: source:uniprot:taxonomy-2792838-json
  locator: https://rest.uniprot.org/taxonomy/2792838.json — UniProt Taxonomy 2792838,
    scientific name and synonyms.
  accessed_at: '2026-12-26T09:16:25Z'
  support: context_only
  summary: The species entry lists Raphidiophrys contractilis under Raphidocystis
    contractilis. The entry does not trace the 2020 experimental stock to the 1995
    isolate.
  snapshot_sha256: 4cffba825c0a9cf3d44d0def3932f8ddcf9bbdbb677dfc9af2f0a3930780bdd8
assessments:
- assessment_id: identity
  area: identity
  topic: Which event does the new quotation describe?
  outcome: supported
  summary: The 2020 abstract describes the contents of a kinetocyst spreading as it
    discharges during food capture. The host is the heliozoan named Raphidiophrys
    contractilis. Tetrahymena thermophila is the prey. The 1976 observation concerns
    the attached organelle moving along a projection. It cannot by itself demonstrate
    release.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - kobe
  - bardmed
- assessment_id: locator
  area: evidence
  topic: Does the cited source contain the observation?
  outcome: supported
  summary: The archived meeting book has the PDF extension missing from the earlier
    record. Page 11 identifies the authors and organism. Page 12 contains both the
    earlier sentence about microscopy and the replacement clause about ejection. On
    page 15 the poster listing points to O-BPA06. The title of the separate 2002 article
    is consistent with the topic, but its Crossref record cannot verify evidence[0].
  target_ids:
  - traitmech:000687
  evidence_ids:
  - kobe
  - capture
- assessment_id: organism
  area: grounding
  topic: Can the feeding observation be assigned to the original pond isolate?
  outcome: supported
  summary: UniProt Taxonomy 2792838 links Raphidiophrys contractilis to Raphidocystis
    contractilis. The original description identifies an isolate from a brackish pond
    in Hiroshima and reports contraction of its axopodia. The meeting abstract does
    not trace the organism in the discharge assay to that isolate. A species synonym
    alone cannot supply that history.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - tax2792838
  - kin95cross
  - kobe
- assessment_id: interfaces
  area: scope
  topic: What is known about the membrane and the filaments?
  outcome: supported
  summary: Bardele proposed that membrane attachment prevents premature discharge.
    Wan and Suzaki located MVP on the filaments and proposed a recognition function.
    These interpretations address distinct events. Neither the movement of an attached
    organelle nor prey recognition supplies a demonstrated cause of ejection. The
    exocytosis and mucocyst placement remains open.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - bardmed
  - kobe
- assessment_id: driver
  area: graph
  topic: What causes extrusion?
  outcome: concern
  summary: The meeting report places expansion of the ring and spreading of the contents
    at discharge. It does not establish which occurs first or show that one causes
    the other. The evidence also leaves the causal role of MVP in ejection unresolved.
    A physical or molecular assignment would exceed the evidence reviewed.
  target_ids:
  - traitmech:000687
  evidence_ids:
  - kobe
  - bardmed
findings:
- finding_id: discharge-driver
  issue_key: kinetocyst-discharge-cause
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The evidence leaves the driver of kinetocyst discharge open
  description: The observed expansion accompanies ejection. The studies checked here
    do not establish a causal sequence or identify a verified natural stock for the
    discharge experiment.
  target_ids:
  - traitmech:000687
  field_paths:
  - causal_graphs
  - canonical_examples
  - discussions#kinetocyst-discharge-exemplars-and-mechanism
  evidence_ids:
  - kobe
  - bardmed
  - capture
  - kin95cross
  - tax2792838
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/kinetocyst_discharge.yaml
    role: authoritative trait record
actions:
- action_id: check-release-sequence
  description: Check the original discharge observations for a cause of ejection and
    the provenance of the observed organism.
  finding_ids:
  - discharge-driver
  target_ids:
  - traitmech:000687
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/kinetocyst_discharge.yaml
    role: authoritative trait record
  acceptance_checks:
  - Establish the source of the organism in the release study. Keep the species synonym
    separate from stock provenance.
  - Verify the ordering and causal relationship of the local changes in a primary
    study tied to the example. For a molecular assignment verify the taxon, protein
    identity and direct functional role in ejection.
links:
- research/kinetocyst_discharge-evidence-sources-2026-12-26.json
- research/kinetocyst_discharge-evidence-research-2026-12-26.md
- history/records/kinetocyst_discharge/2026-12-26T091606Z-codex-c3e3d8.yaml
- research/kinetocyst_discharge-mechanism-assessment-2026-12-17.json
- research/rapid_axopodial_contraction-example-sources-2026-12-26.json
- research/kinetocyst_discharge-mechanism-assessment-2026-12-17.md
- research/rapid_axopodial_contraction-example-research-2026-12-26.md
limitations:
- The conference PDF was verified locally. The corrected link matches the archived
  source URL. Its current availability was not tested. Pages 11 and 12 were inspected
  visually, and the poster cross-reference was checked in the text of page 15.
- The 1976 and 1995 papers were checked through their abstracts. The 2002 archive
  contains bibliographic metadata only. The earlier source note for evidence[0] remains
  in place without a new excerpt check.
- The taxonomic synonym does not establish shared stock. No canonical example, causal
  role for MVP or physical driver was assigned.
- Earlier local receipts for four objects recorded pending publication. Registration
  of the taxonomy record remains unverified. All checks used local material.
tags:
- microbiology
- heliozoa
- kinetocysts
```
