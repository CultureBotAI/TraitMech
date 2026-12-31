# Meiotic progression and self-fertilization in Paramecium

- Review: 20261216T154949Z-autogamy-paramecium-tfdp
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T09:12:38Z
- Finished UTC: 2026-12-16T15:49:49Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two DP paralogs contribute to progression through meiosis. The life-cycle evidence links a single retained product to two nuclei that fuse within the unpaired cell. The graph leaves other routes to autogamy open.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cd074d2b7e3c5682c80885c476a163331c3d006d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000622 | data/traits/physiology/autogamy.yaml | maintained | autogamy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000622 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000622 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000622 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000622 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000622 | The paired check verified 41 native files, one web extraction and 26 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000622 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000622 | The live reference check passed for UniProtKB:A0EC67, UniProtKB:A0BNU0. |
| live-abstract-attempt-1 | passed | False | traitmech:000622 | 2 unresolved, 5 verified in abstracts, 5 absent from abstracts. The two unresolved abstract lookups correspond to the passage on page 35 of Nobili and Luporini and the terminology passage from section 5.2.2 of Kaczmarska et al. The former matched the article PDF and the latter matched an author-posted text extraction. The original typeset terminology paper was not retrieved. |

## Scientific And Domain Assessments

### Union inside a single unpaired cell

identity: supported. Targets: traitmech:000622.

The life-cycle accounts and the terminology passage delimit autogamy. The timing qualification in the diatom paper does not dictate the Paramecium sequence.

### Contribution to meiotic progression

graph: supported. Targets: traitmech:000622.

Both single knockdowns increased the fraction of spindle-shaped micronuclei. The combined comparison showed the largest fraction. Reciprocal transcript estimates limit claims of specificity.

### Where the two nuclei arise

graph: supported. Targets: traitmech:000622.

The life-cycle diagram and two independent accounts support division of one retained product and union of the resulting sisters. The depletion experiments do not directly establish control of fusion.

### The marker evidence from another ciliate

evidence: supported. Targets: traitmech:000622.

The mt marker and fixed-cell observations support consideration of a different route. Low survival, possible somatic nuclear regeneration and inconsistent counts limit the interpretation.

### Paralog identity across two annotations

grounding: supported. Targets: traitmech:000622.

The stock 51 models are distinct. The related gene identifiers and the alignment of the entire shorter reference support the Tfdp1b assignment while leaving its N terminus open. The Tfdp1a sequence has an exact match.

### Source coverage and record history

provenance: supported. Targets: traitmech:000622.

