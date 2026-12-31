# How bacteria obtain nutrients from proteins

- Review: 20261217T214250Z-protein-cleavage-and-peptide-uptake
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T04:19:57Z
- Finished UTC: 2026-12-17T21:42:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Proteases outside a bacterial cell can release short peptides from larger proteins. In Lactococcus lactis, the Opp system imports selected peptides for further digestion inside the cell.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d1c6e338c0d8d240ff0b69668922b0c84292d6db.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000116 | data/traits/metabolism/proteolysis.yaml | maintained | proteolysis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000116 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000116 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000116 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000116 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000116 | The source check verified 16 retained files and 15 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000116 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000116 | The live reference check passed for UniProtKB:P04189, UniProtKB:P16271. |
| live-abstract-attempt-1 | failed | False | traitmech:000116 | 15 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | traitmech:000116 | 15 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | traitmech:000116 | 15 unresolved. The original article and Figures 1, 2 and 4 supply the comparisons of albumin digestion, growth on different substrates and individual protease contributions. The live abstract service returned HTTP 503 across 3 attempts. The final check left 9 references unresolved. The retained sources provide the evidence for the excerpts. |
| written-record-abstracts | passed | False | traitmech:000116 | A later Europe PMC check used the written record and the same 15 excerpts. Of these, 11 matched an abstract and 4 had no match in the abstract. All excerpts matched the archived sources in the independent check. |

## Scientific And Domain Assessments

### Which proteolytic process the trait describes

identity: supported. Targets: traitmech:000116.

The general review distinguishes positions of cleavage. The Bacillus review separates feeding from other uses of proteolysis. The NCIB 3610 experiment tests the nutritional role directly and supplies the definition reference.

### Which comparisons establish access to nutrients

graph: supported. Targets: traitmech:000116.

The albumin band diminishes with active parental supernatant. Growth differs sharply when cells depend on protein and converges with accessible carbon and nitrogen. The individual losses have much smaller effects than the combined loss.

### Where subtilisin fits

grounding: supported. Targets: traitmech:000116.

The original serine protease study and the reviewed sequence refer to the 168 background. This is distinct from the collective comparison in NCIB 3610.

### Which protein produced the oligopeptides

grounding: supported. Targets: traitmech:000116.

The precursor length and Wg2 reference connect the gene to the PrtP entry. The product study directly identifies more than 100 fragments of beta-casein in a digest with that proteinase.

### Which products enter the cell

graph: supported. Targets: traitmech:000116.

The disappearance of particular peptides depends on Opp. Free amino acid uptake persisted in the comparison. The time course in milk locates later digestion inside the cell and describes release of some amino acids.

### What the broader studies establish

graph: supported. Targets: traitmech:000116.

The cross-community study suggests environmental filtering of gene expression. The review of peptide bioactivity discusses fermented foods. Neither establishes a causal regulatory pathway or an uptake route in the named bacterial strains.

### Source coverage and record history

provenance: supported. Targets: traitmech:000116.

