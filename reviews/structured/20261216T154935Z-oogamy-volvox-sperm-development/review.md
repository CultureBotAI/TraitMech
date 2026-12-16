# Sperm development and fertilization in Volvox

- Review: 20261216T154935Z-oogamy-volvox-sperm-development
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T05:09:52Z
- Finished UTC: 2026-12-16T15:49:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

VSR1 and MID contribute to sperm differentiation in the tested lines. Crosses support the connection from sperm formation to fertilization. Egg immotility defines the phenotype but its developmental cause remains open.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cd074d2b7e3c5682c80885c476a163331c3d006d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000621 | data/traits/physiology/oogamy.yaml | maintained | oogamy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000621 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000621 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000621 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000621 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000621 | The paired check verified 39 native files and 26 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000621 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000621 | The live reference check passed for UniProtKB:D8U7F8. |
| live-abstract-attempt-1 | failed | False | traitmech:000621 | 2 unresolved, 9 absent from abstracts, 1 verified in abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | passed | False | traitmech:000621 | 1 unresolved, 10 absent from abstracts, 1 verified in abstracts. The final command returned zero but left the AlgaeTraits DOI unresolved. The article PDF supplied the quotation. |

## Scientific And Domain Assessments

### Egg motility and size

identity: supported. Targets: traitmech:000621.

The source definitions and comparative evidence support an immotile egg and a smaller male gamete. The graph follows one volvocine route through development of the male partner. The natural images are independent observations of stages.

### Differentiation after early patterning

graph: supported. Targets: traitmech:000621.

The developmental comparisons separate early patterning of male reproductive precursors from packet formation. Loss and restoration support a contribution from VSR1. Protein association and expression measurements leave the direct targets open. The plot labels clarify the gene order in Figure 4.

### Genetic evidence for sperm formation

graph: supported. Targets: traitmech:000621.

A female background expressing tagged MID produced sperm packets. The other tested variants help separate detectable expression from functional activity. Control and experimental counts concern spheroids, so they are not frequencies of fertilization.

### Independent evidence for completion

evidence: supported. Targets: traitmech:000621.

The crosses support fertilization and viable offspring in the experimental lines. Viability combines germination and subsequent survival. Segregation among survivors does not establish the initial genotype distribution. The natural isolates have a separate provenance.

### One current protein reference

grounding: supported. Targets: traitmech:000621.

The alignment links the published VSR1 sequence to D8U7F8 through three exact blocks while leaving major differences between models. The retired MID identifier and UniParc history cannot supply a current exact protein reference.

### Source coverage and record history

provenance: supported. Targets: traitmech:000621.