Eleven excerpts matched original files or indexed abstracts. One existing terminology passage matched a text extraction. The manifest covers 24 files, with 19 awaiting receipt verification, 5 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:A0EC67-json; https://rest.uniprot.org/uniprotkb/A0EC67.json — Sequence and version | context_only | Tfdp1a translation PTET.51.1.P0890123 matches all 229 amino acids of entry A0EC67 version 87, sequence version 1. The UniProtKB name is at family level. The paper assigns Tfdp1a to the locus. |
| source-2 | source:ncbi:gene-5046066-summary-json; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene summary | context_only | The NCBI entry identifies the matched protein locus GSPATT00025620001 in Paramecium tetraurelia and describes its product as uncharacterized. No chromosome assignment is inferred. |
| source-3 | source:uniprot:A0BNU0-json; https://rest.uniprot.org/uniprotkb/A0BNU0.json — Residue correspondence | context_only | The entire 231-residue A0BNU0 sequence is identical to positions 3 to 233 of PTET.51.1.P1190091. This is the only such match in the 40,460 stock 51 translations checked. The first two positions in the newer model are outside the alignment. |
| source-4 | doi:10.1016/0014-4827(86)90492-1; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, nutritional response | supports | In the reported Paramecium system autogamy occurs in unpaired cells. During the early phase, feeding can reverse the initial response to starvation. |
| source-5 | source:ncbi:gene-5013389-summary-json; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene summary | context_only | The NCBI entry identifies the matched protein locus GSPATT00030846001 in Paramecium tetraurelia and describes its product as uncharacterized. No chromosome assignment is inferred. |
| source-6 | source:parameciumdb:gene-correspondence-51-g0890123-g1190091; https://paramecium.i2bc.paris-saclay.fr/cgi/tool/id_converter — G0890123 | context_only | The converter links PTET.51.1.G0890123 to GSPATG00025620001, consistent with the GSPATT00025620001 transcript designation and the exact 229-residue match. |
| source-7 | source:web:diatom-791344-section-5-2-2-json; https://www.researchgate.net/publication/259079699_Proposals_for_a_terminology_for_diatom_sexual_reproduction_auxospores_and_resting_stages — Section 5.2.2, opening sentence | context_only | The definition specifies two gametic nuclei in an undivided cell. The retained clause ends before a timing qualification for diatoms. The immediately preceding section on paedogamy concerns cellular gametes. |
| source-8 | source:interpro:IPR015648; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR015648/ — Family and member databases | context_only | IPR015648 includes PTHR12548. Both candidate sequences carry the DP family assignment. |
| source-9 | source:ncbi:taxonomy-74792-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — ScientificName and OtherNames | context_only | NCBI records Moneuplotes minuta at species rank and lists Euplotes minuta as a synonym. This resolves the name of the organism used in the A-25 study. |
| source-10 | source:uniprot:5888-TFDP-IPR015648-IPR003316-PF02319-json; https://rest.uniprot.org/uniprotkb/search — PTET.51.1.P0890123 | context_only | A0EC67 again matches the full 229 residues exactly. A broader family query does not add another exact match. |
| source-11 | doi:10.1128/ec.00258-10; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, life cycle | supports | The authors describe Paramecium tetraurelia autogamy as self-fertilization and place karyogamy between meiosis and assembly of the new macronuclear genome. |
| source-12 | doi:10.1017/S0016672300010740; https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2C3AD58617444113694F1CFF49B48B85/S0016672300010740a.pdf/maintenance-of-heterozygosity-at-the-mt-locus-after-autogamy-in-euplotes-minuta-ciliata-hypotrichida.pdf — Pages 35–36, Methods and Results 3(i) | supports | The authors trace marine strain A-25 to coastal sand near Pisa. Serially fixed specimens support formation of four pronuclei by division of two of eight meiotic products, with two pronuclei uniting in the same individual. Cytology could not resolve whether they came from the same meiotic product. |
| source-13 | source:parameciumdb:ptetraurelia-mac-51-annotation-v2-0-gff3; https://paramecium.i2bc.paris-saclay.fr/files/Paramecium/tetraurelia/51/annotations/ptetraurelia_mac_51/ptetraurelia_mac_51_annotation_v2.0.gff3 — Scaffold 89 | context_only | The T0890123 transcript belongs to G0890123. Its reverse-strand coding interval covers 199410 to 200099, consistent with 229 residues plus a stop. |
| source-14 | source:parameciumdb:ptetraurelia-mac-51-annotation-v2-0-protein-fa; https://paramecium.i2bc.paris-saclay.fr/files/Paramecium/tetraurelia/51/annotations/ptetraurelia_mac_51/ptetraurelia_mac_51_annotation_v2.0.protein.fa — PTET.51.1.P0890123 | context_only | The Tfdp1a translation is 229 residues. Its sequence occurs once in the file. Seventy-two translations have this length. |
| source-15 | source:uniprot:5888-229-233-aa-json; https://rest.uniprot.org/uniprotkb/search — PTET.51.1.P0890123 | context_only | A0EC67 was the only exact sequence match in the 72 entries of 229 residues. Its record uses the older GSPATT00025620001 identifier and links NCBI Gene 5046066 and XP_001460281.1. |
| source-16 | source:uniprot:5888-ptet-tfdp1a-tfdp1b-json; https://rest.uniprot.org/uniprotkb/search — Returned entries | context_only | This search for the two protein models, the corresponding gene models and the TFDP1A and TFDP1B names returned an empty results list. |
| source-17 | doi:10.1007/s42995-026-00378-1; https://pmc-oa-opendata.s3.amazonaws.com/PMC13198610.1/PMC13198610.1.pdf — Figure 1A | supports | The highlighted Tfdp1a and Tfdp1b rows show PTET.51.1.P0890123 and PTET.51.1.P1190091, respectively, with lengths of 229 and 233 residues. The two assignments require a separate sequence comparison. |
| source-18 | doi:10.1007/s42995-026-00378-1; https://pmc-oa-opendata.s3.amazonaws.com/PMC13198610.1/PMC13198610.1.xml — Methods, Figures 1 and 2 | supports | The authors study P. tetraurelia strain 51 and distinguish two proteins among 16 homologues. Figure 2A describes mitotic division of a retained meiotic product followed by union of the two daughter nuclei. This is a life-cycle diagram. |
| source-19 | source:pmc:PMC13198610-42995_2026_378_Fig1_HTML-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC13198610.1/42995_2026_378_Fig1_HTML.jpg — Panel A | supports | The orange rows give PTET.51.1.P0890123 for Tfdp1a at 229 residues and PTET.51.1.P1190091 for Tfdp1b at 233 residues. The figure distinguishes these proteins from the other homologues. |
| source-20 | source:pmc:PMC13198610-42995_2026_378_Fig4_HTML-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC13198610.1/42995_2026_378_Fig4_HTML.jpg — Panels A and G–I | supports | The authors use CenH3a and DNA labeling to distinguish micronuclear morphologies. Panel A orders control stages. The other micrographs are representative images after depletion. |
| source-21 | source:pmc:PMC13198610-42995_2026_378_MOESM1_ESM-docx; https://pmc-oa-opendata.s3.amazonaws.com/PMC13198610.1/42995_2026_378_MOESM1_ESM.docx — Table S3 | supports | The reported 97.62 percent alignment value concerns the two winged-helix domains. This is not a comparison of the complete proteins. |
| source-22 | doi:10.1093/gbe/evaa052; https://pmc-oa-opendata.s3.amazonaws.com/PMC7239694.1/PMC7239694.1.xml — Introduction | supports | The authors describe two meiotic divisions, retention and mitotic division of one haploid product, and union of the resulting gametic nuclei. The resulting homozygosity applies to this mechanism. |
| source-23 | source:uniprot:proteome:UP000000600:json; https://rest.uniprot.org/proteomes/UP000000600.json — Complete native object and cross-object identity checks | context_only | The complete native UP000000600 object identifies a Reference proteome for P.tetraurelia taxon5888, Stock d4-2, assembly GCA_000165425.1, unassembled WGS CAAL01000000 and BioSample SAMEA3138302. The object reports a BUSCO summary and a high-value CPD outlier. Those are database quality metadata, not assay-stock sequence authentication. The descriptive predicted-gene count and current component counts are not silently equated. P07463 directly cross-references this proteome. The stock51-derived1993 cam1 d4-622 experiment remains distinct from the reference assembly. No genomic equivalence or universal phenotype is asserted. |
| source-24 | source:ena:taxonomy:5888:json; https://www.ebi.ac.uk/ena/taxonomy/rest/tax-id/5888 — Complete native object and cross-object identity checks | context_only | The complete native ENA taxonomy object identifies taxId5888 as the formal species Paramecium tetraurelia, with ciliate lineage and Sonneborn1975 authority. Its taxId and boolean-like fields are strings. No active field is supplied or invented. Historical names/merged identifiers do not authenticate a culture, identify an experimental genotype, prove a discharge phenotype or create a TraitMech synonym. |

