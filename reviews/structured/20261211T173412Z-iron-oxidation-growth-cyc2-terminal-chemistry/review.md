# Iron oxidation: native growth and bounded Cyc2-associated chemistry

- Review: 20261211T173412Z-iron-oxidation-growth-cyc2-terminal-chemistry
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T16:20:31Z
- Finished UTC: 2026-12-11T17:34:12Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Native PV1 iron-dependent growth and separately assayed Cyc2 entry/acidophile oxygen consumption support a representative graph. Original-reference checks replace the unsupported ATCC23270 Cyc2 assignment with a bounded Cyc1 component example. Operational iron pools,engineered constructs,stock/taxonomy differences and incomplete native transfer/energetic coupling remain explicit.

## Scope And Provenance

One graph with eleven nodes,sixteen edges and one reviewed Cyc1 component example; a refreshed native-growth canonical example,three primary evidence entries,an OPEN gap,history and affected generated products.

Selection: One existing microbiology iron-oxidation record selected after the metal and organohalide respiration work. Three primary experimental studies,three bounded comparative sources,native original/current protein and nucleotide responses,ontology checks and main figures were assessed. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ba791a925564056f61d0fdeb4246ec02c4fba4cb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000107 | data/traits/metabolism/iron_oxidation.yaml | maintained | iron oxidation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000107 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000107 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000107 | Every declared public input matches its committed blob. |
| derived-products | passed | True | traitmech:000107 | Rendered scientific fields and the search entry equal the curated record; other changed pages are timestamp-only. |
| source-identity-canary | passed | True | traitmech:000107 | The private canary has no new graph,predicate,snippet or grounding findings. Twenty excerpt occurrences,complete original Cyc2/Cyc1 CDS translations and native metadata were checked. Historical Cyc2/reference taxonomy and rusticyanin sequence differences remain explicit. Two unchanged inherited definition-context references retain missing-snippet warnings. |
| quote-refresh-audit-snippets | passed | True | traitmech:000107 | Affected output or validation refreshed after exact quote-capitalization correction. |
| quote-refresh-gen-pages | passed | True | traitmech:000107 | Affected output or validation refreshed after exact quote-capitalization correction. |
| quote-refresh-gen-priority-dashboard | passed | True | traitmech:000107 | Affected output or validation refreshed after exact quote-capitalization correction. |
| quote-refresh-gen-discussions-data | passed | True | traitmech:000107 | Affected output or validation refreshed after exact quote-capitalization correction. |
| quote-refresh-validate-history | passed | True | traitmech:000107 | Affected output or validation refreshed after exact quote-capitalization correction. |
| quote-refresh-validate-products | passed | True | traitmech:000107 | Affected output or validation refreshed after exact quote-capitalization correction. |
| case-sensitive-excerpts | passed | True | traitmech:000107 | All twenty final excerpt occurrences match native text case-sensitively after Unicode/whitespace normalization. One capitalization difference was corrected through the guarded writer and a second append-only history record. |

## Scientific And Domain Assessments

### Edges0–5: native donor,acceptor,growth and stalk product

graph: supported. Targets: traitmech:000107.

PV1 cell counts increase in iron-gradient treatments relative to agarose/no-FeS control. Marine salts,CO2/bicarbonate and low oxygen define the culture context. Different FeS/Fe0 sources do not establish direct metallic-iron oxidation by Cyc2. Figure2 and reported EDX/oxalate observations support iron-rich poorly crystalline oxyhydroxide stalks,not a single phase or free-ion mass balance. The duplicate-sample error statistic is not named.

### Edges6–7: recombinant PV1 Cyc2 electron acceptance

graph: supported. Targets: traitmech:000107.

Keffer uses enriched engineered Cyc2 in E.coli with an OmpA leader,tags and modified heme maturation. Host membrane fractionation,porin controls,MS and reduced-heme spectra support the entry reaction. Fe(II)-citrate assay,pH6.3,is distinct from pH8 redox titration. Predicted pore geometry and downstream pathways are not direct measurements. Neither native necessity nor growth/ATP/Fe(III) yield is established.

### Edges8–11: overall acidophile Fe(II)-dependent oxygen consumption

graph: supported. Targets: traitmech:000107.

The preparation consumes oxygen with FeSO4 after nonenzymatic correction. Table3 includes no-Fe(II),KCN and isolated-oxidase controls; residual activity with KCN is retained. Fe(III) EPR above control is reported data-not-shown. Overall chemistry contributes to iron oxidation without proving a complete native growth chain,universal stoichiometry or ATP/proton yield.

### Edges12–13 and Cyc1 example: original component references

grounding: supported. Targets: traitmech:000107.

Tables and purification support component association. Historical Cyc2 GI3282057 maps to488aa CAA07031.1/O33823,not485aa ATCC23270 B7JAQ7. Complete Cyc1 CAA07032.1/GI3282058 and AJ006456 translation match reviewed PE1 P74917,currently A.ferridurans/taxon1232575. The current reference is not an authenticated assay stock. The distinct Table2 Cyc1 GI remains unresolved; rusticyanin PDB1RCY differs at three mature-chain positions from P0C918/AJ006456.

### Edges14–15: acidophile Cyc2 heme reduction

graph: supported. Targets: traitmech:000107.

Figure6 shows disappearance of the oxidized low-spin Cyc2 signal after FeSO4 addition. Reported N-terminal/MS identification and partial reference coverage support assignment,not full original-stock sequencing. The potential is data-not-shown with a methods/results pH discrepancy. This entry reaction is separate from overall O2 consumption and cannot establish a complete uphill route.

### Cyc2/Cyc1/preparation labels and chemical pools

grounding: supported. Targets: traitmech:000107.

Exact O2 identity is checked. Operational iron pools and stalk material are not equated to free ions or one mineral. GO ferroxidase activity includes a complete oxygen-dependent reaction and is not assigned to isolated Cyc2 heme reduction. The bounded exact-name GO query does not prove ontology-wide absence. IPR028871 is a blue-copper binding site,not a whole rusticyanin family. Unreviewed PE4 Cyc2 entries without verified proteome/experimental-structure routes are retained as provenance,not misdeclared examples.