All 12 excerpts matched native sources. The manifest covers 24 files, with 17 awaiting receipt verification, 7 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:UP000001058-protein-fasta; https://rest.uniprot.org/uniprotkb/stream — Header and sequence checks | context_only | The file contains 14,335 distinct accessions for taxon 3068. That count matches the proteome record. All eleven proteins from the prior query match their respective FASTA entries exactly. |
| source-2 | doi:10.1126/science.1186222; https://pmc-oa-opendata.s3.amazonaws.com/PMC2880461.1/PMC2880461.1.xml — Mating locus comparison and acknowledgments | supports | Ferris and colleagues identify MID and MTD1 in the Volvox male mating locus and list GU784916 among the deposits. GenBank specifies the strain and assigns the MID1m translation in this particular record. |
| source-3 | doi:10.1186/s12915-024-01878-1; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11007952/fullTextXML — Background, paragraph on the origin of the sexes | context_only | The authors distinguish anisogamy by the size dimorphism between gametes. They treat oogamy as a special case with large immotile female gametes. This supports the parent relation. Their wording describes motile male gametes and cannot settle the broader exception for red algae. |
| source-4 | source:ncbi:GU784916-male-locus-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — GenBank source and publication | context_only | The record identifies the male strain Adam, taxon 3068, and cites Ferris and colleagues (PMID 20395508). It describes a complete male mating locus but contains four annotated gaps. |
| source-5 | source:uniprot:Volvox-GU784916-MID-json; https://rest.uniprot.org/uniprotkb/search — UniProtKB search results | context_only | The query returned an empty results list. It tested the male locus accession as an EMBL cross-reference and selected MID names within the Volvox carteri taxon. This search supplies no current UniProtKB example for MID. |
| source-6 | doi:10.1371/journal.pbio.1001904; https://pmc-oa-opendata.s3.amazonaws.com/PMC4086717.1/PMC4086717.1.pdf — Pages 4–5, Figure 2 | supports | Female Eve, male AichiM and a pseudomale are shown separately. Panels F and G compare sperm packets at a different scale from H and I, which show individual sperm. Panel E depicts a zygote from a cross. Functional sperm occurred alongside defective morphology in the pseudomale. The progeny comparison concerns a single cross. |
| source-7 | doi:10.1371/journal.pbio.1001904; https://pmc-oa-opendata.s3.amazonaws.com/PMC4086717.1/PMC4086717.1.xml — Results on spermatogenesis and Figure 2 | supports | Expression of male MID in the female background redirected presumptive egg cells to make sperm packets. The paper reports the same phenotype for untagged and tagged lines. The original number of presumptive gametes and early patterning can persist despite changed fate. |
| source-8 | source:uniprot:ADI46915-uniparc-json; https://rest.uniprot.org/uniparc/search — Unique result UPI0001DAEEF6 | context_only | All 163 residues match ADI46915.1 in the Adam male locus. The search associates this sequence with taxon 3068 and accession D9CJ55.1. The search lists two cross-references but does not report their active status. |
| source-9 | source:pmc:PMC4086717-table-S2-docx; https://pmc-oa-opendata.s3.amazonaws.com/PMC4086717.1/pbio.1001904.s012.docx — Table S2, AichiM, Eve and Eve::VcMID-BH | supports | The authors scored sperm packets in 216 of 216 AichiM spheroids, zero of 283 Eve spheroids and 205 of 205 spheroids expressing tagged VcMID in a female background. Egg scores were complementary in those rows. |
| source-10 | source:uniprot:D9CJ55-json; https://rest.uniprot.org/uniprotkb/D9CJ55.json — Inactive entry D9CJ55 | context_only | UniProt marks the entry deleted because it was outside a reference proteome. Its UniParc pointer leads to UPI0001DAEEF6, the exact match to ADI46915.1. The archived sequence cannot serve as an active UniProtKB example. |
| source-11 | source:pmc:PMC4086717-table-S3-docx; https://pmc-oa-opendata.s3.amazonaws.com/PMC4086717.1/pbio.1001904.s013.docx — Table S3, parental and derived strains | context_only | Eve (UTEX 1885) is female and AichiM (NIES 398) male. E15 derives from Eve and A18 from AichiM. The two VcMID-expressing pseudomale lines in the female background derive from E15. The male tagged line derives from A18. |
| source-12 | source:uniprot:UPI0001DAEEF6-uniparc-json; https://rest.uniprot.org/uniparc/UPI0001DAEEF6.json — UniParc cross-references | context_only | The record lists two references to the same 163-residue MID1m sequence in taxon 3068. EMBL ADI46915 version 1 is active. UniProtKB D9CJ55 version 1 is inactive. The inactive pointer agrees with the direct UniProtKB entry. |
| source-13 | source:pmc:PMC4086717-table-S1-docx; https://pmc-oa-opendata.s3.amazonaws.com/PMC4086717.1/pbio.1001904.s011.docx — Table S1, combined rows | supports | Across three trials per cross, the study scored 695 zygotes for Eve × AichiM and 550 for the cross of the hp1 pseudofemale with AichiM. Germination was 73% and 44%, respectively. Survival among germlings was 97% and 50%. |
| source-14 | doi:10.1186/s40529-018-0227-9; https://pmc-oa-opendata.s3.amazonaws.com/PMC5882469.1/PMC5882469.1.xml — Background and Figure 2 | supports | The authors explicitly describe the species as oogamous. They distinguish sperm packets, eggs and mature zygotes in two named Taiwanese strains. Female spheroids contained 22–28 eggs. The Results describe possible fertilization. These observations cannot resolve each fusion event or establish a gamete-size ratio from whole packets. |
| source-15 | source:pmc:PMC5882469-figure2-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC5882469.1/40529_2018_227_Fig2_HTML.jpg — Figure 2a–e | supports | Panel a shows developing male spheroids. The sperm packets labeled S vary in relative abundance across panels b–d. Panel e shows multiple large cells labeled E in a female spheroid. The scale bars and the objects being counted differ across panels. The packets contain multiple gametes. |
| source-16 | source:uniprot:UP000001058-json; https://rest.uniprot.org/proteomes/UP000001058.json — Registry and components | context_only | Taxon 3068 and strain Eve link to GCA_000143455.1. The 14,335 proteins in this capture belong to the unassembled whole-genome shotgun component. The gene count is 14,333. The plastid component lists zero proteins. |
| source-17 | source:uniprot:taxonomy-3068-json; https://rest.uniprot.org/taxonomy/3068.json — Taxon 3068 | context_only | Volvox carteri f. nagariensis is a form within Volvox carteri, taxon 3067. At retrieval the entry recorded a single reference proteome and no reviewed protein entries. |
| source-18 | doi:10.5194/essd-15-2711-2023; https://biblio.ugent.be/publication/01HMZXXXMAHBXSPQ9KMVGSJ2AB/file/01HMZZ2PM0SGTY86XPHB4YK4JF.pdf — Figure 2 and caption, page 2715 | context_only | The life cycle diagrams are schematic. The caption describes the larger female gamete as nonmotile and specifies a red-algal exception to motility of the smaller male gamete. A packet of gametes is not the unit of the comparison. |
| source-19 | doi:10.1073/pnas.2305099120; https://pmc-oa-opendata.s3.amazonaws.com/PMC10629530.1/PMC10629530.1.pdf — Page 5, Figure 3B–I | supports | The early male mutant and wild type both have many presumptive reproductive cells. At the late stage the mutant shows vegetative juveniles, whereas sperm packets appear in the wild type and rescued male. The blot concerns the tagged rescue. Representative images do not quantify penetrance or establish equivalence of rescue to wild type. |
| source-20 | source:pmc:PMC10629530-dataset-s1-txt; https://pmc-oa-opendata.s3.amazonaws.com/PMC10629530.1/pnas.2305099120.sd01.txt — Dataset S1, VcRWP2 | context_only | The published alignment has 2,832 columns. The ungapped VcRWP2 sequence has 1,884 residues. None of the eleven UniProt candidates is an exact match. |
| source-21 | source:pmc:PMC10629530-appendix-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC10629530.1/pnas.2305099120.sapp.pdf — Table S4, page 7 | supports | One Eve cross with a rescued male yielded eight genotype groups totaling 70 progeny. The combined gametogenesis and fertility score was negative in unrescued mutants of both sexes (12 female and 11 male), positive in rescued mutants (7 female and 8 male), and positive in all 32 progeny bearing wild-type VSR1. These totals are reconstructed from the table. They count progeny of a cross and provide no direct measurement of gamete size, fusion probability or sex ratio in nature. |
| source-22 | doi:10.1073/pnas.2305099120; https://pmc-oa-opendata.s3.amazonaws.com/PMC10629530.1/PMC10629530.1.xml — Volvox Results and Figure 3B–I | supports | The paper identifies VSR1 as RWP2, Vocar.0014s0106. Several male mutants retained initial sexual patterning but the presumptive sperm precursors produced vegetative progeny. Tagged VSR1 restored sperm packet production in a representative mutant background. |
| source-23 | source:ncbi:gene-9625037-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Gene and related sequences | context_only | The Eve record for taxon 3068 links VOLCADRAFT_118787 to XM_002954541.1, XP_002954587.1, GL378365.1, EFJ44228.1 and UniProtKB D8U7F8. RefSeq labels the entry provisional. |
| source-24 | source:uniprot:Volvox-VSR1-RWP2-MID-json; https://rest.uniprot.org/uniprotkb/search — UniProtKB results and features | context_only | All 11 entries belong to UP000001058 and carry IPR003035. Two exceed 1,700 residues. D8U7F8 has an RWP-RK domain near the C terminus at positions 1691–1775. The domain in D8U5A9 occurs near the opposite end at positions 6–88. A domain identifier common to these proteins cannot identify VSR1. |