## Limits And Additional Notes

- Single knockdowns did not isolate the paralogs completely. Counts of nuclear morphology do not identify a direct transcriptional target, an exclusive arrest point or the fate of each nucleus.
- Stock 51 and the stock d4-2 reference proteome are distinct. The Tfdp1b reference is two residues shorter at the N terminus than the stock 51 model. Both entries infer protein existence by homology.
- The older Moneuplotes study measures genetic markers and fixed stages. Its Table 3 totals differ from the prose. Selection and possible somatic nuclear regeneration complicate the interpretation. One existing definition excerpt was checked against derived text.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T154949Z-autogamy-paramecium-tfdp
kind: record
repository: culturebotai/TraitMech
title: Meiotic progression and self-fertilization in Paramecium
started_at: '2026-12-16T09:12:38Z'
finished_at: '2026-12-16T15:49:49Z'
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
summary: The two DP paralogs contribute to progression through meiosis. The life-cycle
  evidence links a single retained product to two nuclei that fuse within the unpaired
  cell. The graph leaves other routes to autogamy open.
source:
  git_revision: cd074d2b7e3c5682c80885c476a163331c3d006d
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
    sha256: 2b90c03c16c9bf2043734bfccea5e2f997eb59121659969a48715a485a97e44e
    role: context
  - path: app/dashboard/priority.json
    sha256: 62de8b478e4b1bb8fe69cab2d96614e88e8bcbfcb65e2fa771d5e28d55837af1
    role: context
  - path: app/discussions/data.js
    sha256: bdd4a2b7c748f9bbafb0976ad5ccf8d07cc22f133765e6d41a22fabb6a7fbc7e
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/anisogamy.yaml
    sha256: 87500455584bd16e93c9e654d676e76277868c6bbebcce5785c883d8691a99a0
    role: context
  - path: data/traits/physiology/autogamy.yaml
    sha256: df86937dc8bf18f8f107ff1faaac17e227ce672583c72773baedf61fd41a1208
    role: target
  - path: data/traits/physiology/automixis.yaml
    sha256: d8addd2cb1293c1d00761b9b5e6b7f38e4d5ed2c106e28f4e945e678a58f3079
    role: context
  - path: data/traits/physiology/cytogamy.yaml
    sha256: 7c33aa1d1275b70865370ae3e79d30b182e8477eacbd4bb16ea540510d2a6514
    role: context
  - path: data/traits/physiology/heterothallism.yaml
    sha256: b9037b8fdbb778659e1a7cdaf333cfd6de6043149ad13f46ec4644f06df7dc8e
    role: context
  - path: data/traits/physiology/isogamy.yaml
    sha256: 3456ffc8ee259aa30d3406d2770845be4f3137f1b9f5eebee92f74db3b60d968
    role: context
  - path: data/traits/physiology/oogamy.yaml
    sha256: 631cad57e6980c9a414aa69ab0aca3008d55615433710e7ec8fcf639138194e5
    role: context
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
  - path: history/records/anisogamy/2026-10-05T125635Z-codex-9fccb1.yaml
    sha256: c7fd4d340749176bcffa5cf4015a1db2789fe4d48e6bcd770fc75bf2bd2730bd
    role: context
  - path: history/records/anisogamy/2026-10-05T132012Z-codex-a6b92e.yaml
    sha256: b7a8f6d4f3aff03d5ada82404e36ee69535b820e3e1dee8f86a714807e2b0930
    role: context
  - path: history/records/anisogamy/2026-10-05T141605Z-codex-9dccf9.yaml
    sha256: 63d1841d3870e9fc93b6d09ef5adc3ccc3306a7e56a6f6711477ea65f8e14742
    role: context
  - path: history/records/autogamy/2026-10-05T151935Z-codex-0c4e3d.yaml
    sha256: 5d3f1b66b7af7a0042147a2be97f048802c66e2bbc1956326d3619b71b499d6a
    role: context
  - path: history/records/autogamy/2026-10-05T161647Z-codex-0a479d.yaml
    sha256: 6327c30a35d373142622b37d9a2147f4e16c62241696497bf387515292e874ea
    role: context
  - path: history/records/autogamy/2026-10-05T171617Z-codex-f0e552.yaml
    sha256: ab31d05ab58c2f565962142f2fad21df4fd29431a3c3f170f25ee53d2a5de382
    role: context
  - path: history/records/autogamy/2026-10-05T171931Z-codex-6fd05f.yaml
    sha256: fc7b37d3997745de9393bb80e358262dc9abde0e3460632453bf99c6d765021a
    role: context
  - path: history/records/autogamy/2026-10-05T182229Z-codex-828a43.yaml
    sha256: 95747ef26eff98045d3b9353e3d9441d95d2198a8d6145507a380d86f54d20d8
    role: context
  - path: history/records/autogamy/2026-12-16T145453Z-codex-ded155.yaml
    sha256: 2ef4915d61dd699c0d0e6f734ecf8cd0fa8fef91432853aa325c356df07de3b8
    role: context
  - path: history/records/automixis/2026-10-05T182225Z-codex-0c73f0.yaml
    sha256: 0d40a5436abc81b799ee199de2637f91b7c446dffb19b125b747045de9a8c02b
    role: context
  - path: history/records/cytogamy/2026-10-05T161646Z-codex-52aa0c.yaml
    sha256: f5f3be19a933f6bcd6c0699a22854636cd33fdead2a832a5509a1de7bac4e8dd
    role: context
  - path: history/records/cytogamy/2026-10-05T162100Z-codex-ce8b1e.yaml
    sha256: 99a4c86c6ccab0b4f35e72a4dda854ab82a7edd27a348354ea0d67b35d950b02
    role: context
  - path: history/records/cytogamy/2026-10-05T182232Z-codex-44352d.yaml
    sha256: b215dd0e051c7342ba32da1f3eeb5b3d09123922765f9f1ad557cf46f4a982de
    role: context
  - path: history/records/heterothallism/2026-10-05T021135Z-codex-15cdd6.yaml
    sha256: b9128591c540e12a09a31a01830d56896d9aa53782cf3a1d770b29fd44744961
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 2ca1fa22fa45ebbbcaca507c69509023e457c46c85dd5c31712f9d8af657b2be
    role: context
  - path: pages/category/physiology.html
    sha256: a6f3adaef01b568e1033e3fea33159cbf0f69593848426049922704ef708f63b
    role: context
  - path: pages/data/traits.json
    sha256: 77758e3bd5683c3e78006875d59a73f186533a61ff87153070ad2357afbe172f
    role: context
  - path: pages/traits/physiology/autogamy.html
    sha256: b91f9795b1e531cd8b13346cc84064960b6cd4f8a71c60fc280d8886fc62622a
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b303ebbe73ede2c400646416f8d62f5f552babfd4031f254ff4803b778d74484
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0dfcac8336a8ed61ee98a31ce11da0f6264e12176ce0a0804adc077508316d20
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 73f45abb366da05724ae6e75e2ffff74cd6d7a0c2e69c90e44ab42ac33e8f015
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 2b6a638b9fcf3fd3c2d1221efe2da5b702ba279b087506cad7b8f260ffb2ac8f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7497d217db735f6bcac6aaa62f0881fc32dfc92e229a25ddf957fe8941893b7d
    role: context
  - path: research/autogamy-causal-research-2026-12-16.md
    sha256: 718f8c07d0ba5f19f570226e0348f7de698e20edfb2277362ec269bbf98f7160
    role: context
  - path: research/autogamy-causal-sources-2026-12-16.json
    sha256: 3ee15cebed72dcf60133768e7e9c41c75596d9c7cee09a98c1042c9277ba286b
    role: context
  - path: research/galvanotropism-causal-sources-2026-12-15.json
    sha256: 41248f37f03ce4dd805a3f0c3fe9a6c3a1fd5234396e22cea7b586aa9ad27d26
    role: context
  - path: research/mating_type_switching-causal-research-2026-12-15.md
    sha256: dd382d789b418464e21b1c2aef302e5e54c61895be36397fd65795f9008a7f20
    role: context
  - path: research/mating_type_switching-causal-sources-2026-12-15.json
    sha256: a716e56b6440d3b0ec1be1be8542950975f3ff266e6575999f3da71cb43b3837
    role: context
  - path: research/pseudobipolar_mating_system-causal-sources-2026-12-15.json
    sha256: af752b3a8352ac4ae8a4a7c54105a05e42a6a1d4088865afc5c2f34a24029f95
    role: context
  - path: research/thigmotropism-causal-sources-2026-12-15.json
    sha256: 7c57dbfde3a9a8d8736c2c066e3a9fe84c5169cf01d72edfd80bb6fced6105bc
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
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
  - path: scripts/add_anisogamy_trait.py
    sha256: 32a5b060d78847f2121b68dd07bc075b0543f39e721688593fc629afb309d192
    role: context
  - path: scripts/add_autogamy_trait.py
    sha256: 60f47b470ebf81e7974a383741565254bb6dbbec80dc08f5042d1008eb9604a5
    role: context
  - path: scripts/add_automixis_trait.py
    sha256: 72cc2408bcf655a5bef12f0e2cdec7392a2d9b92e2ed1db1ac8615707eea8b41
    role: context
  - path: scripts/add_cytogamy_trait.py
    sha256: 11f7be9bcdef251a549db16b237420b26502e48b9fab22c73a745b5b9ca18fe4
    role: context
  - path: scripts/add_heterothallism_trait.py
    sha256: 38f78895989e5fba9af23499b0ea406c2ef20ba29030c60d3d95a3aec22dcfbe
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
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/qualify_anisogamy_scope.py
    sha256: d893409e18f6ef98b9ea6c73216f1e5fc073653415a3ff0105e34b8af3208f7e
    role: context
  - path: scripts/qualify_autogamy_nuclear_origin.py
    sha256: 2c5608e2e7eb2a986e260aca07e4821eaf58f1d501947b4737371a9ccf93ae05
    role: context
  - path: scripts/qualify_cytogamy_scope.py
    sha256: 037d10d187fdc398408e62b4a14e16ca0b8d616f3742750169f62fd888db9151
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
  path: data/traits/physiology/autogamy.yaml
  target_id: traitmech:000622
  label: autogamy
  ownership_note: Separate meiotic progression and formation of gametic nuclei in
    an unpaired cell from later macronuclear changes and viability.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000622
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: A unique target for each paralog, the precise N terminus of Tfdp1b and
      the mechanism of preferential union in the other ciliate remain unresolved.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000622
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000622
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000622
  command: uv run --offline python .temp/causal-20261210/inspect_reproduction_final_v1.py
    reproduction v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000622
  command: uv run --offline python .temp/causal-20261210/verify_reproduction_products_v1.py
    reproduction v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 41 native files, one web extraction and 26 excerpt
    occurrences across the two records.
  target_ids:
  - traitmech:000622
  command: uv run --offline python .temp/causal-20261210/verify_reproduction_pairedself_sources_v1.py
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
  - traitmech:000622
  command: uv run --offline python .temp/causal-20261210/check_reproduction_candidates_v1.py
    reproduction check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:A0EC67, UniProtKB:A0BNU0.
  target_ids:
  - traitmech:000622
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/autog-canary --out .temp/causal-20261210/autog-canary-uniprot.tsv
    --accession A0EC67,A0BNU0
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 2 unresolved, 5 verified in abstracts, 5 absent from abstracts. The two
    unresolved abstract lookups correspond to the passage on page 35 of Nobili and
    Luporini and the terminology passage from section 5.2.2 of Kaczmarska et al. The
    former matched the article PDF and the latter matched an author-posted text extraction.
    The original typeset terminology paper was not retrieved.
  target_ids:
  - traitmech:000622
  command: just verify-snippets --record .temp/causal-20261210/autog-record-draft.yaml
    --out .temp/causal-20261210/autog-live-snippets.tsv --delay 10
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:A0EC67-json
  locator: https://rest.uniprot.org/uniprotkb/A0EC67.json — Sequence and version
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: Tfdp1a translation PTET.51.1.P0890123 matches all 229 amino acids of entry
    A0EC67 version 87, sequence version 1. The UniProtKB name is at family level.
    The paper assigns Tfdp1a to the locus.
  snapshot_sha256: a92abc1ded7dde9c8cbcd4a8b93e5c13c23afcbe59360311692873892439859a