All 15 excerpt occurrences matched the retained sources. The manifest covers 16 files, with 15 awaiting receipt verification, 1 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/jb.158.2.411-418.1984; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, gene identity | supports | The authors use the strain designation I168 and identify the subtilisin structural gene. |
| source-2 | source:uniprot:p04189-json; https://rest.uniprot.org/uniprotkb/P04189.json — Recommended name and gene | context_only | Subtilisin E is a serine endopeptidase encoded by aprE with the earlier name apr. The reviewed entry describes an extracellular enzyme in Bacillus subtilis 168. |
| source-3 | doi:10.1111/mmi.15110; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10952608/fullTextXML — Results, Figures 1 and 2 | supports | The extracellular material from NCIB 3610 digested bovine serum albumin. Only the parent grew when albumin supplied the carbon and nitrogen. Both the parent and the strain lacking eight extracellular proteases grew when glutamic acid and glycerol supplied accessible nutrients. |
| source-4 | doi:10.1128/mmbr.62.3.597-635.1998; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, classification | supports | Rao and colleagues distinguish cleavage within a chain from action at a terminus. They also classify proteases by catalytic groups. These distinctions are independent. |
| source-5 | doi:10.1046/j.1365-2958.1998.00769.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison of peptide mixtures | supports | The authors separated extracellular cleavage from uptake and intracellular processing in Lactococcus lactis. The comparison includes measurements of peptides outside cells and of accumulated peptides and amino acids inside cells. |
| source-6 | doi:10.1128/jb.177.12.3472-3478.1995; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, opening | supports | The authors identified the products of beta-casein cleavage by the purified Wg2 proteinase using chromatography and mass spectrometry. |
| source-7 | doi:10.1093/femsre/fuab046; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, classification by function | supports | The review separates feeding from processing and regulation. It discusses proteases in several cellular locations and outside the cell. |
| source-8 | source:uniprot:p16271-json; https://rest.uniprot.org/uniprotkb/P16271.json — Protein and taxon | context_only | The reviewed 1902-residue precursor is a PI-type proteinase. The entry uses Lactococcus lactis subsp. cremoris and NCBITaxon 1359. |
| source-9 | doi:10.1128/aem.54.1.231-238.1988; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Title and abstract | supports | The paper identifies the cell wall proteinase of Wg2. The authors report a full length of 1902 coding triplets for the second reading frame and similarity to subtilisin-family proteases. |
| source-10 | doi:10.1074/jbc.270.4.1569; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, beta-casein and free amino acid comparison | supports | Extracellular PrtP generates oligopeptides. Peptide disappearance from the medium depended on active Opp. In the free amino acid comparison the four strains had similar uptake. |
| source-11 | doi:10.1128/aem.61.8.3024-3030.1995; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Indexed abstract, initial phase | supports | Use of peptides preceded detectable casein hydrolysis. A defect in oligopeptide transport was associated with poor growth in milk. |
| source-12 | source:pmc:10952608-mmi-120-105-g003-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC10952608.1/MMI-120-105-g003.jpg — Figure 1, untreated samples | context_only | The main albumin band is much fainter with the parent supernatant than in the albumin control or the lane for the strain lacking eight proteases. |
| source-13 | source:pmc:10952608-mmi-120-105-g002-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC10952608.1/MMI-120-105-g002.jpg — Figure 2a and 2c | context_only | The parent shows a sustained rise in optical density when albumin supplies nitrogen. The curve for the strain lacking eight extracellular proteases remains low after an initial rise. The difference persists with glycerol. |
| source-14 | source:pmc:10952608-mmi-120-105-g005-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC10952608.1/MMI-120-105-g005.jpg — Figure 4a | context_only | The yields for the eight single deletions cluster close to that of the parent. The collective loss comparison has markedly lower yield. |
| source-15 | doi:10.1128/spectrum.03036-23; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract and importance paragraph | context_only | The authors compared communities from distinct environments. They discuss divergence between gene profiles and expression and suggest that nutrient composition helps explain these differences. |
| source-16 | doi:10.1186/s43014-023-00165-w; https://api.crossref.org/works/10.1186/s43014-023-00165-w — Title and deposited abstract | context_only | The review concerns bioactive peptides released from food proteins. The concluding comments discuss gastrointestinal stability and absorption. |

## Limits And Additional Notes

- The albumin growth experiment used NCIB 3610. The subtilisin sequence example represents the 168 background.
- The Wg2 proteinase digest and the transport studies address different questions. Neither the size of a fragment nor its presence in the digest proves uptake.
- The community comparison does not establish how a specific protease responds to substrate stoichiometry in any one strain.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T214250Z-protein-cleavage-and-peptide-uptake
kind: record
repository: culturebotai/TraitMech
title: How bacteria obtain nutrients from proteins
started_at: '2026-12-17T04:19:57Z'
finished_at: '2026-12-17T21:42:50Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Proteases outside a bacterial cell can release short peptides from larger
  proteins. In Lactococcus lactis, the Opp system imports selected peptides for further
  digestion inside the cell.