### Removed generic oxidase-niche,multiheme and nitrite/NO assertions

graph: supported. Targets: traitmech:000107.

Li,Hoover and Tothero combine comparative genomics,prediction,field expression and prior literature. Proposed carrier routes and terminal-oxidase niches are not all directly tested. Transcript percentiles are not flux; manually added iron reactions and ATP gapfilling are not independent energetic proof. Removing overclaimed edges preserves these hypotheses as an OPEN follow-up,without asserting the biology is false or merging distinct taxa into one chain.

### Twenty-three verified sources,guarded history and derived products

provenance: supported. Targets: traitmech:000107.

Twenty-one selected objects plus two verified reused sources retain immutable object/record hashes and truthful pending library receipts. Ten unchanged native main images are a task-created package,not a publisher supplement; all were viewed,along with the selected Keffer PDF pages. The wrong preprint,CAPTCHA and unavailable source bodies are excluded. Guarded curation/history,maintained regeneration,exact product comparisons and QC passed at the declared revision. No Drive publication or independent approval is inferred.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1074/jbc.m802496200; https://pmc.ncbi.nlm.nih.gov/articles/PMC3258861/ | supports | Native main Methods, Results, Discussion, Tables1–3 and Figures1–8 assessed. Fe(II)-dependent O2 consumption and Cyc2 EPR reduction support terminal chemistry. Component association/Far-Western binding is not complete directional kinetics or stoichiometry; uphill activity was not measured. Cyc2 identification references GI3282057 with partial peptide coverage; the reference is ATCC33020/current A.ferridurans, not the inherited ATCC23270 accession. Experimental-stock identity remains unresolved. Native figures are separately retained. |
| source-2 | doi:10.1128/mbio.01074-21; https://udspace.udel.edu/server/api/core/bitstreams/efa5069a-debf-43a7-a5b7-968a961d912b/content | supports | Verified15-page journal version of record from the observed University of Delaware mirror; distinct from the excluded47-page bioRxiv download and PMC CAPTCHA. Main pages1–12 and all nine main figures on rendered pages3–9 assessed. Enriched recombinant PV1 Cyc2 accepts Fe(II) electrons; host fractionation and heme spectra support identity/localization. Engineered leader/tags, incomplete purity, reference rather than stock identity, and predicted structure/downstream pathways remain explicit. Published supplements, raw MS and full construct sequence unassessed. |
| source-3 | doi:10.1128/msystems.00720-23; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10654088/fullTextXML | context_only | Native article XML identity verified. Abstract, Results overall-model/rus-pet/Zetaproteobacteria and Methods/Conclusions assessed for inherited graph boundaries. Sequence networks, genome context and structure/electron-tunneling predictions are not new direct catalytic or organismal-growth tests. Other pathway sections, figure pixels, supplements and raw analyses unassessed. |
| source-4 | doi:10.1128/msystems.00038-23; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10734462/fullTextXML | context_only | Native article JATS identity verified. Abstract and Results primary-metabolism/c-type-cytochrome/electron-transport/denitrification sections assessed. Gene/motif distributions and modeled PCC3/Uet routes indicate potential; the study does not directly test every proposed transfer, niche-growth or nitrite/NO inhibition claim. Remaining sections, figure pixels, supplements and raw sequences unassessed. |
| source-5 | doi:10.1128/aem.00599-24; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11412304/fullTextXML | context_only | Native article JATS identity verified. Abstract, iron oxidation, energy metabolisms, metatranscriptome results/Table5 and assembly/transcriptomic/model methods assessed. Nine MAGs and three field transcriptomes indicate potential/expression; modeled iron reactions were manually added with minimum flux and do not independently demonstrate growth energetics. Terminal-oxidase niche claims cite prior work. Remaining sections, figure pixels, supplements and raw data unassessed; a correction acknowledgment was discovered but its native download was inaccessible. |
| source-6 | source:uniprot:B7JAQ7-json; https://rest.uniprot.org/uniprotkb/B7JAQ7.json | context_only | Native ATCC23270 Cyc2 reference;485aa and not identical to the488aa historical GI3282057 reference. Proteome membership does not establish the Castelle experimental stock. |
| source-7 | source:uniprot:UP000001362-proteome-json; https://rest.uniprot.org/proteomes/UP000001362.json | context_only | Native reference proteome identifies ATCC23270/taxon243159 and CP001219. It cannot authenticate the original assay stock or the historical Cyc2 reference. |
| source-8 | source:ncbi:3282057-protein-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&amp;id=3282057&amp;rettype=gp&amp;retmode=text | context_only | Original Castelle Tables1–2 Cyc2 database reference resolves to CAA07031.1,488aa,AJ006456.2,ATCC33020/current NCBI A.ferridurans. Partial published MS coverage is not complete stock identity. |
| source-9 | source:uniprot:O33823-json; https://rest.uniprot.org/uniprotkb/O33823.json | context_only | Current488aa Cyc2 reference exactly matches historical CAA07031.1 and complete AJ006456 CDS. UniProt species920 conflicts with current NCBI taxon1232575; unreviewed PE4 and no proteome/experimental PDB route. Not a compliant native ProteinExample. |
| source-10 | source:ncbi:AJ006456-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AJ006456&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native8008bp ATCC33020 rus-operon deposit. Complete Cyc2 translation checked; component CDSs provide reference links, not authenticated assay-stock genotype. Current NCBI organism is A.ferridurans. |
| source-11 | source:ncbi:AKN78226-protein-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&amp;id=AKN78226&amp;rettype=gp&amp;retmode=text | context_only | Original439aa PV1 Cyc2 sequence specified in Keffer Methods. Exactly matches KR106297 complete CDS and the returned UniProt reference, without certifying the engineered leader/tags/construct. |
| source-12 | source:ncbi:KR106297-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=KR106297&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native PV1 deposit includes complete cyc2 CDS601..1920. Translation matches AKN78226.1 and A0A0H3ZGZ2; the expression construct replaces the native leader and adds tags. |
| source-13 | source:uniprot:AKN78226-search-json; https://rest.uniprot.org/uniprotkb/search?query=AKN78226&amp;format=json&amp;size=500 | context_only | Native exact accession search returns one439aa PV1 Cyc2 reference A0A0H3ZGZ2,unreviewed PE4,without native proteome/PDB route. AlphaFold is not experimental structure evidence. Search scope is not a database-wide absence claim. |
| source-14 | source:ols:GO0004322-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004322 | context_only | Native active ferroxidase-activity term has a complete O2-dependent Fe2+-to-Fe3+ reaction. Individual Cyc2 heme reduction does not establish that whole catalytic identity; operational assay activities remain separately scoped. |
| source-15 | source:ols:iron-oxidation-Cyc2-go-search-json; https://www.ebi.ac.uk/ols4/api/search?q=Cyc2&amp;ontology=go&amp;exact=true&amp;rows=20 | context_only | Native exact Cyc2 GO query returns zero hits. This is a bounded query, not evidence that all potentially suitable ontology terms are absent. |
| source-16 | source:ncbi:2194027-protein-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&amp;id=2194027&amp;rettype=gp&amp;retmode=text | context_only | Castelle Table1 rusticyanin reference resolves to experimental PDB1RCY mature151aa chain,not a genome precursor. Native header names ATCC23270; it does not establish the experimental stock. Sequence comparison is retained separately. |
| source-17 | source:uniprot:P0C918-json; https://rest.uniprot.org/uniprotkb/P0C918.json | context_only | Native reviewed rusticyanin identity assessed against original sequence and PDB references; sequence differences and strain/taxonomy boundaries are retained in the component verification. |
| source-18 | source:uniprot:P74917-json; https://rest.uniprot.org/uniprotkb/P74917.json | context_only | Native cytochrome c552/Cyc1 identity assessed against original reference and complete AJ006456 CDS; reference identity does not certify original stock or every Table2 assignment. |
| source-19 | source:ncbi:3282058-protein-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&amp;id=3282058&amp;rettype=gp&amp;retmode=text | context_only | Castelle Table1 Cyc1 database reference resolved and compared with current sequence and complete original CDS; Table2 uses a different GI and is not silently equated. |
| source-20 | source:interpro:IPR028871-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR028871/ | context_only | Native InterPro entry type and label checked before any family grounding; a domain or structural superfamily would not establish exact whole-protein identity. |
| source-21 | source:pmc:iron-oxidation-2007-2008-native-main-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC3258861/ | supports | Task-created ZIP of ten unchanged native PMC main figures: Castelle2008 Figures1–8 and Emerson2007 Figures1–2,all visually assessed. Captions/links/hashes retained. Not a publisher supplement or raw-data archive. |
| source-22 | doi:10.1371/journal.pone.0000667; https://pmc.ncbi.nlm.nih.gov/articles/PMC1930151/ | supports | Native PV-1/JV-1 physiology; scientific claim assessment is recorded separately. Existing journal XML reused after the catalog hit and a failed remote get. |
| source-23 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Active dioxygen identity O2; organismal growth and terminal respiratory assays are assessed separately. |