- evidence_id: source-2
  kind: database
  reference: source:ncbi:gene-5046066-summary-json
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene summary
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: The NCBI entry identifies the matched protein locus GSPATT00025620001 in
    Paramecium tetraurelia and describes its product as uncharacterized. No chromosome
    assignment is inferred.
  snapshot_sha256: 0078196fd02019d71691364b4b7b93fd20d125ca6010ec679aa45932b65cbf55
- evidence_id: source-3
  kind: database
  reference: source:uniprot:A0BNU0-json
  locator: https://rest.uniprot.org/uniprotkb/A0BNU0.json — Residue correspondence
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: The entire 231-residue A0BNU0 sequence is identical to positions 3 to 233
    of PTET.51.1.P1190091. This is the only such match in the 40,460 stock 51 translations
    checked. The first two positions in the newer model are outside the alignment.
  snapshot_sha256: c06acfb44460ee4034f38b049853e0e8981ff73cc567a19bfbb88a300975072f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1016/0014-4827(86)90492-1
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, nutritional
    response
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: supports
  summary: In the reported Paramecium system autogamy occurs in unpaired cells. During
    the early phase, feeding can reverse the initial response to starvation.
  snapshot_sha256: db5284637431396a804f9818e2d988b47a8cda828d8d770a7c6faf8bdb331784