source:
  git_revision: d1c6e338c0d8d240ff0b69668922b0c84292d6db
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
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
  - path: app/dashboard/priority.html
    sha256: 1149e5ef0cbc2beebe608bb8dba730393c5b37aae94c8189053b9895ab287b9c
    role: context
  - path: app/dashboard/priority.json
    sha256: f6544b706d590954afa3b78c5ab354925ddc8c91a71aa0167615246a6e75ad86
    role: context
  - path: app/discussions/data.js
    sha256: b80bccf80f55fc13e66cafccdf965572c3128df2add95093adc68bb781f26024
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/biopolymer_degradation.yaml
    sha256: cf6a534c2eb6b47bdca1566054c5f2da57cf80fbcdab05282bb814e876227a9f
    role: context
  - path: data/traits/metabolism/chitinolysis.yaml
    sha256: 871c84e7f8291b9d7e8a626e81b996fdf3206ca651f3e7d49ae98bf64dc3312f
    role: context
  - path: data/traits/metabolism/lignin_degradation.yaml
    sha256: 8841adb198db7bfaa4e9ed2124f9b80649b8212ba65a40fabcd413a74dd9cf68
    role: context
  - path: data/traits/metabolism/proteolysis.yaml
    sha256: 8257ca64b71ffab66a2205c6fdbb2e3b3fbe84e878fac8afa4860b4451e4013c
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
  - path: history/records/biopolymer_degradation/2026-08-26T095420Z-codex-b7d184.yaml
    sha256: 77df6331d94a47829ef86037dd5d6b2e23d02abe2367271be7427d14e9dc2750
    role: context
  - path: history/records/chitinolysis/2026-08-26T090302Z-codex-740650.yaml
    sha256: 296e436c7b607540f65094976b34aa1953840c5711167191ffc76b5218de0129
    role: context
  - path: history/records/lignin_degradation/2026-08-31T121508Z-codex-ea3c69.yaml
    sha256: 3fc68119d7577cc1ce5567723303b7a5be29e8c82a7e1c48a4ac3b6375a059e0
    role: context
  - path: history/records/proteolysis/2026-12-17T205029Z-codex-d32fde.yaml
    sha256: 026edc54243662e0c8aa2cdb803ba7b0e397442962d1cda097e3f94d495d18f7
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 38333c3a004203b2da907329b16eb4f976978349693db94d4a4b36596786c695
    role: context
  - path: pages/category/physiology.html
    sha256: dad52a6a1b20b3922847bb5d660ec4388f44c420f590d2c7dc57a3e68b5b1ee6
    role: context
  - path: pages/data/traits.json
    sha256: 553763b71c8940949bf4b332c423ab03ff62197723566de05ea549595b6220ee
    role: context
  - path: pages/traits/metabolism/proteolysis.html
    sha256: 7cf6195e0aa1b4d24fd080cf59ba4f32cc9250df38499046ef2eb778ebfa211e
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: ae8277dfa03f626d740fbe78d70daa3be6a948b34ea5202af71ff528dbe88e12
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9c43d08c7e678af95b07ed79a42f65233c58f20b5410e8eae8f53867602dc92f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: deade223d000b737cba132f58c41fc0ee84f33f6b98d51b12334cda2e9f3a2c4
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ba3bf0640fb7cc0b28bf87eecd4dfda1c852a8583ded68b9afa55f24a4e6aa76
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ac268397ba6e1fe240516c7175186727d058e0d726fdf2abbf20a7d2b9f0495a
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 46afab00013be9ce56eb0fee2ab240f2ddcf4c413ebf37860b6bd0deadfbf89e
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 422caca5e405c81c92732cedebf3ec653e2325352982e3fc783c25e791f9a1b9
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 0c3363aab761be24dc2ad6317beaaa95f9dfcfb38a866a07c75c138fcabd8e22
    role: context
  - path: research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
    sha256: 781f9570105a035a3a118a35b2f61ca5186bade8ed1ad42d061eecbba6f2b853
    role: context
  - path: research/autophagy-causal-research-2026-12-13.md
    sha256: e9dd66232a489401a5c489d45f30604988c94df3d8491867594b5840df11f300
    role: context
  - path: research/autophagy-causal-sources-2026-12-13.json
    sha256: 7fab32e12d51e157fd5ece0e7b09ec3cda22bc59bd8729cc7315848757c7f95e
    role: context
  - path: research/bacterial-polar-flagellar-ejection-causal-research-2026-12-15.md
    sha256: 45689427a77f7da8760cdf19ba241c2caaad8528f72a8dad71451175cbadbd0b
    role: context
  - path: research/bacterial-polar-flagellar-ejection-causal-sources-2026-12-15.json
    sha256: 6a04d693baebbf84d22085f4959638860006075aba0087c358225a6678f26fc8
    role: context
  - path: research/bacterial_flagellar_filament_internalization-causal-sources-2026-12-15.json
    sha256: 180721fa36792a3b0bc0c7cd69a4ee09f3371a897a986a38634ed2cccddffdf9
    role: context
  - path: research/caseinase_activity-causal-sources-2026-12-13.json
    sha256: 1d3ee0b6388f30d086df0f65f408bd5433eb87efd268adf88897c4bdbb45a1e7
    role: context
  - path: research/chemotropism-causal-sources-2026-12-14.json
    sha256: 6370d21ca7e9042e8fa7e664d548a02fe42a82cae30dd5a958ef474f1d261e8e
    role: context
  - path: research/diatom_frustule_production-causal-research-2026-12-15.md
    sha256: 894224908df08b00e0a1fe1f2b306ca655650f19efd3522c0d4270585d8c3f88
    role: context
  - path: research/diatom_frustule_production-causal-sources-2026-12-15.json
    sha256: 9b4de683e76cb2e3667da561ac8cc46f7b143c03fd1bee6260d07f2360d6546f
    role: context
  - path: research/epibiotic_bacterial_predation-causal-sources-2026-12-14.json
    sha256: 3e12b8e9b1e149a24146598f96a7779a1fd4a45de5c67a237b8a81e5518ec0db
    role: context
  - path: research/fungal_hartig_net_formation-causal-sources-2026-12-14.json
    sha256: a60898fe6ba43c92225f4c10ba51ca2c7216f2b45c53192dfb9263c6a89bac22
    role: context
  - path: research/fungal_nematode_endoparasitism-causal-sources-2026-12-13.json
    sha256: 450e9d6e4b7c4fbfeb514f13715213f4bbb9ed688da23baee46abaa3b564917b
    role: context
  - path: research/fungal_nematophagy-causal-sources-2026-12-14.json
    sha256: 41203757f41e478caed2821f4d10ec5ea29aa91311fe1502b936ab56cae51e7f
    role: context
  - path: research/gelatinase_activity-causal-sources-2026-12-13.json
    sha256: aed0a6d8fe7636adf50b3ac1388e7f76d14225838ef218c468e262226eeae768
    role: context
  - path: research/heterokaryon-incompatibility-causal-sources-2026-12-14.json
    sha256: 14786545b1aff27d9e10e41b062b6f2ac7217dad4fdadfa4bbe293ec268ec243
    role: context
  - path: research/lipophagy-causal-sources-2026-12-14.json
    sha256: bbf15cc98b2541f4ac075182e4e29b228bac4c553a7b158bdc1446b7e738c872
    role: context
  - path: research/oxygenic-photosynthesis-causal-sources-2026-12-12.json
    sha256: a8988fe8693a967eceb5769ecdbf9b8d779fa0f2a1226a8c6414264869af082f
    role: context
  - path: research/periplasmic_bacterial_predation-causal-sources-2026-12-14.json
    sha256: d848dbf291413795036cf1fc361bcaf10bf36d985fbeeb7df8a136f75df1743b
    role: context
  - path: research/phagotrophy-causal-sources-2026-12-14.json
    sha256: f4700a5dcbe73935002576f150db9052f482cbcb33d4b289330cb8a5c8f1205a
    role: context
  - path: research/pinocytosis-causal-sources-2026-12-14.json
    sha256: 7e73564174919e21a9da1c57b03a44e9b1e5760cdddc63e257c4a08f4d5b8669
    role: context
  - path: research/proteaphagy-causal-research-2026-12-16.md
    sha256: c94ea2e42ee17e4f90d60060c5e70806d0a90049e7f908f59693fc9fba8d76f1
    role: context
  - path: research/proteolysis-causal-research-2026-12-17.md
    sha256: c7846d8be3cdf6432bf702c892719799aecb7b7a994ccefa49fd12381cbeceac
    role: context
  - path: research/proteolysis-causal-sources-2026-12-17.json
    sha256: 08f8d103fd4dd1284a5405317c6d85eac7ff77295a573a119fdd9791cd1a8889
    role: context
  - path: research/ribophagy-causal-sources-2026-12-14.json
    sha256: 4609bb19a687edf6a207ac2c485ec97c0a3a36b46e3a02c8cab8c6d1fa2b7bf8
    role: context
  - path: research/traits/ecology/saprotrophy-deep-research-falcon.md
    sha256: a6e9c428c1357f23d55a2cec4e916f5b42a09790ff5c3e93c048a400198128fd
    role: context
  - path: research/traits/environment/copper_tolerant-deep-research-falcon.md
    sha256: a13f3a85b8bf51a8148e9b13f033409c2e837800c9d47ab1ac0faaf746960d4d
    role: context
  - path: research/traits/environment/extreme_hyperthermophilic-deep-research-falcon.md
    sha256: f2329ea4ed1800b1d27535955cf19c6f5bbadc0ad5894460840201fddab2a0af
    role: context
  - path: research/traits/environment/hyperthermophilic-deep-research-falcon.md
    sha256: 67c1af157531cb2532335a5f209fafc5cc8cdc750abe6496f399ab8157eade75
    role: context
  - path: research/traits/environment/radiotolerant-deep-research-falcon.md
    sha256: e4f948fc8160b0f55dfbb1aca53a0f2e26f6fa3f21a278c896fc61f87fc49a1c
    role: context
  - path: research/traits/environment/temperature_delta_high-deep-research-falcon.md
    sha256: 47ca735bc337b91cbc2f794e30905ecd991b5f592073658cca827d830f2fc9d8
    role: context
  - path: research/traits/environment/temperature_optimum-deep-research-falcon.md
    sha256: b72cf3545cb53caec432c81c4f8774cc7ec64d86df11384c7f30d0659a74c005
    role: context
  - path: research/traits/environment/temperature_optimum_high-deep-research-falcon.md
    sha256: bdcb409d66de87d71e6dd844f794cedcd82e46833d9d2bd8aaf3bf73c599bf1c
    role: context
  - path: research/traits/environment/temperature_preference-deep-research-falcon.md
    sha256: 2d198f87d2ccb7759ae7b9e0653208d945187eb8bed6e6eb046e5d38ca4f8721
    role: context
  - path: research/traits/environment/temperature_range-deep-research-falcon.md
    sha256: 82e145177f54343b9e1daf1f92e20eb440e5324187c9c3ff40418a067f48a1a8
    role: context
  - path: research/traits/environment/temperature_range_mid1-deep-research-falcon.md
    sha256: 28dd2c073148c442458d3feee820d5d4d33c6ab3ed0f886d94061112ffe0e8c1
    role: context
  - path: research/traits/environment/temperature_range_mid2-deep-research-falcon.md
    sha256: fcfa93d90e3ef895bd20d0dcb52aef05f95048b42b74a56d7b9e4b2800739558
    role: context
  - path: research/traits/environment/temperature_range_mid3-deep-research-falcon.md
    sha256: 3f963b9266f18d49c219ddc5fca0dbfe9970c724d3c3cadb6c15dbc62202fcd3
    role: context
  - path: research/traits/environment/temperature_range_mid4-deep-research-falcon.md
    sha256: 5fe3ed7246a34df48519aa902807e9af7b0755a06141403d2cf89d92ebe21bd9
    role: context
  - path: research/traits/environment/thermotolerant-deep-research-falcon.md
    sha256: 60eae98599f77d7c2fe3e59be521c724517c560391191ca16a6b21b9bd20dcb5
    role: context
  - path: research/traits/metabolism/biopolymer_degradation-deep-research-falcon.md
    sha256: 1176a9ec1d56849c655e4c14ae3d159bdca9b1f013aefea20f976bfa474a005c
    role: context
  - path: research/traits/metabolism/cellulolysis-deep-research-codex.md
    sha256: aaceaf88c5a6e4be31e0c67ef0d06bc0adfb4718cd394d11974c9afc6505fd1f
    role: context
  - path: research/traits/metabolism/cellulolysis-deep-research-falcon.md
    sha256: 3a0efac818030dfc8d47176be71fbcb393cc257da4f6cdd9ad5cdba28dfd534a
    role: context
  - path: research/traits/metabolism/chitinolysis-deep-research-falcon.md
    sha256: 087085ec44960eedfecaecf64565171f81c6d0cc1831ac5bba28547fe55903b3
    role: context
  - path: research/traits/metabolism/lactic_acid_fermentation-deep-research-falcon.md
    sha256: 6d81b4c007d634a2e920a3e4de6ce87c3ae18dbb528f935377695fecc24a46c9
    role: context
  - path: research/traits/metabolism/lignin_degradation-deep-research-falcon.md
    sha256: 6175a1f3fd53b8a262307c38d1c7d2464756de7def9f76a8fcbd1c180375437f
    role: context
  - path: research/traits/metabolism/proteolysis-deep-research-falcon.md
    sha256: 240c11b1e19fbeb69f54d279ef2fb4438faf743a97a62e92ddd5abfea41ad028
    role: context
  - path: research/traits/metabolism/starch_degradation-deep-research-falcon.md
    sha256: 70705c733a038b6e150573486f7fbbed05182f5b6fc256100aadf890a7160ef5
    role: context
  - path: research/traits/metabolism/xylan_degradation-deep-research-falcon.md
    sha256: ec113659a273d8c050e75549cfbbf0084d0d5761e1e3977bc3542f20ebdd453e
    role: context
  - path: research/traits/morphology/cell_length-deep-research-falcon.md
    sha256: a69bdb761089b827615ced67484e79318d69a4818a73309eab1c2188f61fcbab
    role: context
  - path: research/traits/morphology/cell_width_very_small-deep-research-falcon.md
    sha256: f8d777a991a417eee7ecf0cb9cc514138281460602c342beb6cc41d8fc34216e
    role: context
  - path: research/traits/physiology/chemoheterotrophic-deep-research-falcon.md
    sha256: 7dc6a613e8d3102770bfcf3b12dd3f72864edd3e7bbe7f376933940b14a36b58
    role: context
  - path: research/traits/physiology/chemoorganotrophic-deep-research-falcon.md
    sha256: 49be77196d6089056d193f04c0317dae9ca9f17ff824d2002f592807de7fc475
    role: context
  - path: research/traits/physiology/natural_competence-deep-research-falcon.md
    sha256: bc2ff739155f9a06fcc40af52563a8e315cb9e759b64ad42eb2d6dfd6663dcf3
    role: context
  - path: research/traits/physiology/persister_cell_formation-deep-research-falcon.md
    sha256: 9410a991bb6c42ccb876c85685ed5b14a8d50b95ccfcfa1f584df063b1208ef8
    role: context
  - path: research/traits/physiology/spore_germination-deep-research-falcon.md
    sha256: f96c79996c9d468e5bad2732c965299708c7387ecbbefc47ed409c4f976a4035
    role: context
  - path: research/traits/physiology/stress_response-deep-research-falcon.md
    sha256: d7aa535819fd499ce0f20ec3e03a36db59fd9b3e61de094b1de701978c19ad56
    role: context
  - path: research/traits/physiology/viable_but_nonculturable_state-deep-research-falcon.md
    sha256: 5ad531e60b96a3a85945aa78ab5cacd8afe0938774954b69b7a48e11d83007fe
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T161000Z-cycle2-stage5-remediated-records-review/review.yaml
    sha256: 82013a9eaa4b6c8ca7c8a3c87e1dff18d3069939291a8e1ead35398471d16e48
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261025T214500Z-cycle5-stage5-remediated-records-review/review.yaml
    sha256: dc770e7aeed301cb5442ebff05a9289a8a930a5e83944d044874455e75144a0b
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_aggrephagy_trait.py
    sha256: a1a2ba3d69ace5141e0ce65d6a958744d372c568abb9bf30cf01957e5ddee575
    role: context
  - path: scripts/add_autophagic_glycogen_degradation_trait.py
    sha256: 4fc118ae460a6ad8b3e0c7bd98d3a9ed5c7a0f9cc7c96dd72e34046c4ebbe2aa
    role: context
  - path: scripts/add_autophagy_trait.py
    sha256: e9d60ed8f467d30eb3b1e391f76dc48a6fe6379ff98fdb17bc8f004be9862151
    role: context
  - path: scripts/add_card_nlr_gasdermin_system_trait.py
    sha256: 45cab81466329fc0707d42ca813b03c59f68524fbb7c86ccb2c147bcaa9f4f71
    role: context
  - path: scripts/add_er_phagy_trait.py
    sha256: 98183c56641be875730cdeed50139c8e984eb9098510a3c82fb25f2832a051e9
    role: context
  - path: scripts/add_gasdermin_system_trait.py
    sha256: da9c89bc7bf19d6f1ba542834c714ab868272111418aa7460ada253fb912e370
    role: context
  - path: scripts/add_lit_system_trait.py
    sha256: ea45d22d80d799f7ccb9b50133f716e9cfc141806a4908f6bd4afe1e91c6b992
    role: context
  - path: scripts/add_nucleophagy_trait.py
    sha256: e8d63d59766effc3900d83905762ed6a9d27680529e296795c69d1320703fd07
    role: context
  - path: scripts/add_pectin_degradation_trait.py
    sha256: b0fc907704fd819e9963b1911fd6621a6ad8e373d7d456bbf8bb0f35fcd7d752
    role: context
  - path: scripts/add_proteaphagy_trait.py
    sha256: 809d77a3c6541adc2cd69a4c2b8638b822c297a08d4b0845fdec88bcf3f25a09
    role: context
  - path: scripts/add_prrc_system_trait.py
    sha256: c100f3de8d13907f66bb65451b703b38333e8781769692987f876e4a5b9bb77d
    role: context
  - path: scripts/add_sos_response_trait.py
    sha256: 75b01e4ad8065f723c9210652d85755145e45cb05f6f62bea449b5ecc0f5bbe2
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
  - path: scripts/connect_final_metabolism_graphs_183.py
    sha256: db95ba7d496fa7d8ea0ce0841738be02d59298c9d30c543d8aa2f367af7a1492
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/restore_substituted_citations.py
    sha256: 5447850371d2017ff5038f48b5c0f6df8c314652d06f7f69100493da6ffcabce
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
- kind: maintained
  path: data/traits/metabolism/proteolysis.yaml
  target_id: traitmech:000116
  label: proteolysis
  ownership_note: Compare evidence for extracellular protein cleavage with evidence
    for uptake and subsequent processing of peptides. Check the identity and context
    of the subtilisin example.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000116
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The graph concerns nutrient acquisition. Proteolytic processing, quality
      control and regulation can have different consequences.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000116
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000116
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000116
  command: uv run --offline python .temp/causal-20261210/inspect_enzymology_final_v1.py
    enzymology v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000116
  command: uv run --offline python .temp/causal-20261210/verify_enzymology_products_v1.py
    enzymology v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 16 retained files and 15 excerpt occurrences
    for this record.
  target_ids:
  - traitmech:000116
  command: uv run --offline python .temp/causal-20261210/verify_enzymology_proteins_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000116
  command: uv run --offline python .temp/causal-20261210/check_enzymology_candidates_v1.py
    enzymology check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P04189, UniProtKB:P16271.
  target_ids:
  - traitmech:000116
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/extprot-canary --out .temp/causal-20261210/extprot-canary-uniprot.tsv
    --accession P04189 --accession P16271
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 15 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000116
  command: just verify-snippets --record .temp/causal-20261210/extprot-record-draft.yaml
    --out .temp/causal-20261210/extprot-live-snippets.tsv --delay 63
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 15 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000116
  command: just verify-snippets --record .temp/causal-20261210/extprot-record-draft.yaml
    --out .temp/causal-20261210/extprot-live-snippets-v2.tsv --delay 135
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 15 unresolved. The original article and Figures 1, 2 and 4 supply the comparisons
    of albumin digestion, growth on different substrates and individual protease contributions.
    The live abstract service returned HTTP 503 across 3 attempts. The final check
    left 9 references unresolved. The retained sources provide the evidence for the
    excerpts.
  target_ids:
  - traitmech:000116
  command: just verify-snippets --record .temp/causal-20261210/extprot-record-draft.yaml
    --out .temp/causal-20261210/extprot-live-snippets-v3.tsv --delay 207
  exit_code: 2
  expected_exit_code: 0