## Limits And Additional Notes

- Representative native PV1 physiology,engineered PV1 Cyc2 chemistry and an acidophile protein preparation are distinct evidence contexts,not one complete cross-taxon respiratory chain.
- Iron-gradient,sulfate and citrate preparations differ in speciation. No direct metallic-iron enzyme activity,unique stalk mineral phase,complete Fe(III) mass balance or invariant chemical stoichiometry is inferred.
- Neither protein assay establishes native genetic necessity or organismal growth yield. Enrichment purity,engineered leader/tags and the modified heme-maturation plasmid remain explicit.
- The acidophile study gives heterogeneous complexes,partial MS identifications and condition-dependent component detection. Far-Western binding is not directional kinetics; uphill activity could not be measured. Exact proton/ATP stoichiometry is unresolved.
- Original acidophile stock identity is not explicit in the assessed main source. Current taxonomic names are retained alongside historical names. The inaccessible Malarte2005 full text,unresolved Table2 Cyc1 GI2851568 and three rusticyanin PDB/reference substitutions remain explicit.
- All Castelle main text/tables/figures,selected Emerson growth/morphology/methods/Figures1–2,and Keffer main pages1–12/Figures1–9 were assessed. Raw spectra/MS,full engineered construct and published supplements were not assessed.
- Li2023,Hoover2023 and Tothero2024 were assessed only in specified comparative/metabolism/model sections. Genome predictions,field expression and manually imposed model reactions are not independent catalytic or growth proof. Their remaining text,pixels,supplements and raw data are outside scope.
- A returned Keffer bioRxiv preprint is distinct from the selected journal version. CAPTCHA/HTTP503 bodies and the inaccessible native correction are excluded from selected publication evidence.
- All selected library objects are locally durable with truthful receipts; Drive publication remains pending. Unknown rights are not promoted to an inferred license.
- Definition,hierarchy,REVIEWED status,the legacy Leptospirillum example and two inherited definition-context references were preserved without a new full review. This is a bounded author self-assessment,not independent or human scientific approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T173412Z-iron-oxidation-growth-cyc2-terminal-chemistry
kind: record
repository: culturebotai/TraitMech
title: 'Iron oxidation: native growth and bounded Cyc2-associated chemistry'
started_at: '2026-12-11T16:20:31Z'
finished_at: '2026-12-11T17:34:12Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review without independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Native PV1 iron-dependent growth and separately assayed Cyc2 entry/acidophile
  oxygen consumption support a representative graph. Original-reference checks replace
  the unsupported ATCC23270 Cyc2 assignment with a bounded Cyc1 component example.
  Operational iron pools,engineered constructs,stock/taxonomy differences and incomplete
  native transfer/energetic coupling remain explicit.