## Limits And Additional Notes

- The evidence addresses male differentiation, fertilization and egg phenotype. How immotility and final gamete size arise remains open.
- The tagged protein association and gene expression comparisons leave direct targets unresolved. The GSM1 and GSP1 panel order in the Figure 4 caption differs from the plotted labels.
- The natural Taiwan images show separate stages. They cannot establish a size ratio, motility or a time course for an individual pair.
- The retired MID accession and archival sequence did not supply a current exact UniProt example. The MID node retains its published functional evidence.
- The author sequence and UniProt D8U7F8 share three ordered exact regions totaling 1,695 residues. Different gene models preclude a claim of complete sequence identity.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T154935Z-oogamy-volvox-sperm-development
kind: record
repository: culturebotai/TraitMech
title: Sperm development and fertilization in Volvox
started_at: '2026-12-16T05:09:52Z'
finished_at: '2026-12-16T15:49:35Z'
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
summary: VSR1 and MID contribute to sperm differentiation in the tested lines. Crosses
  support the connection from sperm formation to fertilization. Egg immotility defines
  the phenotype but its developmental cause remains open.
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
    role: context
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
  - path: history/records/oogamy/2026-12-16T145435Z-codex-11c2b5.yaml
    sha256: 350e200c8d7d1f541b86d9ed6d3c8405187ddf4758df2ddbcb545a0ab8db74d4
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
  - path: pages/traits/physiology/oogamy.html
    sha256: 73ebba7081d67b11b3dd1c7723f7be0ee5cd9cefb49ef66f365f7efa2b4ac343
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
  - path: research/galvanotropism-causal-sources-2026-12-15.json
    sha256: 41248f37f03ce4dd805a3f0c3fe9a6c3a1fd5234396e22cea7b586aa9ad27d26
    role: context
  - path: research/mating_type_switching-causal-research-2026-12-15.md
    sha256: dd382d789b418464e21b1c2aef302e5e54c61895be36397fd65795f9008a7f20
    role: context
  - path: research/mating_type_switching-causal-sources-2026-12-15.json
    sha256: a716e56b6440d3b0ec1be1be8542950975f3ff266e6575999f3da71cb43b3837
    role: context
  - path: research/oogamy-causal-research-2026-12-16.md
    sha256: 6b20ebc5d7e35d48553843bfb328a76b968c95305bf6f7029b43c9ed8301f055
    role: context
  - path: research/oogamy-causal-sources-2026-12-16.json
    sha256: b372a467f8b40135b229205ff791160e650bf81b6c06215bd1ddebc1b7211a42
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
  path: data/traits/physiology/oogamy.yaml
  target_id: traitmech:000621
  label: oogamy
  ownership_note: Assess Volvox gamete differentiation and fertility separately from
    gamete size, motility, sex determination and mating system.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000621
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The origin of egg immotility, the mechanism specifying final sizes and
      the complete experimental allele sequences remain open.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000621
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000621
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000621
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
  - traitmech:000621
  command: uv run --offline python .temp/causal-20261210/verify_reproduction_products_v1.py
    reproduction v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 39 native files and 26 excerpt occurrences across
    the two records.
  target_ids:
  - traitmech:000621
  command: uv run --offline python .temp/causal-20261210/verify_reproduction_gametes_sources_v1.py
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
  - traitmech:000621
  command: uv run --offline python .temp/causal-20261210/check_reproduction_candidates_v1.py
    reproduction check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:D8U7F8.
  target_ids:
  - traitmech:000621
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/oog-canary --out .temp/causal-20261210/oog-canary-uniprot.tsv
    --accession D8U7F8
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 2 unresolved, 9 absent from abstracts, 1 verified in abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000621
  command: just verify-snippets --record .temp/causal-20261210/oog-record-draft.yaml
    --out .temp/causal-20261210/oog-live-snippets.tsv --delay 3
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: passed
  required: false
  summary: 1 unresolved, 10 absent from abstracts, 1 verified in abstracts. The final
    command returned zero but left the AlgaeTraits DOI unresolved. The article PDF
    supplied the quotation.
  target_ids:
  - traitmech:000621
  command: just verify-snippets --record .temp/causal-20261210/oog-record-draft.yaml
    --out .temp/causal-20261210/oog-live-snippets-v2.tsv --delay 8
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:UP000001058-protein-fasta
  locator: https://rest.uniprot.org/uniprotkb/stream — Header and sequence checks
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: The file contains 14,335 distinct accessions for taxon 3068. That count
    matches the proteome record. All eleven proteins from the prior query match their
    respective FASTA entries exactly.
  snapshot_sha256: bc94db57b1c8f151a39203ac98e715cff75fc477127fe0e321073cb93888782b
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1126/science.1186222
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2880461.1/PMC2880461.1.xml
    — Mating locus comparison and acknowledgments
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: supports
  summary: Ferris and colleagues identify MID and MTD1 in the Volvox male mating locus
    and list GU784916 among the deposits. GenBank specifies the strain and assigns
    the MID1m translation in this particular record.
  snapshot_sha256: ff818c3eef8527c75f277374895efac74a6ad116cd47dd7f417ddc9c96840d05
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1186/s12915-024-01878-1
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11007952/fullTextXML
    — Background, paragraph on the origin of the sexes
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: The authors distinguish anisogamy by the size dimorphism between gametes.
    They treat oogamy as a special case with large immotile female gametes. This supports
    the parent relation. Their wording describes motile male gametes and cannot settle
    the broader exception for red algae.
  snapshot_sha256: 97f8acdb1701daaab7d7be26e7f83373e3e28b33f48f1fe42b31eda90c44f507