- check_id: written-record-abstracts
  name: written-record-abstracts
  status: passed
  required: false
  summary: A later Europe PMC check used the written record and the same 15 excerpts.
    Of these, 11 matched an abstract and 4 had no match in the abstract. All excerpts
    matched the archived sources in the independent check.
  target_ids:
  - traitmech:000116
  command: uv run --offline python scripts/verify_snippets.py --record data/traits/metabolism/proteolysis.yaml
    --out .temp/causal-20261210/extprot-source-followup-v89.tsv --delay 29
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/jb.158.2.411-418.1984
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, gene
    identity
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: supports
  summary: The authors use the strain designation I168 and identify the subtilisin
    structural gene.
  snapshot_sha256: 9908651fcf861c3d3f9bac8d799f2a485275fd5e0ba30572f706bc6bf5054060
- evidence_id: source-2
  kind: database
  reference: source:uniprot:p04189-json
  locator: https://rest.uniprot.org/uniprotkb/P04189.json — Recommended name and gene
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: context_only
  summary: Subtilisin E is a serine endopeptidase encoded by aprE with the earlier
    name apr. The reviewed entry describes an extracellular enzyme in Bacillus subtilis
    168.
  snapshot_sha256: b13264f99b4fe4b7a79d55778a2f48f2a620078c738209f834b807efcc859e32
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1111/mmi.15110
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10952608/fullTextXML
    — Results, Figures 1 and 2
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: supports
  summary: The extracellular material from NCIB 3610 digested bovine serum albumin.
    Only the parent grew when albumin supplied the carbon and nitrogen. Both the parent
    and the strain lacking eight extracellular proteases grew when glutamic acid and
    glycerol supplied accessible nutrients.
  snapshot_sha256: 3c82b3b66c691d4f813f3532358943def47bcc67d9ce42b036d6d8e083ffe272