source:
  git_revision: ba791a925564056f61d0fdeb4246ec02c4fba4cb
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: deaa2a6d5f452b90dbe8b15dbf3df49a52789d0982e52819cf56537fcd9f22e1
    role: context
  - path: app/dashboard/priority.json
    sha256: 447087784157da36854c005db5282bb866e6c1a2fcdab4c6e698c7d53f2bdfb7
    role: context
  - path: app/discussions/data.js
    sha256: 4b0d61be5072c763cbe37ebe5d18dd6a021f997ee2bf39716221d3c2d8371b2f
    role: context
  - path: data/traits/metabolism/iron_oxidation.yaml
    sha256: 60b58e107da4ac0900a190d98b3a1c765cbc4d7f7129d17e3828281e09bdb1e2
    role: target
  - path: data/traits/metabolism/metabolism.yaml
    sha256: 3075426b0b6ce34b064ea16b6aaf0dee6ef701d076b1b6afdbc007c52cc05783
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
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
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: history/records/iron_oxidation/2026-12-11T170758Z-codex-15cf0f.yaml
    sha256: e2864a1d6c138e558584c53483096ce48a19d7a1d07aeaae3de83a420c5e5f9f
    role: context
  - path: history/records/iron_oxidation/2026-12-11T171519Z-codex-f2a395.yaml
    sha256: 738b84d218ce8ba769e70b183fbb3388f7665c405a84d071dd19d8e106ae39dc
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 6710db4340b3bf74577433ce0d7517dc5570c3ff90f9d8c9adcb2fb63f4b3eb4
    role: context
  - path: pages/traits/metabolism/iron_oxidation.html
    sha256: e0432391ad327f80161a97a2de65b71bec26d3da0cc37fc1dfda05a52e95e37e
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 969f8af5b0cc2751159458cceada1aa439c928a25d4082f693d89a932f86a8c8
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 37d8bab43c2ac75b503b0da2d734877a5b0a9818053d43a28c33a9a36a56157f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e4912146e045e41da349182eda6879fa77a7723a1b58081734ab1fe45a3f38c5
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a836d06c03cec8a441f640694287808e9848eed4ae26df6aa39aa3a115ad3e60
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 9fe23ab1b17e7e777b3a43fe7d7e7ddc0a0b01cfc6ec12221a535148bc2ed1b3
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b610ace03459e71fb2fa299240d0f0f389739ceab37889ae2e766761d7c48251
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c77195ce8e796667605b6340a6be1f16813dd18a7095d663c2e334600dcfcb8f
    role: context
  - path: research/iron-oxidation-causal-research-2026-12-11.md
    sha256: 82072ca346832cb70757b3f9eff927a6cec634d61dcbb6f9d055527cd5515c2d
    role: context
  - path: research/iron-oxidation-causal-sources-2026-12-11.json
    sha256: 8f27f9270f12fe548c65529b673194fd001357ec60c614a597bf071259fa45d1
    role: context
  - path: research/traits/metabolism/iron_oxidation-deep-research-falcon.md
    sha256: 514e4fa73fbb8166d8c1134c83fafc2ded39590c187f9a6b90196184a50b168a
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_iodate_respiration_trait.py
    sha256: 88a5a174543f73b87d358b5e7201d644dc4fb948428057dddca17e2200434314
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000107
  path: data/traits/metabolism/iron_oxidation.yaml
  label: iron oxidation
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: One graph with eleven nodes,sixteen edges and one reviewed Cyc1 component
    example; a refreshed native-growth canonical example,three primary evidence entries,an
    OPEN gap,history and affected generated products.
  selection: One existing microbiology iron-oxidation record selected after the metal
    and organohalide respiration work. Three primary experimental studies,three bounded
    comparative sources,native original/current protein and nucleotide responses,ontology
    checks and main figures were assessed. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000107
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition,hierarchy,REVIEWED status,legacy Leptospirillum example and
      two inherited definition-context references
    reason: Preserved without a new full evidence review; unchanged missing snippets
      remain explicitly inherited.
  - target: Native carrier route,complete stock/construct identity,uphill flux,ATP/proton
      stoichiometry and other iron-oxidation lineages
    reason: Not established by these representative assays; an OPEN discussion remains.
  - target: Published supplements,raw MS/spectra,complete engineered sequence and
      image-integrity analysis
    reason: Outside the assessed main-source scope.
  - target: Malarte2005 full text,native correction and Table2 Cyc1 GI2851568
    reason: Unavailable or not separately resolved; no equivalence or completed assessment
      is inferred.
  - target: Remaining comparative-study text,figure pixels,supplements and raw datasets/models
    reason: Only the source-specific sections declared in the manifest were assessed.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just audit-uniprot --merge-existing --accession P74917
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000107
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000107
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input matches its committed blob.
  target_ids:
  - traitmech:000107
  command: uv run --offline python .temp/causal-20261210/inspect_iron_oxidation_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and the search entry equal the curated record;
    other changed pages are timestamp-only.
  target_ids:
  - traitmech:000107
  command: uv run --offline python .temp/causal-20261210/verify_iron_oxidation_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-identity-canary
  name: source-identity-canary
  status: passed
  required: true
  summary: The private canary has no new graph,predicate,snippet or grounding findings.
    Twenty excerpt occurrences,complete original Cyc2/Cyc1 CDS translations and native
    metadata were checked. Historical Cyc2/reference taxonomy and rusticyanin sequence
    differences remain explicit. Two unchanged inherited definition-context references
    retain missing-snippet warnings.
  target_ids:
  - traitmech:000107
  command: uv run --offline --with beautifulsoup4==4.14.3 --with pymupdf==1.26.7 python
    .temp/causal-20261210/check_iron_oxidation_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: quote-refresh-audit-snippets
  name: quote-refresh-audit-snippets
  status: passed
  required: true
  summary: Affected output or validation refreshed after exact quote-capitalization
    correction.
  target_ids:
  - traitmech:000107
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: quote-refresh-gen-pages
  name: quote-refresh-gen-pages
  status: passed
  required: true
  summary: Affected output or validation refreshed after exact quote-capitalization
    correction.
  target_ids:
  - traitmech:000107
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: quote-refresh-gen-priority-dashboard
  name: quote-refresh-gen-priority-dashboard
  status: passed
  required: true
  summary: Affected output or validation refreshed after exact quote-capitalization
    correction.
  target_ids:
  - traitmech:000107
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: quote-refresh-gen-discussions-data
  name: quote-refresh-gen-discussions-data
  status: passed
  required: true
  summary: Affected output or validation refreshed after exact quote-capitalization
    correction.
  target_ids:
  - traitmech:000107
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: quote-refresh-validate-history
  name: quote-refresh-validate-history
  status: passed
  required: true
  summary: Affected output or validation refreshed after exact quote-capitalization
    correction.
  target_ids:
  - traitmech:000107
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: quote-refresh-validate-products
  name: quote-refresh-validate-products
  status: passed
  required: true
  summary: Affected output or validation refreshed after exact quote-capitalization
    correction.
  target_ids:
  - traitmech:000107
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: case-sensitive-excerpts
  name: case-sensitive-excerpts
  status: passed
  required: true
  summary: All twenty final excerpt occurrences match native text case-sensitively
    after Unicode/whitespace normalization. One capitalization difference was corrected
    through the guarded writer and a second append-only history record.
  target_ids:
  - traitmech:000107
  command: uv run --offline --with beautifulsoup4==4.14.3 --with pymupdf==1.26.7 python
    .temp/causal-20261210/correct_iron_oxidation_quote_case.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1074/jbc.m802496200
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3258861/
  accessed_at: '2026-12-11T16:23:56.033310Z'
  support: supports
  summary: Native main Methods, Results, Discussion, Tables1–3 and Figures1–8 assessed.
    Fe(II)-dependent O2 consumption and Cyc2 EPR reduction support terminal chemistry.
    Component association/Far-Western binding is not complete directional kinetics
    or stoichiometry; uphill activity was not measured. Cyc2 identification references
    GI3282057 with partial peptide coverage; the reference is ATCC33020/current A.ferridurans,
    not the inherited ATCC23270 accession. Experimental-stock identity remains unresolved.
    Native figures are separately retained.
  snapshot_sha256: ae25532e74c3dd6739a7ec4b85e1d5199a045f4305d9ff12b835e3cc108232d3
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/mbio.01074-21
  locator: https://udspace.udel.edu/server/api/core/bitstreams/efa5069a-debf-43a7-a5b7-968a961d912b/content
  accessed_at: '2026-12-11T16:26:54.908728Z'
  support: supports
  summary: Verified15-page journal version of record from the observed University
    of Delaware mirror; distinct from the excluded47-page bioRxiv download and PMC
    CAPTCHA. Main pages1–12 and all nine main figures on rendered pages3–9 assessed.
    Enriched recombinant PV1 Cyc2 accepts Fe(II) electrons; host fractionation and
    heme spectra support identity/localization. Engineered leader/tags, incomplete
    purity, reference rather than stock identity, and predicted structure/downstream
    pathways remain explicit. Published supplements, raw MS and full construct sequence
    unassessed.
  snapshot_sha256: 13d540f9ebc259be0ae107044d10bfa1b722c48dfbb16a279a1b28e37650beb0
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/msystems.00720-23
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10654088/fullTextXML
  accessed_at: '2026-12-11T16:26:19.288569Z'
  support: context_only
  summary: Native article XML identity verified. Abstract, Results overall-model/rus-pet/Zetaproteobacteria
    and Methods/Conclusions assessed for inherited graph boundaries. Sequence networks,
    genome context and structure/electron-tunneling predictions are not new direct
    catalytic or organismal-growth tests. Other pathway sections, figure pixels, supplements
    and raw analyses unassessed.
  snapshot_sha256: ff6f4a716fa1a2936ff5b5b03884faca481788111b9098347e11b0bd88029e16
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/msystems.00038-23
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10734462/fullTextXML
  accessed_at: '2026-12-11T16:26:10.733411Z'
  support: context_only
  summary: Native article JATS identity verified. Abstract and Results primary-metabolism/c-type-cytochrome/electron-transport/denitrification
    sections assessed. Gene/motif distributions and modeled PCC3/Uet routes indicate
    potential; the study does not directly test every proposed transfer, niche-growth
    or nitrite/NO inhibition claim. Remaining sections, figure pixels, supplements
    and raw sequences unassessed.
  snapshot_sha256: 61b411b5255099ff77d5c7682f60278feda6a646f4f4d6a975429a1385559e83
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/aem.00599-24
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11412304/fullTextXML
  accessed_at: '2026-12-11T16:27:59.346760Z'
  support: context_only
  summary: Native article JATS identity verified. Abstract, iron oxidation, energy
    metabolisms, metatranscriptome results/Table5 and assembly/transcriptomic/model
    methods assessed. Nine MAGs and three field transcriptomes indicate potential/expression;
    modeled iron reactions were manually added with minimum flux and do not independently
    demonstrate growth energetics. Terminal-oxidase niche claims cite prior work.
    Remaining sections, figure pixels, supplements and raw data unassessed; a correction
    acknowledgment was discovered but its native download was inaccessible.
  snapshot_sha256: a3bafd6701eb9a5b984551523a833a43184767cba6ddafb2351ab9573c8ef454