- evidence_id: source-4
  kind: database
  reference: source:ncbi:GU784916-male-locus-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — GenBank source
    and publication
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: The record identifies the male strain Adam, taxon 3068, and cites Ferris
    and colleagues (PMID 20395508). It describes a complete male mating locus but
    contains four annotated gaps.
  snapshot_sha256: f35caa04f10440d94700dbafec43c49f5465bf21e91c724a9701d90596ada556
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Volvox-GU784916-MID-json
  locator: https://rest.uniprot.org/uniprotkb/search — UniProtKB search results
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: The query returned an empty results list. It tested the male locus accession
    as an EMBL cross-reference and selected MID names within the Volvox carteri taxon.
    This search supplies no current UniProtKB example for MID.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1371/journal.pbio.1001904
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4086717.1/PMC4086717.1.pdf
    — Pages 4–5, Figure 2
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: supports
  summary: Female Eve, male AichiM and a pseudomale are shown separately. Panels F
    and G compare sperm packets at a different scale from H and I, which show individual
    sperm. Panel E depicts a zygote from a cross. Functional sperm occurred alongside
    defective morphology in the pseudomale. The progeny comparison concerns a single
    cross.
  snapshot_sha256: a157ad18e34ff6c32da0bc9f7ac1dc87152ed8fb935239babb09d2e6fb933b30
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1371/journal.pbio.1001904
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4086717.1/PMC4086717.1.xml
    — Results on spermatogenesis and Figure 2
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: supports
  summary: Expression of male MID in the female background redirected presumptive
    egg cells to make sperm packets. The paper reports the same phenotype for untagged
    and tagged lines. The original number of presumptive gametes and early patterning
    can persist despite changed fate.
  snapshot_sha256: 5e2080770655f469145b658e72ab8c8f32f298993806ad8bb86f41e30f8635ee