- evidence_id: source-4
  kind: authority
  reference: doi:10.1128/mmbr.62.3.597-635.1998
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, classification
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: supports
  summary: Rao and colleagues distinguish cleavage within a chain from action at a
    terminus. They also classify proteases by catalytic groups. These distinctions
    are independent.
  snapshot_sha256: 7f304dc55d02534c213206ecde31274679cc24c21e2be9074e9ac54fe9871937
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1046/j.1365-2958.1998.00769.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison
    of peptide mixtures
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: supports
  summary: The authors separated extracellular cleavage from uptake and intracellular
    processing in Lactococcus lactis. The comparison includes measurements of peptides
    outside cells and of accumulated peptides and amino acids inside cells.
  snapshot_sha256: b7d868df27f072e20eef8d8afca577878273b5b0b743231042140fa598f7cf29
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/jb.177.12.3472-3478.1995
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, opening
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: supports
  summary: The authors identified the products of beta-casein cleavage by the purified
    Wg2 proteinase using chromatography and mass spectrometry.
  snapshot_sha256: f404b4e13b9eb0c4bc712d4293167bd7a0b3afadc9bc23c7a8658dbffb0ca8b5
- evidence_id: source-7
  kind: authority
  reference: doi:10.1093/femsre/fuab046
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, classification
    by function
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: supports
  summary: The review separates feeding from processing and regulation. It discusses
    proteases in several cellular locations and outside the cell.
  snapshot_sha256: a95d915fd0a2d0913a58e9e953dbf9574f5a9e8c8383634714f6c413706e64b2