- evidence_id: source-5
  kind: database
  reference: source:ncbi:gene-5013389-summary-json
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene summary
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: The NCBI entry identifies the matched protein locus GSPATT00030846001 in
    Paramecium tetraurelia and describes its product as uncharacterized. No chromosome
    assignment is inferred.
  snapshot_sha256: 1d8ef364973ef4e59d9973eb998b5bdff2b82a3cc2ed9fb3751f6088f2e60546
- evidence_id: source-6
  kind: database
  reference: source:parameciumdb:gene-correspondence-51-g0890123-g1190091
  locator: https://paramecium.i2bc.paris-saclay.fr/cgi/tool/id_converter — G0890123
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: The converter links PTET.51.1.G0890123 to GSPATG00025620001, consistent
    with the GSPATT00025620001 transcript designation and the exact 229-residue match.
  snapshot_sha256: 76270179d7d5a23152e2a3b33bd4b93e581af3d20fb310f24404641477f382a1
- evidence_id: source-7
  kind: authority
  reference: source:web:diatom-791344-section-5-2-2-json
  locator: https://www.researchgate.net/publication/259079699_Proposals_for_a_terminology_for_diatom_sexual_reproduction_auxospores_and_resting_stages
    — Section 5.2.2, opening sentence
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: The definition specifies two gametic nuclei in an undivided cell. The retained
    clause ends before a timing qualification for diatoms. The immediately preceding
    section on paedogamy concerns cellular gametes.
  snapshot_sha256: 61cfd4b76a1b565b43bf0e975dbc18c1c3f7c7802dee3c3d1258f7592b0cab6e
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR015648
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR015648/ — Family and
    member databases
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: IPR015648 includes PTHR12548. Both candidate sequences carry the DP family
    assignment.
  snapshot_sha256: 4ac427af3d5b906b3e1415e72abfd3c814b7ccf6a16edbc25683a4942aaa7e2d