- evidence_id: source-8
  kind: database
  reference: source:uniprot:ADI46915-uniparc-json
  locator: https://rest.uniprot.org/uniparc/search — Unique result UPI0001DAEEF6
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: All 163 residues match ADI46915.1 in the Adam male locus. The search associates
    this sequence with taxon 3068 and accession D9CJ55.1. The search lists two cross-references
    but does not report their active status.
  snapshot_sha256: 4b31c58c0f90454b01f71ec1130ba21308d1010da73034a1eab42e691dc3a880
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:PMC4086717-table-S2-docx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4086717.1/pbio.1001904.s012.docx
    — Table S2, AichiM, Eve and Eve::VcMID-BH
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: supports
  summary: The authors scored sperm packets in 216 of 216 AichiM spheroids, zero of
    283 Eve spheroids and 205 of 205 spheroids expressing tagged VcMID in a female
    background. Egg scores were complementary in those rows.
  snapshot_sha256: 0b352654b118f39446797c3e7d10977a425c91452b2c827bfaab2e65a7f6a0d1
- evidence_id: source-10
  kind: database
  reference: source:uniprot:D9CJ55-json
  locator: https://rest.uniprot.org/uniprotkb/D9CJ55.json — Inactive entry D9CJ55
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: UniProt marks the entry deleted because it was outside a reference proteome.
    Its UniParc pointer leads to UPI0001DAEEF6, the exact match to ADI46915.1. The
    archived sequence cannot serve as an active UniProtKB example.
  snapshot_sha256: dcde4eba0b2baa8b02b0150b75157da183ae585ef68ef2b1df9cf3394c0ca6c8
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:PMC4086717-table-S3-docx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4086717.1/pbio.1001904.s013.docx
    — Table S3, parental and derived strains
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: Eve (UTEX 1885) is female and AichiM (NIES 398) male. E15 derives from
    Eve and A18 from AichiM. The two VcMID-expressing pseudomale lines in the female
    background derive from E15. The male tagged line derives from A18.
  snapshot_sha256: c527cb136cf44a040b9f45db2ca1bba41594e1849fd562df206bb3bed13eb63e