- evidence_id: source-6
  kind: database
  reference: source:uniprot:B7JAQ7-json
  locator: https://rest.uniprot.org/uniprotkb/B7JAQ7.json
  accessed_at: '2026-12-11T16:30:43.409842Z'
  support: context_only
  summary: Native ATCC23270 Cyc2 reference;485aa and not identical to the488aa historical
    GI3282057 reference. Proteome membership does not establish the Castelle experimental
    stock.
  snapshot_sha256: 9a9e04ab942926feb5bb68c37c5634f41d43d1c26e3091534d7fe6c83fee213e
- evidence_id: source-7
  kind: database
  reference: source:uniprot:UP000001362-proteome-json
  locator: https://rest.uniprot.org/proteomes/UP000001362.json
  accessed_at: '2026-12-11T16:38:40.724438Z'
  support: context_only
  summary: Native reference proteome identifies ATCC23270/taxon243159 and CP001219.
    It cannot authenticate the original assay stock or the historical Cyc2 reference.
  snapshot_sha256: e4e576b1c85ff71736c980825f941114927ee616df84c1125e2ffdb1ed82c4db
- evidence_id: source-8
  kind: database
  reference: source:ncbi:3282057-protein-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=3282057&rettype=gp&retmode=text
  accessed_at: '2026-12-11T16:38:59.686569Z'
  support: context_only
  summary: Original Castelle Tables1–2 Cyc2 database reference resolves to CAA07031.1,488aa,AJ006456.2,ATCC33020/current
    NCBI A.ferridurans. Partial published MS coverage is not complete stock identity.
  snapshot_sha256: ad785de58ae6b173c00d1e355d2094d2740298fe3963a3284b51e534a79caa4b