- evidence_id: source-8
  kind: database
  reference: source:uniprot:p16271-json
  locator: https://rest.uniprot.org/uniprotkb/P16271.json — Protein and taxon
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: context_only
  summary: The reviewed 1902-residue precursor is a PI-type proteinase. The entry
    uses Lactococcus lactis subsp. cremoris and NCBITaxon 1359.
  snapshot_sha256: 55299ce8e731d54b1877c4a9d84670904ff2e3ae5a74ce4abb6347987a5fec08
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/aem.54.1.231-238.1988
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Title and abstract
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: supports
  summary: The paper identifies the cell wall proteinase of Wg2. The authors report
    a full length of 1902 coding triplets for the second reading frame and similarity
    to subtilisin-family proteases.
  snapshot_sha256: c23d292307b8669446380ced82dee3a4bf0c10a19e194e1a3b6b73ecec22ed17
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1074/jbc.270.4.1569
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, beta-casein
    and free amino acid comparison
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: supports
  summary: Extracellular PrtP generates oligopeptides. Peptide disappearance from
    the medium depended on active Opp. In the free amino acid comparison the four
    strains had similar uptake.
  snapshot_sha256: 4297ab2d08c6c54cc5f6f00f034a68d92e4f6fd46ec37444eaf0796751526186
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1128/aem.61.8.3024-3030.1995
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Indexed abstract,
    initial phase
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: supports
  summary: Use of peptides preceded detectable casein hydrolysis. A defect in oligopeptide
    transport was associated with poor growth in milk.
  snapshot_sha256: 8627666318c536ef9836301b47ce1718ddcd5443e14c9f95cb82457bc70afa2e
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:10952608-mmi-120-105-g003-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10952608.1/MMI-120-105-g003.jpg
    — Figure 1, untreated samples
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: context_only
  summary: The main albumin band is much fainter with the parent supernatant than
    in the albumin control or the lane for the strain lacking eight proteases.
  snapshot_sha256: 3ff60bf8ae4513c4c4214c317440469eb9670d8a998ba87eb62ae2678fdfd010
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:10952608-mmi-120-105-g002-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10952608.1/MMI-120-105-g002.jpg
    — Figure 2a and 2c
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: context_only
  summary: The parent shows a sustained rise in optical density when albumin supplies
    nitrogen. The curve for the strain lacking eight extracellular proteases remains
    low after an initial rise. The difference persists with glycerol.
  snapshot_sha256: fffd5dd31ba44ff6d3abec38ef2895e8fe637d4bfb48d4c57d85befc5a6b0747
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:10952608-mmi-120-105-g005-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10952608.1/MMI-120-105-g005.jpg
    — Figure 4a
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: context_only
  summary: The yields for the eight single deletions cluster close to that of the
    parent. The collective loss comparison has markedly lower yield.
  snapshot_sha256: 1a7a72653a5d522e2b7838f701710778784daa6f3197565960a780a3245d1835
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1128/spectrum.03036-23
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract and
    importance paragraph
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: context_only
  summary: The authors compared communities from distinct environments. They discuss
    divergence between gene profiles and expression and suggest that nutrient composition
    helps explain these differences.
  snapshot_sha256: 446bc9d650534a04297dbaf6deb9a4020e007926ac775d6cc55c79f3135e588c