- evidence_id: source-12
  kind: database
  reference: source:uniprot:UPI0001DAEEF6-uniparc-json
  locator: https://rest.uniprot.org/uniparc/UPI0001DAEEF6.json — UniParc cross-references
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: The record lists two references to the same 163-residue MID1m sequence
    in taxon 3068. EMBL ADI46915 version 1 is active. UniProtKB D9CJ55 version 1 is
    inactive. The inactive pointer agrees with the direct UniProtKB entry.
  snapshot_sha256: c07da51c25beaed242466192ec76299daa310935a67702d94adb7cdfd8626d88
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:PMC4086717-table-S1-docx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4086717.1/pbio.1001904.s011.docx
    — Table S1, combined rows
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: supports
  summary: Across three trials per cross, the study scored 695 zygotes for Eve × AichiM
    and 550 for the cross of the hp1 pseudofemale with AichiM. Germination was 73%
    and 44%, respectively. Survival among germlings was 97% and 50%.
  snapshot_sha256: 71013ff3e0fcef0dcab68694f3cd20780947161ba4fe166bab1bc63b961fb2f2
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1186/s40529-018-0227-9
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5882469.1/PMC5882469.1.xml
    — Background and Figure 2
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: supports
  summary: The authors explicitly describe the species as oogamous. They distinguish
    sperm packets, eggs and mature zygotes in two named Taiwanese strains. Female
    spheroids contained 22–28 eggs. The Results describe possible fertilization. These
    observations cannot resolve each fusion event or establish a gamete-size ratio
    from whole packets.
  snapshot_sha256: 0c6cc9d3e11074fa70833d11fe3cd0477736b173ceab5f74b13b88d957b8891f
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:PMC5882469-figure2-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5882469.1/40529_2018_227_Fig2_HTML.jpg
    — Figure 2a–e
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: supports
  summary: Panel a shows developing male spheroids. The sperm packets labeled S vary
    in relative abundance across panels b–d. Panel e shows multiple large cells labeled
    E in a female spheroid. The scale bars and the objects being counted differ across
    panels. The packets contain multiple gametes.
  snapshot_sha256: 9e169f7ff19e61b1912d27752160a97f266818f45f8463fd476376da1af7901f
- evidence_id: source-16
  kind: database
  reference: source:uniprot:UP000001058-json
  locator: https://rest.uniprot.org/proteomes/UP000001058.json — Registry and components
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: Taxon 3068 and strain Eve link to GCA_000143455.1. The 14,335 proteins
    in this capture belong to the unassembled whole-genome shotgun component. The
    gene count is 14,333. The plastid component lists zero proteins.
  snapshot_sha256: c23aaa54d9c36dcb16bda0cd44d1b91c19156bf6a1a4223908fee12e03cea35f