- evidence_id: source-9
  kind: database
  reference: source:uniprot:O33823-json
  locator: https://rest.uniprot.org/uniprotkb/O33823.json
  accessed_at: '2026-12-11T16:45:21.537687Z'
  support: context_only
  summary: Current488aa Cyc2 reference exactly matches historical CAA07031.1 and complete
    AJ006456 CDS. UniProt species920 conflicts with current NCBI taxon1232575; unreviewed
    PE4 and no proteome/experimental PDB route. Not a compliant native ProteinExample.
  snapshot_sha256: 3b288e8e524d21682e64a84494b8a3de0f4a047e0fcf54de6b616a9f3df68457
- evidence_id: source-10
  kind: database
  reference: source:ncbi:AJ006456-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AJ006456&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T16:46:24.737458Z'
  support: context_only
  summary: Native8008bp ATCC33020 rus-operon deposit. Complete Cyc2 translation checked;
    component CDSs provide reference links, not authenticated assay-stock genotype.
    Current NCBI organism is A.ferridurans.
  snapshot_sha256: 5a2d527fc3b0a5c59064639a359641b809393a349f99976a3f4409bb9c0b4498
- evidence_id: source-11
  kind: database
  reference: source:ncbi:AKN78226-protein-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=AKN78226&rettype=gp&retmode=text
  accessed_at: '2026-12-11T16:41:27.665206Z'
  support: context_only
  summary: Original439aa PV1 Cyc2 sequence specified in Keffer Methods. Exactly matches
    KR106297 complete CDS and the returned UniProt reference, without certifying the
    engineered leader/tags/construct.
  snapshot_sha256: 6708b679f31b961abfb10b56b245bc179b6809d1f4938f715aec57f6da94da91
- evidence_id: source-12
  kind: database
  reference: source:ncbi:KR106297-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=KR106297&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T16:47:07.915975Z'
  support: context_only
  summary: Native PV1 deposit includes complete cyc2 CDS601..1920. Translation matches
    AKN78226.1 and A0A0H3ZGZ2; the expression construct replaces the native leader
    and adds tags.
  snapshot_sha256: c9730a944c409c3c706191489dbca22625d806207cd0dbd7f40557ea37b4e767
- evidence_id: source-13
  kind: database
  reference: source:uniprot:AKN78226-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=AKN78226&format=json&size=500
  accessed_at: '2026-12-11T16:41:50.962423Z'
  support: context_only
  summary: Native exact accession search returns one439aa PV1 Cyc2 reference A0A0H3ZGZ2,unreviewed
    PE4,without native proteome/PDB route. AlphaFold is not experimental structure
    evidence. Search scope is not a database-wide absence claim.
  snapshot_sha256: 505a0b0e8671be04d0219b9e2d7234072dd4efacad24e8df40a1c9343dacab52
- evidence_id: source-14
  kind: database
  reference: source:ols:GO0004322-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004322
  accessed_at: '2026-12-11T16:43:15.773810Z'
  support: context_only
  summary: Native active ferroxidase-activity term has a complete O2-dependent Fe2+-to-Fe3+
    reaction. Individual Cyc2 heme reduction does not establish that whole catalytic
    identity; operational assay activities remain separately scoped.
  snapshot_sha256: 4e9c30140382084ede9dd999df55a98ca29c870fbbb76d28bda0963232f2d9a5
- evidence_id: source-15
  kind: database
  reference: source:ols:iron-oxidation-Cyc2-go-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=Cyc2&ontology=go&exact=true&rows=20
  accessed_at: '2026-12-11T16:44:08.745907Z'
  support: context_only
  summary: Native exact Cyc2 GO query returns zero hits. This is a bounded query,
    not evidence that all potentially suitable ontology terms are absent.
  snapshot_sha256: fa291d1eb2e01e60c40bcbf9ca34262210c19828085b0d15fc4ebe46bf41b889
- evidence_id: source-16
  kind: database
  reference: source:ncbi:2194027-protein-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=2194027&rettype=gp&retmode=text
  accessed_at: '2026-12-11T16:48:21.015069Z'
  support: context_only
  summary: Castelle Table1 rusticyanin reference resolves to experimental PDB1RCY
    mature151aa chain,not a genome precursor. Native header names ATCC23270; it does
    not establish the experimental stock. Sequence comparison is retained separately.
  snapshot_sha256: e74e27f772edcf685e3415d7c0e17a3964dea368c53e90e5484d991287f49163