- evidence_id: source-16
  kind: authority
  reference: doi:10.1186/s43014-023-00165-w
  locator: https://api.crossref.org/works/10.1186/s43014-023-00165-w — Title and deposited
    abstract
  accessed_at: '2026-12-17T20:46:11.796966Z'
  support: context_only
  summary: The review concerns bioactive peptides released from food proteins. The
    concluding comments discuss gastrointestinal stability and absorption.
  snapshot_sha256: 4c48ff8486ec77ee083d4b6892dfb5a930b8c4bb37161c0d93a8d8253bac6cb1
assessments:
- assessment_id: scope
  area: identity
  topic: Which proteolytic process the trait describes
  outcome: supported
  summary: The general review distinguishes positions of cleavage. The Bacillus review
    separates feeding from other uses of proteolysis. The NCIB 3610 experiment tests
    the nutritional role directly and supplies the definition reference.
  target_ids:
  - traitmech:000116
  evidence_ids:
  - source-4
  - source-7
  - source-3
- assessment_id: albumin
  area: graph
  topic: Which comparisons establish access to nutrients
  outcome: supported
  summary: The albumin band diminishes with active parental supernatant. Growth differs
    sharply when cells depend on protein and converges with accessible carbon and
    nitrogen. The individual losses have much smaller effects than the combined loss.
  target_ids:
  - traitmech:000116
  evidence_ids:
  - source-3
  - source-12
  - source-13
  - source-14