- evidence_id: source-17
  kind: database
  reference: source:uniprot:taxonomy-3068-json
  locator: https://rest.uniprot.org/taxonomy/3068.json — Taxon 3068
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: Volvox carteri f. nagariensis is a form within Volvox carteri, taxon 3067.
    At retrieval the entry recorded a single reference proteome and no reviewed protein
    entries.
  snapshot_sha256: c41d343cc4ab3505a87a5f573f630ad91e5d5f270f60d00509f4774299d3ed8d
- evidence_id: source-18
  kind: primary_source
  reference: doi:10.5194/essd-15-2711-2023
  locator: https://biblio.ugent.be/publication/01HMZXXXMAHBXSPQ9KMVGSJ2AB/file/01HMZZ2PM0SGTY86XPHB4YK4JF.pdf
    — Figure 2 and caption, page 2715
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: The life cycle diagrams are schematic. The caption describes the larger
    female gamete as nonmotile and specifies a red-algal exception to motility of
    the smaller male gamete. A packet of gametes is not the unit of the comparison.
  snapshot_sha256: eb08d568219f33146a9f3fc0e1b4096ccc40334be6daaebdc2c37bcbdad06092
- evidence_id: source-19
  kind: primary_source
  reference: doi:10.1073/pnas.2305099120
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10629530.1/PMC10629530.1.pdf
    — Page 5, Figure 3B–I
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: supports
  summary: The early male mutant and wild type both have many presumptive reproductive
    cells. At the late stage the mutant shows vegetative juveniles, whereas sperm
    packets appear in the wild type and rescued male. The blot concerns the tagged
    rescue. Representative images do not quantify penetrance or establish equivalence
    of rescue to wild type.
  snapshot_sha256: 9d4597be6a24851beb7710c12ac3a199bac12997c5eb88729abacd1452ad3438
- evidence_id: source-20
  kind: primary_source
  reference: source:pmc:PMC10629530-dataset-s1-txt
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10629530.1/pnas.2305099120.sd01.txt
    — Dataset S1, VcRWP2
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: The published alignment has 2,832 columns. The ungapped VcRWP2 sequence
    has 1,884 residues. None of the eleven UniProt candidates is an exact match.
  snapshot_sha256: ca202355b63cade646ce31a8eac384c59f227001c8c0c8ea43246238fc741a15
- evidence_id: source-21
  kind: primary_source
  reference: source:pmc:PMC10629530-appendix-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10629530.1/pnas.2305099120.sapp.pdf
    — Table S4, page 7
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: supports
  summary: One Eve cross with a rescued male yielded eight genotype groups totaling
    70 progeny. The combined gametogenesis and fertility score was negative in unrescued
    mutants of both sexes (12 female and 11 male), positive in rescued mutants (7
    female and 8 male), and positive in all 32 progeny bearing wild-type VSR1. These
    totals are reconstructed from the table. They count progeny of a cross and provide
    no direct measurement of gamete size, fusion probability or sex ratio in nature.
  snapshot_sha256: 98f2d499c2a2b1b06d61a3f6cbaceb187df9e9ca77cb7eb3eea8e49f11b2ba15
- evidence_id: source-22
  kind: primary_source
  reference: doi:10.1073/pnas.2305099120
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10629530.1/PMC10629530.1.xml
    — Volvox Results and Figure 3B–I
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: supports
  summary: The paper identifies VSR1 as RWP2, Vocar.0014s0106. Several male mutants
    retained initial sexual patterning but the presumptive sperm precursors produced
    vegetative progeny. Tagged VSR1 restored sperm packet production in a representative
    mutant background.
  snapshot_sha256: 803a4e5467e19aa5394103dfff8cd33c7a2e7c8a6b68ee6ded8e285e71ab1192
- evidence_id: source-23
  kind: database
  reference: source:ncbi:gene-9625037-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Gene and related
    sequences
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: The Eve record for taxon 3068 links VOLCADRAFT_118787 to XM_002954541.1,
    XP_002954587.1, GL378365.1, EFJ44228.1 and UniProtKB D8U7F8. RefSeq labels the
    entry provisional.
  snapshot_sha256: 3b3a55761cf24faf16321b610582bec59f8ff537c00a32e4fc6f148253324fdf