- evidence_id: source-17
  kind: database
  reference: source:uniprot:P0C918-json
  locator: https://rest.uniprot.org/uniprotkb/P0C918.json
  accessed_at: '2026-12-11T16:57:20.993088Z'
  support: context_only
  summary: Native reviewed rusticyanin identity assessed against original sequence
    and PDB references; sequence differences and strain/taxonomy boundaries are retained
    in the component verification.
  snapshot_sha256: cf14597d19c0a8dda409e71bb2dde314cd9dba057f17ba02df8cad8e172925e7
- evidence_id: source-18
  kind: database
  reference: source:uniprot:P74917-json
  locator: https://rest.uniprot.org/uniprotkb/P74917.json
  accessed_at: '2026-12-11T16:58:38.263574Z'
  support: context_only
  summary: Native cytochrome c552/Cyc1 identity assessed against original reference
    and complete AJ006456 CDS; reference identity does not certify original stock
    or every Table2 assignment.
  snapshot_sha256: 64dd8632e03346fadca79a1f6be3461d95b9202a603c9e5379b9dee4f9934c6f
- evidence_id: source-19
  kind: database
  reference: source:ncbi:3282058-protein-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=3282058&rettype=gp&retmode=text
  accessed_at: '2026-12-11T17:00:17.113545Z'
  support: context_only
  summary: Castelle Table1 Cyc1 database reference resolved and compared with current
    sequence and complete original CDS; Table2 uses a different GI and is not silently
    equated.
  snapshot_sha256: 08e65edd0d84a4780e6c73270e5ecdc090475e625eb68d6e5dccc5db6e7b8244
- evidence_id: source-20
  kind: database
  reference: source:interpro:IPR028871-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR028871/
  accessed_at: '2026-12-11T17:00:17.891060Z'
  support: context_only
  summary: Native InterPro entry type and label checked before any family grounding;
    a domain or structural superfamily would not establish exact whole-protein identity.
  snapshot_sha256: 46dcc52fc025395aab06bd5b706b528e12e78f04d7b5e17b35d79c0e72f5e7f0
- evidence_id: source-21
  kind: primary_source
  reference: source:pmc:iron-oxidation-2007-2008-native-main-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3258861/
  accessed_at: '2026-12-11T16:42:25.621843Z'
  support: supports
  summary: 'Task-created ZIP of ten unchanged native PMC main figures: Castelle2008
    Figures1–8 and Emerson2007 Figures1–2,all visually assessed. Captions/links/hashes
    retained. Not a publisher supplement or raw-data archive.'
  snapshot_sha256: 4c431c482093c877fb35c7261bc7345d6df5dfef6d600ef67bf81381c93cab4f
- evidence_id: source-22
  kind: primary_source
  reference: doi:10.1371/journal.pone.0000667
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1930151/
  accessed_at: '2026-12-10T13:36:21.101631Z'
  support: supports
  summary: Native PV-1/JV-1 physiology; scientific claim assessment is recorded separately.
    Existing journal XML reused after the catalog hit and a failed remote get.
  snapshot_sha256: b5cada4851250ab425164d10dcc01d3d891a05e68d97d8c41522e76c3d6bbd61
- evidence_id: source-23
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379
  accessed_at: '2026-12-11T13:02:13.205165Z'
  support: context_only
  summary: Active dioxygen identity O2; organismal growth and terminal respiratory
    assays are assessed separately.
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
assessments:
- assessment_id: native-growth
  area: graph
  topic: 'Edges0–5: native donor,acceptor,growth and stalk product'
  outcome: supported
  summary: PV1 cell counts increase in iron-gradient treatments relative to agarose/no-FeS
    control. Marine salts,CO2/bicarbonate and low oxygen define the culture context.
    Different FeS/Fe0 sources do not establish direct metallic-iron oxidation by Cyc2.
    Figure2 and reported EDX/oxalate observations support iron-rich poorly crystalline
    oxyhydroxide stalks,not a single phase or free-ion mass balance. The duplicate-sample
    error statistic is not named.
  target_ids:
  - traitmech:000107
  evidence_ids:
  - source-22
  - source-21
  - source-23
- assessment_id: recombinant-entry
  area: graph
  topic: 'Edges6–7: recombinant PV1 Cyc2 electron acceptance'
  outcome: supported
  summary: Keffer uses enriched engineered Cyc2 in E.coli with an OmpA leader,tags
    and modified heme maturation. Host membrane fractionation,porin controls,MS and
    reduced-heme spectra support the entry reaction. Fe(II)-citrate assay,pH6.3,is
    distinct from pH8 redox titration. Predicted pore geometry and downstream pathways
    are not direct measurements. Neither native necessity nor growth/ATP/Fe(III) yield
    is established.
  target_ids:
  - traitmech:000107
  evidence_ids:
  - source-2
  - source-11
  - source-12
  - source-13
- assessment_id: coupled-preparation
  area: graph
  topic: 'Edges8–11: overall acidophile Fe(II)-dependent oxygen consumption'
  outcome: supported
  summary: The preparation consumes oxygen with FeSO4 after nonenzymatic correction.
    Table3 includes no-Fe(II),KCN and isolated-oxidase controls; residual activity
    with KCN is retained. Fe(III) EPR above control is reported data-not-shown. Overall
    chemistry contributes to iron oxidation without proving a complete native growth
    chain,universal stoichiometry or ATP/proton yield.
  target_ids:
  - traitmech:000107
  evidence_ids:
  - source-1
  - source-21
- assessment_id: component-identity
  area: grounding
  topic: 'Edges12–13 and Cyc1 example: original component references'
  outcome: supported
  summary: Tables and purification support component association. Historical Cyc2
    GI3282057 maps to488aa CAA07031.1/O33823,not485aa ATCC23270 B7JAQ7. Complete Cyc1
    CAA07032.1/GI3282058 and AJ006456 translation match reviewed PE1 P74917,currently
    A.ferridurans/taxon1232575. The current reference is not an authenticated assay
    stock. The distinct Table2 Cyc1 GI remains unresolved; rusticyanin PDB1RCY differs
    at three mature-chain positions from P0C918/AJ006456.
  target_ids:
  - traitmech:000107
  evidence_ids:
  - source-1
  - source-8
  - source-9
  - source-6
  - source-7
  - source-19
  - source-18
  - source-10
  - source-16
  - source-17
  - source-21