- evidence_id: source-9
  kind: database
  reference: source:ncbi:taxonomy-74792-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — ScientificName
    and OtherNames
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: NCBI records Moneuplotes minuta at species rank and lists Euplotes minuta
    as a synonym. This resolves the name of the organism used in the A-25 study.
  snapshot_sha256: 20d295289e479afaa951aa10f32f62fde9e576c7614335e16fbe93023be3a98b
- evidence_id: source-10
  kind: database
  reference: source:uniprot:5888-TFDP-IPR015648-IPR003316-PF02319-json
  locator: https://rest.uniprot.org/uniprotkb/search — PTET.51.1.P0890123
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: A0EC67 again matches the full 229 residues exactly. A broader family query
    does not add another exact match.
  snapshot_sha256: 01b49f2cdce5519cd18edb7816130f3727b700a221139b10a1e3ba6d1c995853
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1128/ec.00258-10
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, life
    cycle
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: supports
  summary: The authors describe Paramecium tetraurelia autogamy as self-fertilization
    and place karyogamy between meiosis and assembly of the new macronuclear genome.
  snapshot_sha256: 2c5e4ccb0c2d725e272080e17f412baef43563f25e19ffb23265d9392281d289
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1017/S0016672300010740
  locator: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2C3AD58617444113694F1CFF49B48B85/S0016672300010740a.pdf/maintenance-of-heterozygosity-at-the-mt-locus-after-autogamy-in-euplotes-minuta-ciliata-hypotrichida.pdf
    — Pages 35–36, Methods and Results 3(i)
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: supports
  summary: The authors trace marine strain A-25 to coastal sand near Pisa. Serially
    fixed specimens support formation of four pronuclei by division of two of eight
    meiotic products, with two pronuclei uniting in the same individual. Cytology
    could not resolve whether they came from the same meiotic product.
  snapshot_sha256: e54b8934a1d6be907ff07968a64688a51536591954851195588e89c091cc33ed
- evidence_id: source-13
  kind: database
  reference: source:parameciumdb:ptetraurelia-mac-51-annotation-v2-0-gff3
  locator: https://paramecium.i2bc.paris-saclay.fr/files/Paramecium/tetraurelia/51/annotations/ptetraurelia_mac_51/ptetraurelia_mac_51_annotation_v2.0.gff3
    — Scaffold 89
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: The T0890123 transcript belongs to G0890123. Its reverse-strand coding
    interval covers 199410 to 200099, consistent with 229 residues plus a stop.
  snapshot_sha256: 3a78fd82292774f7f215800ef2b1da35488f89fa956a98b4a5ac9d7875c22778