- evidence_id: source-24
  kind: database
  reference: source:uniprot:Volvox-VSR1-RWP2-MID-json
  locator: https://rest.uniprot.org/uniprotkb/search — UniProtKB results and features
  accessed_at: '2026-12-16T14:50:57.615093Z'
  support: context_only
  summary: All 11 entries belong to UP000001058 and carry IPR003035. Two exceed 1,700
    residues. D8U7F8 has an RWP-RK domain near the C terminus at positions 1691–1775.
    The domain in D8U5A9 occurs near the opposite end at positions 6–88. A domain
    identifier common to these proteins cannot identify VSR1.
  snapshot_sha256: 18450458afaea4e597bae4cc7cf706fe20693d76ca0f0775f7635cdcf15900e9
assessments:
- assessment_id: definition
  area: identity
  topic: Egg motility and size
  outcome: supported
  summary: The source definitions and comparative evidence support an immotile egg
    and a smaller male gamete. The graph follows one volvocine route through development
    of the male partner. The natural images are independent observations of stages.
  target_ids:
  - traitmech:000621
  evidence_ids:
  - source-18
  - source-3
  - source-14
  - source-15
- assessment_id: vsr1
  area: graph
  topic: Differentiation after early patterning
  outcome: supported
  summary: The developmental comparisons separate early patterning of male reproductive
    precursors from packet formation. Loss and restoration support a contribution
    from VSR1. Protein association and expression measurements leave the direct targets
    open. The plot labels clarify the gene order in Figure 4.
  target_ids:
  - traitmech:000621
  evidence_ids:
  - source-22
  - source-19
  - source-21
- assessment_id: mid
  area: graph
  topic: Genetic evidence for sperm formation
  outcome: supported
  summary: A female background expressing tagged MID produced sperm packets. The other
    tested variants help separate detectable expression from functional activity.
    Control and experimental counts concern spheroids, so they are not frequencies
    of fertilization.
  target_ids:
  - traitmech:000621
  evidence_ids:
  - source-7
  - source-6
  - source-9
  - source-11
  - source-2
- assessment_id: fertility
  area: evidence
  topic: Independent evidence for completion
  outcome: supported
  summary: The crosses support fertilization and viable offspring in the experimental
    lines. Viability combines germination and subsequent survival. Segregation among
    survivors does not establish the initial genotype distribution. The natural isolates
    have a separate provenance.
  target_ids:
  - traitmech:000621
  evidence_ids:
  - source-13
  - source-6
  - source-14
  - source-15
- assessment_id: reference
  area: grounding
  topic: One current protein reference
  outcome: supported
  summary: The alignment links the published VSR1 sequence to D8U7F8 through three
    exact blocks while leaving major differences between models. The retired MID identifier
    and UniParc history cannot supply a current exact protein reference.
  target_ids:
  - traitmech:000621
  evidence_ids:
  - source-1
  - source-20
  - source-24
  - source-23
  - source-16
  - source-17
  - source-4
  - source-5
  - source-8
  - source-10
  - source-12
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 12 excerpts matched native sources. The manifest covers 24 files, with
    17 awaiting receipt verification, 7 locally imported with publication pending.
    Each record has its own event history and a linked source revision. The check
    compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000621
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
- research/oogamy-causal-sources-2026-12-16.json
- research/oogamy-causal-research-2026-12-16.md
- history/records/oogamy/2026-12-16T145435Z-codex-11c2b5.yaml
limitations:
- The evidence addresses male differentiation, fertilization and egg phenotype. How
  immotility and final gamete size arise remains open.
- The tagged protein association and gene expression comparisons leave direct targets
  unresolved. The GSM1 and GSP1 panel order in the Figure 4 caption differs from the
  plotted labels.
- The natural Taiwan images show separate stages. They cannot establish a size ratio,
  motility or a time course for an individual pair.
- The retired MID accession and archival sequence did not supply a current exact UniProt
  example. The MID node retains its published functional evidence.
- The author sequence and UniProt D8U7F8 share three ordered exact regions totaling
  1,695 residues. Different gene models preclude a claim of complete sequence identity.
tags:
- microbiology
- algal-reproduction
- oogamy
- primary-evidence
```