- assessment_id: strain
  area: grounding
  topic: Where subtilisin fits
  outcome: supported
  summary: The original serine protease study and the reviewed sequence refer to the
    168 background. This is distinct from the collective comparison in NCIB 3610.
  target_ids:
  - traitmech:000116
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: casein
  area: grounding
  topic: Which protein produced the oligopeptides
  outcome: supported
  summary: The precursor length and Wg2 reference connect the gene to the PrtP entry.
    The product study directly identifies more than 100 fragments of beta-casein in
    a digest with that proteinase.
  target_ids:
  - traitmech:000116
  evidence_ids:
  - source-8
  - source-9
  - source-6
- assessment_id: uptake
  area: graph
  topic: Which products enter the cell
  outcome: supported
  summary: The disappearance of particular peptides depends on Opp. Free amino acid
    uptake persisted in the comparison. The time course in milk locates later digestion
    inside the cell and describes release of some amino acids.
  target_ids:
  - traitmech:000116
  evidence_ids:
  - source-10
  - source-5
  - source-11
- assessment_id: context
  area: graph
  topic: What the broader studies establish
  outcome: supported
  summary: The cross-community study suggests environmental filtering of gene expression.
    The review of peptide bioactivity discusses fermented foods. Neither establishes
    a causal regulatory pathway or an uptake route in the named bacterial strains.
  target_ids:
  - traitmech:000116
  evidence_ids:
  - source-15
  - source-16
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 15 excerpt occurrences matched the retained sources. The manifest covers
    16 files, with 15 awaiting receipt verification, 1 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000116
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
  - source-13
  - source-14
  - source-15
  - source-16
findings: []
actions: []
links:
- research/proteolysis-causal-sources-2026-12-17.json
- research/proteolysis-causal-research-2026-12-17.md
- history/records/proteolysis/2026-12-17T205029Z-codex-d32fde.yaml
limitations:
- The albumin growth experiment used NCIB 3610. The subtilisin sequence example represents
  the 168 background.
- The Wg2 proteinase digest and the transport studies address different questions.
  Neither the size of a fragment nor its presence in the digest proves uptake.
- The community comparison does not establish how a specific protease responds to
  substrate stoichiometry in any one strain.
tags:
- microbiology
- microbial-physiology
- proteolysis
- primary-evidence
```