- evidence_id: source-14
  kind: database
  reference: source:parameciumdb:ptetraurelia-mac-51-annotation-v2-0-protein-fa
  locator: https://paramecium.i2bc.paris-saclay.fr/files/Paramecium/tetraurelia/51/annotations/ptetraurelia_mac_51/ptetraurelia_mac_51_annotation_v2.0.protein.fa
    — PTET.51.1.P0890123
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: The Tfdp1a translation is 229 residues. Its sequence occurs once in the
    file. Seventy-two translations have this length.
  snapshot_sha256: 6f49ff5b4add1f25829bfa8bee5ec6f0d863685213586650e986382fd9d90f28
- evidence_id: source-15
  kind: database
  reference: source:uniprot:5888-229-233-aa-json
  locator: https://rest.uniprot.org/uniprotkb/search — PTET.51.1.P0890123
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: A0EC67 was the only exact sequence match in the 72 entries of 229 residues.
    Its record uses the older GSPATT00025620001 identifier and links NCBI Gene 5046066
    and XP_001460281.1.
  snapshot_sha256: d942040c716c2fd39ccf2264e0835a00a30e4e0eb770cc403f362159b6d28199
- evidence_id: source-16
  kind: database
  reference: source:uniprot:5888-ptet-tfdp1a-tfdp1b-json
  locator: https://rest.uniprot.org/uniprotkb/search — Returned entries
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: This search for the two protein models, the corresponding gene models and
    the TFDP1A and TFDP1B names returned an empty results list.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.1007/s42995-026-00378-1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13198610.1/PMC13198610.1.pdf
    — Figure 1A
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: supports
  summary: The highlighted Tfdp1a and Tfdp1b rows show PTET.51.1.P0890123 and PTET.51.1.P1190091,
    respectively, with lengths of 229 and 233 residues. The two assignments require
    a separate sequence comparison.
  snapshot_sha256: 9822fa704a948d7040bd4c991c8d74042a2b9b66e7dfe88dcd11dfc632d85438
- evidence_id: source-18
  kind: primary_source
  reference: doi:10.1007/s42995-026-00378-1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13198610.1/PMC13198610.1.xml
    — Methods, Figures 1 and 2
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: supports
  summary: The authors study P. tetraurelia strain 51 and distinguish two proteins
    among 16 homologues. Figure 2A describes mitotic division of a retained meiotic
    product followed by union of the two daughter nuclei. This is a life-cycle diagram.
  snapshot_sha256: 9f29dafc4c377f48f5103ee72c97acc3d78eb34539f22db50f3210055a786013
- evidence_id: source-19
  kind: primary_source
  reference: source:pmc:PMC13198610-42995_2026_378_Fig1_HTML-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13198610.1/42995_2026_378_Fig1_HTML.jpg
    — Panel A
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: supports
  summary: The orange rows give PTET.51.1.P0890123 for Tfdp1a at 229 residues and
    PTET.51.1.P1190091 for Tfdp1b at 233 residues. The figure distinguishes these
    proteins from the other homologues.
  snapshot_sha256: ad3f6e96ccca761ac5561cc99514c4fd75070ef41848bb090143fef4b24c23b4
- evidence_id: source-20
  kind: primary_source
  reference: source:pmc:PMC13198610-42995_2026_378_Fig4_HTML-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13198610.1/42995_2026_378_Fig4_HTML.jpg
    — Panels A and G–I
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: supports
  summary: The authors use CenH3a and DNA labeling to distinguish micronuclear morphologies.
    Panel A orders control stages. The other micrographs are representative images
    after depletion.
  snapshot_sha256: 84dba09c8080984eac7169e74c844e6a4f4177636c74d23ba745f682c4272f1e
- evidence_id: source-21
  kind: primary_source
  reference: source:pmc:PMC13198610-42995_2026_378_MOESM1_ESM-docx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13198610.1/42995_2026_378_MOESM1_ESM.docx
    — Table S3
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: supports
  summary: The reported 97.62 percent alignment value concerns the two winged-helix
    domains. This is not a comparison of the complete proteins.
  snapshot_sha256: 59d1434215a0f30073fc5738e15def4e1c315fe7424903938875a729b30c28c7
- evidence_id: source-22
  kind: primary_source
  reference: doi:10.1093/gbe/evaa052
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7239694.1/PMC7239694.1.xml
    — Introduction
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: supports
  summary: The authors describe two meiotic divisions, retention and mitotic division
    of one haploid product, and union of the resulting gametic nuclei. The resulting
    homozygosity applies to this mechanism.
  snapshot_sha256: 0f821c86b0e39c48e76247f681cd8cb5625f42051805538bfd0dfe2e184ca6eb