- assessment_id: acidophile-entry
  area: graph
  topic: 'Edges14–15: acidophile Cyc2 heme reduction'
  outcome: supported
  summary: Figure6 shows disappearance of the oxidized low-spin Cyc2 signal after
    FeSO4 addition. Reported N-terminal/MS identification and partial reference coverage
    support assignment,not full original-stock sequencing. The potential is data-not-shown
    with a methods/results pH discrepancy. This entry reaction is separate from overall
    O2 consumption and cannot establish a complete uphill route.
  target_ids:
  - traitmech:000107
  evidence_ids:
  - source-1
  - source-8
  - source-9
  - source-10
  - source-21
- assessment_id: ontology-boundaries
  area: grounding
  topic: Cyc2/Cyc1/preparation labels and chemical pools
  outcome: supported
  summary: Exact O2 identity is checked. Operational iron pools and stalk material
    are not equated to free ions or one mineral. GO ferroxidase activity includes
    a complete oxygen-dependent reaction and is not assigned to isolated Cyc2 heme
    reduction. The bounded exact-name GO query does not prove ontology-wide absence.
    IPR028871 is a blue-copper binding site,not a whole rusticyanin family. Unreviewed
    PE4 Cyc2 entries without verified proteome/experimental-structure routes are retained
    as provenance,not misdeclared examples.
  target_ids:
  - traitmech:000107
  evidence_ids:
  - source-23
  - source-14
  - source-20
  - source-9
  - source-13
  - source-10
  - source-12
  - source-18
- assessment_id: comparative-boundaries
  area: graph
  topic: Removed generic oxidase-niche,multiheme and nitrite/NO assertions
  outcome: supported
  summary: Li,Hoover and Tothero combine comparative genomics,prediction,field expression
    and prior literature. Proposed carrier routes and terminal-oxidase niches are
    not all directly tested. Transcript percentiles are not flux; manually added iron
    reactions and ATP gapfilling are not independent energetic proof. Removing overclaimed
    edges preserves these hypotheses as an OPEN follow-up,without asserting the biology
    is false or merging distinct taxa into one chain.
  target_ids:
  - traitmech:000107
  evidence_ids:
  - source-3
  - source-4
  - source-5
  - source-1
  - source-2
- assessment_id: provenance-products
  area: provenance
  topic: Twenty-three verified sources,guarded history and derived products
  outcome: supported
  summary: Twenty-one selected objects plus two verified reused sources retain immutable
    object/record hashes and truthful pending library receipts. Ten unchanged native
    main images are a task-created package,not a publisher supplement; all were viewed,along
    with the selected Keffer PDF pages. The wrong preprint,CAPTCHA and unavailable
    source bodies are excluded. Guarded curation/history,maintained regeneration,exact
    product comparisons and QC passed at the declared revision. No Drive publication
    or independent approval is inferred.
  target_ids:
  - traitmech:000107
  evidence_ids:
  - source-1
  - source-2
  - source-22
  - source-21
  - source-18
  - source-10
  - source-12
findings: []
actions: []
links:
- research/iron-oxidation-causal-research-2026-12-11.md
- research/iron-oxidation-causal-sources-2026-12-11.json
- history/records/iron_oxidation/2026-12-11T170758Z-codex-15cf0f.yaml
- history/records/iron_oxidation/2026-12-11T171519Z-codex-f2a395.yaml
limitations:
- Representative native PV1 physiology,engineered PV1 Cyc2 chemistry and an acidophile
  protein preparation are distinct evidence contexts,not one complete cross-taxon
  respiratory chain.
- Iron-gradient,sulfate and citrate preparations differ in speciation. No direct metallic-iron
  enzyme activity,unique stalk mineral phase,complete Fe(III) mass balance or invariant
  chemical stoichiometry is inferred.
- Neither protein assay establishes native genetic necessity or organismal growth
  yield. Enrichment purity,engineered leader/tags and the modified heme-maturation
  plasmid remain explicit.
- The acidophile study gives heterogeneous complexes,partial MS identifications and
  condition-dependent component detection. Far-Western binding is not directional
  kinetics; uphill activity could not be measured. Exact proton/ATP stoichiometry
  is unresolved.
- Original acidophile stock identity is not explicit in the assessed main source.
  Current taxonomic names are retained alongside historical names. The inaccessible
  Malarte2005 full text,unresolved Table2 Cyc1 GI2851568 and three rusticyanin PDB/reference
  substitutions remain explicit.
- All Castelle main text/tables/figures,selected Emerson growth/morphology/methods/Figures1–2,and
  Keffer main pages1–12/Figures1–9 were assessed. Raw spectra/MS,full engineered construct
  and published supplements were not assessed.
- Li2023,Hoover2023 and Tothero2024 were assessed only in specified comparative/metabolism/model
  sections. Genome predictions,field expression and manually imposed model reactions
  are not independent catalytic or growth proof. Their remaining text,pixels,supplements
  and raw data are outside scope.
- A returned Keffer bioRxiv preprint is distinct from the selected journal version.
  CAPTCHA/HTTP503 bodies and the inaccessible native correction are excluded from
  selected publication evidence.
- All selected library objects are locally durable with truthful receipts; Drive publication
  remains pending. Unknown rights are not promoted to an inferred license.
- Definition,hierarchy,REVIEWED status,the legacy Leptospirillum example and two inherited
  definition-context references were preserved without a new full review. This is
  a bounded author self-assessment,not independent or human scientific approval.
tags:
- microbiology
- iron-oxidation
- cyc2
- respiration
- primary-evidence
```