- evidence_id: source-23
  kind: database
  reference: source:uniprot:proteome:UP000000600:json
  locator: https://rest.uniprot.org/proteomes/UP000000600.json — Complete native object
    and cross-object identity checks
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: The complete native UP000000600 object identifies a Reference proteome
    for P.tetraurelia taxon5888, Stock d4-2, assembly GCA_000165425.1, unassembled
    WGS CAAL01000000 and BioSample SAMEA3138302. The object reports a BUSCO summary
    and a high-value CPD outlier. Those are database quality metadata, not assay-stock
    sequence authentication. The descriptive predicted-gene count and current component
    counts are not silently equated. P07463 directly cross-references this proteome.
    The stock51-derived1993 cam1 d4-622 experiment remains distinct from the reference
    assembly. No genomic equivalence or universal phenotype is asserted.
  snapshot_sha256: 6af0e65744c2010377515cf85d5b39edd723efa9767328ebff66eac7d346bbca
- evidence_id: source-24
  kind: database
  reference: source:ena:taxonomy:5888:json
  locator: https://www.ebi.ac.uk/ena/taxonomy/rest/tax-id/5888 — Complete native object
    and cross-object identity checks
  accessed_at: '2026-12-16T14:52:31.125319Z'
  support: context_only
  summary: The complete native ENA taxonomy object identifies taxId5888 as the formal
    species Paramecium tetraurelia, with ciliate lineage and Sonneborn1975 authority.
    Its taxId and boolean-like fields are strings. No active field is supplied or
    invented. Historical names/merged identifiers do not authenticate a culture, identify
    an experimental genotype, prove a discharge phenotype or create a TraitMech synonym.
  snapshot_sha256: 32e2fd3cdbcb32e6fab085f51738111a1d695a8e8a1159e754fb8c601d413a3c
assessments:
- assessment_id: definition
  area: identity
  topic: Union inside a single unpaired cell
  outcome: supported
  summary: The life-cycle accounts and the terminology passage delimit autogamy. The
    timing qualification in the diatom paper does not dictate the Paramecium sequence.
  target_ids:
  - traitmech:000622
  evidence_ids:
  - source-4
  - source-11
  - source-7
- assessment_id: paralogs
  area: graph
  topic: Contribution to meiotic progression
  outcome: supported
  summary: Both single knockdowns increased the fraction of spindle-shaped micronuclei.
    The combined comparison showed the largest fraction. Reciprocal transcript estimates
    limit claims of specificity.
  target_ids:
  - traitmech:000622
  evidence_ids:
  - source-18
  - source-17
  - source-20
  - source-21
- assessment_id: fusion
  area: graph
  topic: Where the two nuclei arise
  outcome: supported
  summary: The life-cycle diagram and two independent accounts support division of
    one retained product and union of the resulting sisters. The depletion experiments
    do not directly establish control of fusion.
  target_ids:
  - traitmech:000622
  evidence_ids:
  - source-18
  - source-22
  - source-11
- assessment_id: comparison
  area: evidence
  topic: The marker evidence from another ciliate
  outcome: supported
  summary: The mt marker and fixed-cell observations support consideration of a different
    route. Low survival, possible somatic nuclear regeneration and inconsistent counts
    limit the interpretation.
  target_ids:
  - traitmech:000622
  evidence_ids:
  - source-12
  - source-9
- assessment_id: reference
  area: grounding
  topic: Paralog identity across two annotations
  outcome: supported
  summary: The stock 51 models are distinct. The related gene identifiers and the
    alignment of the entire shorter reference support the Tfdp1b assignment while
    leaving its N terminus open. The Tfdp1a sequence has an exact match.
  target_ids:
  - traitmech:000622
  evidence_ids:
  - source-19
  - source-6
  - source-13
  - source-14
  - source-1
  - source-3
  - source-2
  - source-5
  - source-8
  - source-10
  - source-15
  - source-16
  - source-23
  - source-24
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: Eleven excerpts matched original files or indexed abstracts. One existing
    terminology passage matched a text extraction. The manifest covers 24 files, with
    19 awaiting receipt verification, 5 locally imported with publication pending.
    Each record has its own event history and a linked source revision. The check
    compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000622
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
  - source-17
  - source-18
  - source-19
  - source-20
  - source-21
  - source-22
  - source-23
  - source-24
findings: []
actions: []
links:
- research/autogamy-causal-sources-2026-12-16.json
- research/autogamy-causal-research-2026-12-16.md
- history/records/autogamy/2026-12-16T145453Z-codex-ded155.yaml
limitations:
- Single knockdowns did not isolate the paralogs completely. Counts of nuclear morphology
  do not identify a direct transcriptional target, an exclusive arrest point or the
  fate of each nucleus.
- Stock 51 and the stock d4-2 reference proteome are distinct. The Tfdp1b reference
  is two residues shorter at the N terminus than the stock 51 model. Both entries
  infer protein existence by homology.
- The older Moneuplotes study measures genetic markers and fixed stages. Its Table
  3 totals differ from the prose. Selection and possible somatic nuclear regeneration
  complicate the interpretation. One existing definition excerpt was checked against
  derived text.
tags:
- microbiology
- ciliate-genetics
- autogamy
- primary-evidence
```
