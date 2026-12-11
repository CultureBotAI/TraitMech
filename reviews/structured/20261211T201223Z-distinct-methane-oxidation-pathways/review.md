# Anaerobic methane oxidation: separate archaeal and bacterial mechanisms

- Review: 20261211T201223Z-distinct-methane-oxidation-pathways
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T18:44:36Z
- Finished UTC: 2026-12-11T20:12:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate sulfate-linked archaeal consortia, nitrate-linked Methanoperedens and nitrite-linked Methylomirabilis pathways preserve distinct isotope-exchange, structural, community-flux and whole-cell oxygenation evidence.

## Scope And Provenance

One graph with 21 nodes, 29 edges, one refreshed reference protein example, six primary record-evidence additions, an OPEN gap, both history layers and affected products.

Selection: One existing microbiology AOM record selected after sulfate reduction. Seven primary documents and native sequence, structure, proteome and ontology evidence support the bounded graph. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base db65e678fb14cb9437fa8d4c541a9b0b20ff4ac8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000033 | data/traits/metabolism/anaerobic_oxidation_of_methane.yaml | maintained | anaerobic oxidation of methane |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000033 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000033 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000033 | Every declared public input matches its exact committed blob. |
| derived-products | passed | True | traitmech:000033 | Rendered graph scientific fields and search entry equal the record; other changed pages are timestamp-only. |
| source-canary | passed | True | traitmech:000033 | All 36 excerpt occurrences match acquired primary text case-sensitively after Unicode and whitespace normalization, excluding XML reference lists. No new graph, predicate, snippet or grounding findings; two inherited definition-context missing snippets remain. Each primary source contributes at most 25 quoted words. Nonliteral private wording and a bibliography-only match were corrected before guarded curation. |
| protein-identity | passed | True | traitmech:000033 | Native sequence and structure responses distinguish the current 567-residue Mnv1 reference, deleted historical BLZ2 accession and 397-residue environmental fragment. The later reference-proteome check confirms UP000218615; the earlier pending field is retained as historical state, not a current unresolved identity check. |
| focused-uniprot | passed | True | traitmech:000033 | The maintained live UniProt audit passed for active A0A284VQI9 with zero findings. |

## Scientific And Domain Assessments

### Edges 0–4: MCR-dependent methane functionalization

graph: supported. Targets: traitmech:000033.

Scheller supplementary time courses, pressure and temperature dependence, NMR assignments and enzyme-state measurements support purified M. marburgensis MCR-I incorporation of methane-derived carbon into methyl-CoM at 60 C. This is a near-equilibrium isotope-exchange system containing methyl-CoM and thiol/disulfide pools. CoB regeneration is distinct from protein synthesis. Complete main assay recipe and raw spectra remain unassessed; no net organismal AOM or native ANME turnover is claimed.

### Edges 5–6: bounded MCR contribution to archaeal pathways

graph: supported. Targets: traitmech:000033.

Wegener pathway interpretation and Muller native ANME structures connect methane functionalization to the archaeal branches as explicit pathway inference. The AOM50 consortium, three structural enrichments and purified methanogen enzyme are distinct preparations. Muller did not follow purification with reactivated methane-turnover assays; tentative methyl-CoM density was omitted from the final model. PTM functions, radical intermediates and gas tunnels remain hypotheses.

### Edges 7–11: methane and sulfate inputs, carbon and sulfide products

graph: supported. Targets: traitmech:000033.

Wegener measures sulfate-linked net AOM in the 50 C ANME-1/SRB enrichment with methane, inorganic carbon, sulfate and sulfide assays. Gross forward/backward radiocarbon fluxes are distinct from net turnover and fitted intracellular reversibilities. Carbon-isotope shift alone is not a phenotype test. Conflicting molybdate concentrations, high-sulfate replication and malformed method units are not adopted. Neither protein conservation nor co-occurrence establishes DIET sufficiency.

### Edges 12–16: nitrate-linked Methanoperedens branch

graph: supported. Targets: traitmech:000033.

Haroon supplementary composition, narGH assignment and community mass balances support the nitrate-linked branch, while the primary erratum supplies corrected carbon-dioxide and nitrite products. Nitrate-to-nitrite allocation and anammox nitrite consumption are inferred from community balances, not independently measured population fluxes. Dinitrogen is therefore not assigned as the direct archaeal product. Co-aggregation and unsuccessful BES inhibition are not direct electron-transfer or isolated MCR perturbation evidence.

### Edges 17–20: nitrite-supported bacterial methane oxidation

graph: supported. Targets: traitmech:000033.

Ettwig whole-cell Ooij assays couple nitrite addition to methane consumption and labelled dinitrogen under externally anoxic conditions. Tested nitrate and N2O additions were negative until nitrite was supplied; these are condition-specific results, not universal lineage exclusions. Small N2O signals remain explicit. Twente genomic material and the Ooij enrichment differ; no exact sequence identity or pure-culture sufficiency is inferred.

### Edges 21–28: operational oxygen formation and inferred methane oxygenation

graph: supported. Targets: traitmech:000033.

Nitrite-derived oxygen release and whole-cell propylene oxidation with isotope incorporation and acetylene sensitivity support internal oxygen production and pMMO involvement. The methane-to-methanol activity is an explicitly labelled pathway inference from genomic/proteomic and surrogate-substrate evidence, not purified pMMO product identification. The oxygen-producing enzyme remains unidentified; no invented Nod identity or NorZ sufficiency is used. Pool-trapping controls do not exclude every tightly coupled alternative intermediate.

### Mnv1 reference, BLZ2 structure and environmental marker boundaries

grounding: supported. Targets: traitmech:000033.

Active A0A284VQI9 is an unreviewed 567-residue, homology-level reference at entry 23 and sequence 1. Native UP000218615 metadata confirms Mnv1 reference assembly GCA_900196725.1. Vaksmaa supplies tested marker-family context, not an exact purified-protein assay or flux measurement. The 562-residue BLZ2 structural alpha differs; its historical accession is deleted, while the webpage-linked 397-residue environmental fragment is nonidentical. Neither candidate replaces the current reference or transfers structural proof to it.

### Complex, activities, reference chemicals and operational pools

grounding: supported. Targets: traitmech:000033.

Active GO:0044674 identifies the MCR complex rather than physiological direction. Native chemical identities are separate from evidence for reaction direction, acceptor use or phenotype. Inorganic carbon and sulfide remain measured operational pools. The nitrite-linked oxygen-forming process has no invented enzyme identity, and pMMO complex and oxygenation activity remain distinct. Nitric oxide is retained as source context without an unsupported new intermediate edge.

### 24 registered objects, 36 excerpts and guarded products

provenance: supported. Targets: traitmech:000033.

Fourteen newly registered and ten reused original objects match immutable library records and current receipts. Short primary excerpts exclude bibliography-only matches. Selected supplement, erratum and Ettwig PDF pages were visually inspected; XML figure pixels and raw data were not. Guarded curation, both history layers, regeneration, rendered/search equality and exact-source QC pass. Publication remains pending; the scientific review is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/nature12619; https://www.nature.com/articles/nature12619.pdf | supports | Complete one-page primary correction visually assessed after rendering with cached PyMuPDF because pdftoppm was not on PATH. Equation1 adds CO2 to the products: CH4 +4NO3- -&gt; CO2 +4NO2- +2H2O. This is the corrected net nitrate-AOM reaction, not a purified enzyme experiment. The original paper remains separately identified. |
| source-2 | doi:10.1038/s41467-025-63387-1; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12413448/fullTextXML | supports | Complete main scientific text, Methods, Table1, Figures1-4 captions and data availability assessed; figure pixels, supplements, raw diffraction and raw MS unassessed. Native MCR from distinct ANME-2c and two ANME-2d enrichments is structurally characterized, not reactivated for a turnover assay. Native9QR1 identifies a BLZ2 alpha sequence distinct from current A0A284VQI9. The webpage-linked A0A1Q1NAL3 is a fragment; the deposited alpha reference A0A6A2FLY3 is deleted from current UniProt. Neither is adopted as an active structure-backed example. Methyl-CoM had low occupancy and was omitted from the deposited model; do not claim its deposited structural detection or direct methane turnover. Seven PTMs are structurally and LC-MS supported, but their causal functions remain proposed. No dedicated methane gas tunnel detected under the tested CAVER and Kr conditions; this does not exclude all dynamic access pathways. |
| source-3 | doi:10.1126/sciadv.abe4939; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8099194/fullTextXML | supports | Complete main scientific text, Methods, Table1 and Figures1-6 captions assessed; pixels, supplements and raw data unassessed. AOM50 ANME-1/Ca.Desulfofervidus auxilii consortia at50C support net methane oxidation, DIC production and sulfate dependence with separate gross forward/backward radiocarbon flux measurements. The intracellular reversibilities and energetic partition are model fits, not purified enzyme reactions. Results/Methods disagree on molybdate concentration and high-sulfate replicate count; exact conflicting values are not adopted. An incomplete DIC method sentence, a sulfide aliquot unit inconsistency and an HS-CoB naming error are retained as source limitations. |
| source-4 | doi:10.1038/nature08883; https://cea.hal.science/cea-00907649v1/file/Ett.pdf | supports | Complete archived article and full Methods read as nine-page PDF including HAL cover; scientific pages2-6 and8-9 visually assessed, including Figures1-4 and Table1. Ooij whole cells at30C,pH7.3 couple methane oxidation to nitrite-dependent N2 formation and support nitrite-derived oxygen production and pMMO involvement through isotope,propylene and acetylene assays. This is a mixed enrichment, not purified pMMO or NO dismutase. The NO-dismutating enzyme identity remains unassigned. Twente genomic sequence and Ooij population consensus differ and are not interchangeable assay stocks. No universal nitrate or N2O incapacity across Methylomirabilis is inferred; the tested Ooij condition was negative. Small N2O signals remain explicit. Micro-unit symbols were checked visually because extraction rendered them incorrectly. |
| source-5 | doi:10.1007/s00253-016-8065-8; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5266762/fullTextXML | supports | Complete main Introduction,Methods,Results,Discussion,Tables1-3 and Figures1-3 captions assessed; pixels,supplements and raw sequences unassessed. The study designs and validates mcrA PCR/qPCR markers using six environmental sources and a Vercelli enrichment. It supports gene-family detection and phylogeny, not purified McrA catalysis or the exact current Mnv1 reference sequence. Copy counts do not measure AOM flux. Abstract/Results disagree on the sample carrying the lowest count, and Methods/Table1 disagree on the16S amplicon length; those values are not adopted. Current UniProt/proteome metadata supply accession-specific reference identity separately. |
| source-6 | source:nature:10.1038-nature12375-supplement-pdf; https://static-content.springer.com/esm/art%3A10.1038%2Fnature12375/MediaObjects/41586_2013_BFnature12375_MOESM40_ESM.pdf | supports | Complete17-page official supplement text assessed; pages1,3,4,15,16,17 visually assessed. Tables1,6,10 distinguish mixed-community composition, narGH genome assignment and mass-balance inference. FiguresS12-14 support total methane/CO2 trends, no clear BES inhibition and co-aggregation. Separate Excel tables and the main full Methods remain unassessed. Co-aggregation is not DIET and isotope-batch total-pool axes do not reproduce isotope measurements. Corrected reaction sourced separately from the erratum. |
| source-7 | source:nature:10.1038-nature09015-supplement-pdf; https://static-content.springer.com/esm/art%3A10.1038%2Fnature09015/MediaObjects/41586_2010_BFnature09015_MOESM260_ESM.pdf | supports | Complete11-page official supplement text assessed; pages1,4,5,6,7,8 visually assessed. Purified M.marburgensis MCR-I incorporates13CH4 into methyl-CoM in a near-equilibrium isotope-exchange assay at60C. NMR assignments, two time-course runs, pressure/temperature dependence and UV-visible enzyme state support biochemical methane functionalization. No whole-cell AOM phenotype, ANME stock equivalence or complete net methane oxidation is inferred. Main full assay recipe and raw spectra unassessed; proposed catalytic intermediates remain hypotheses. |
| source-8 | source:pdb:9QR1-mmcif; https://files.rcsb.org/download/9QR1.cif | context_only | Native0.98A BLZ2 X-ray deposition and Muller2025 DOI verified. Alpha562/beta434/gamma249 polymers, taxon2035255 and historical UniProt references inspected. Alpha modeled residues2-561. The alpha reference A0A6A2FLY3 is deleted in current UniProt; webpage-linked A0A1Q1NAL3 is a nonidentical397aa fragment. Active A0A284VQI9 is567aa and belongs to another reference taxon. Structure supports a generic complex, not catalytic turnover or an active exact UniProt example. Raw diffraction and independent refinement unassessed. |
| source-9 | source:uniprot:A0A1Q1NAL3-json; https://rest.uniprot.org/uniprotkb/A0A1Q1NAL3.json | context_only | Current unreviewed397aa environmental McrA fragment, taxon1821055, entry21/sequence1 and homology-level existence. It does not equal the full9QR1 alpha polymer and has no native PDB cross-reference. Rejected as an exact structural protein example. |
| source-10 | source:uniprot:A0A6A2FLY3-json; https://rest.uniprot.org/uniprotkb/A0A6A2FLY3.json | context_only | Native response explicitly identifies Inactive/DELETED status with reason not part of a reference proteome and UniParcUPI0006DA10CF. The historical9QR1 alpha reference cannot be adopted as an active current UniProt example. |
| source-11 | source:uniprot:A0A284VQI9-json; https://rest.uniprot.org/uniprotkb/A0A284VQI9.json | context_only | Active unreviewed McrA reference,567aa,taxon1392998,entry23/sequence1,proteomeUP000218615. Protein existence is inferred from homology, with no native PDB cross-reference; original citation is a2017 genome submission. It is distinct from the BLZ2 structural alpha, environmental amplicon and M.marburgensis assay enzyme. Reference-proteome metadata and primary literature are checked separately before retention. NativeUP000218615 confirms a reference proteome for Mnv1; Vaksmaa2017 supplies bounded marker-family context, not an exact purified-protein assay. The live current-accession audit passed. |
| source-12 | source:ols:GO0044674-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0044674 | context_only | Active cellular-component term for the methyl coenzyme M reductase alpha2beta2gamma2 complex. Its methanogenesis wording is not a physiological directionality result. Protein complex, molecular activity and organismal phenotype remain separate. |
| source-13 | source:ols:CHEBI16183-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16183 | context_only | Active methane reference identity with formulaCH4 and neutral charge. Chemical identity alone does not establish oxidation, isotope flux, acceptor use or organismal phenotype. |
| source-14 | source:uniprot:UP000218615-json; https://rest.uniprot.org/proteomes/UP000218615.json | context_only | Native reference-proteome metadata for taxon1392998, current Ca.Methanoperedens nitratireducens label, Mnv1 assemblyGCA_900196725.1 and BioSampleSAMEA104141092. The2017 genome submission supports reference identity, not a purified protein or an axenic activity assay. Mnv1 is not the BLZ2 structural preparation or an environmental amplicon. |
| source-15 | source:ols:CHEBI58286-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58286 | context_only | Reused active native CHEBI:58286 identity. Reference chemical form is separate from measured protonation, reaction direction and physiological evidence. |
| source-16 | source:ols:CHEBI17790-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17790 | context_only | Reused active native CHEBI:17790 identity. Reference chemical form is separate from measured protonation, reaction direction and physiological evidence. |
| source-17 | source:ols:CHEBI58411-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58411 | context_only | Reused active native CHEBI:58411 identity. Reference chemical form is separate from measured protonation, reaction direction and physiological evidence. |
| source-18 | source:ols:CHEBI58596-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58596 | context_only | Reused active native CHEBI:58596 identity. Reference chemical form is separate from measured protonation, reaction direction and physiological evidence. |
| source-19 | source:ols:CHEBI16189-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16189 | context_only | Reused active native CHEBI:16189 identity. Reference chemical form is separate from measured protonation, reaction direction and physiological evidence. |
| source-20 | source:ols4:CHEBI-17632-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused active native CHEBI:17632 identity. Reference chemical form is separate from measured protonation, reaction direction and physiological evidence. |
| source-21 | source:ols4:CHEBI-16301-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused active native CHEBI:16301 identity. Reference chemical form is separate from measured protonation, reaction direction and physiological evidence. |
| source-22 | source:ols4:CHEBI-16480-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16480 | context_only | Reused active native CHEBI:16480 identity. Reference chemical form is separate from measured protonation, reaction direction and physiological evidence. |
| source-23 | source:ols4:CHEBI-17997-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17997 | context_only | Reused active native CHEBI:17997 identity. Reference chemical form is separate from measured protonation, reaction direction and physiological evidence. |
| source-24 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Reused active native CHEBI:15379 identity. Reference chemical form is separate from measured protonation, reaction direction and physiological evidence. |

## Limits And Additional Notes

- The graph combines distinct preparations. M.marburgensis MCR isotope exchange,ANME-1/SRB AOM50 physiology,nitrate-linked community mass balances,BLZ2 structures,Mnv1 sequence reference and Ooij bacterial assays are not interchangeable.
- Scheller2010 demonstrates biochemical reverse feasibility in a near-equilibrium isotope-exchange system. Muller2025 does not reactivate ANME MCR for turnover; a tentative methyl-CoM fit was omitted from the final deposited model.
- Wegener2021 distinguishes gross and net fluxes. Fitted intracellular reversibility and energetic partition are not isolated enzyme rates; Results/Methods inhibitor concentration and replication inconsistencies are not resolved by assumption.
- Haroon2013 branch allocation follows mixed-community mass balances. The erratum corrects chemical products; co-aggregation and negative BES inhibition do not demonstrate DIET or an isolated MCR lesion.
- Ettwig2010 supports nitrite-derived oxygen formation and pMMO involvement operationally. NO-dismutating enzyme identity,isolated sufficiency and fully reconstituted methane-to-methanol chemistry remain unresolved. Negative acceptor tests are limited to the tested Ooij condition.
- A0A284VQI9 remains an unreviewed annotation-level reference; native proteome metadata and primary marker-family evidence do not establish exact experimental-stock equivalence. Fragment and deleted structural candidates are explicitly rejected.
- Haroon/Scheller main full Methods,separate Haroon spreadsheets,unassessed supplements,raw data and XML-source figure pixels remain outside the evidence claim. Selected primary PDF pages were visually inspected.
- Fourteen newly registered and ten reused objects are checked against immutable records and current receipts. Publication remains pending,not successful Drive sharing. Native originals remain outside tracked research prose.
- Native electron transfer,energy coupling,oxygen-producing catalyst and alternate lineages remain OPEN. Definition,hierarchy,canonical example,REVIEWED status and two inherited context references are preserved without a new full review. Two unchanged missing-snippet warnings remain; scientific review independence is author self-review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T201223Z-distinct-methane-oxidation-pathways
kind: record
repository: culturebotai/TraitMech
title: 'Anaerobic methane oxidation: separate archaeal and bacterial mechanisms'
started_at: '2026-12-11T18:44:36Z'
finished_at: '2026-12-11T20:12:23Z'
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
summary: Separate sulfate-linked archaeal consortia, nitrate-linked Methanoperedens
  and nitrite-linked Methylomirabilis pathways preserve distinct isotope-exchange,
  structural, community-flux and whole-cell oxygenation evidence.
source:
  git_revision: db65e678fb14cb9437fa8d4c541a9b0b20ff4ac8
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
    sha256: 183ede8e2fdcd37b5cd7ad1bc086d05850e58dfaf4c777abe6402a23954470d7
    role: context
  - path: app/dashboard/priority.json
    sha256: a807c7968abf5b9fa5e433712cf413aa0a1403857a0f91f0f8465d2a58133e28
    role: context
  - path: app/discussions/data.js
    sha256: abe0be21e52be924f64871250881f1b2518b20bf4bdcb39e0117f6c9c7e62765
    role: context
  - path: data/traits/metabolism/anaerobic_oxidation_of_methane.yaml
    sha256: 13346638629f1f28b097691ef5f0defc4245bf7b66499de59635fac3171504f0
    role: target
  - path: data/traits/metabolism/anaerobic_respiration.yaml
    sha256: f49aac37715b6e3b9b3c40fc2a4ce52ae4ac1a7050f72133f6ae1bf6d0102f42
    role: context
  - path: data/traits/metabolism/dissimilatory_sulfate_reduction.yaml
    sha256: 32ea14e50ba6431b3e37b165034bf50e8542519649026954bcbfdfc30992b43a
    role: context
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
  - path: history/records/anaerobic_oxidation_of_methane/2026-12-11T195249Z-codex-a29c31.yaml
    sha256: 759145c6910c41b1970b549c6a25a9c648718d0fd574e7ab9cc2b8d0579e3a2a
    role: context
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 0f90ba8781181fabe7a993aea9a924d6a77a7244689f8ee5091c17fb3065e35b
    role: context
  - path: pages/traits/metabolism/anaerobic_oxidation_of_methane.html
    sha256: 1fa7a5010b9844875560544025fc8f4f8d4e90b3e0cf8111ca406bbda33eda26
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 5d526d5e99a69af5da5ae44d0e10cc23d06e9ba44068feeb0b36bfdacb0b72ca
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d421706f81c31508b5efba7bcab836ebd91e63c2a5eee714649999ef3ed4ffdf
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 06d44837b5e5be44286b79fe5c2c71a32aa9222b1fb1e06bf0c24763baf39ee1
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 81133d5ae8cb2d11f42ab18aa531143816bc8a03cc8e8de98a6f36c29ae86d03
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 3401974535b948697d5b708abaa14b059d7fa0d744002b4fc7855768207c4d6b
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b610ace03459e71fb2fa299240d0f0f389739ceab37889ae2e766761d7c48251
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 74b12bbb2e51a7aeedd9aee3bb45c494afe8fc8c31b3111a047008440d4a5be9
    role: context
  - path: research/aom-causal-research-2026-12-11.md
    sha256: ea6ac5fe827c7d2fe7979d141bb143e65affd1c75d81e1eb486d8937d5d023f2
    role: context
  - path: research/aom-causal-sources-2026-12-11.json
    sha256: 670734133c9e016d0598fdb0751c05a99b61767fed128844b2205e0c2e66563d
    role: context
  - path: research/traits/metabolism/anaerobic_oxidation_of_methane-deep-research-falcon.md
    sha256: 58a3d349410fcb97257da915047e98e7d545266d72b08cec566c3a83b241d5db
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
- target_id: traitmech:000033
  path: data/traits/metabolism/anaerobic_oxidation_of_methane.yaml
  label: anaerobic oxidation of methane
  kind: maintained
  ownership_note: Maintained TraitRecord; use guarded writer and both history layers
    for changes.
scope:
  description: One graph with 21 nodes, 29 edges, one refreshed reference protein
    example, six primary record-evidence additions, an OPEN gap, both history layers
    and affected products.
  selection: One existing microbiology AOM record selected after sulfate reduction.
    Seven primary documents and native sequence, structure, proteome and ontology
    evidence support the bounded graph. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000033
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, canonical example, REVIEWED status and two inherited
      definition-context references
    reason: Preserved without a new full assessment; two unchanged missing-snippet
      warnings remain.
  - target: Native ANME turnover, oxygen-producing catalyst, complete electron transfer
      and energy coupling, alternate lineages
    reason: Not established by the representative experiments; retained as an OPEN
      discussion.
  - target: Haroon and Scheller main full Methods, separate Haroon spreadsheets, unassessed
      supplements and raw data
    reason: The accessible official supplements and Haroon erratum have bounded roles;
      inaccessible main text is not treated as assessed.
  - target: Muller, Wegener and Vaksmaa figure pixels
    reason: Main text, Methods, tables and captions were assessed; selected primary
      PDF pages received visual inspection.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just audit-uniprot --merge-existing --accession A0A284VQI9
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000033
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000033
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input matches its exact committed blob.
  target_ids:
  - traitmech:000033
  command: uv run --offline python .temp/causal-20261210/inspect_aom_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph scientific fields and search entry equal the record; other
    changed pages are timestamp-only.
  target_ids:
  - traitmech:000033
  command: uv run --offline python .temp/causal-20261210/verify_aom_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All 36 excerpt occurrences match acquired primary text case-sensitively
    after Unicode and whitespace normalization, excluding XML reference lists. No
    new graph, predicate, snippet or grounding findings; two inherited definition-context
    missing snippets remain. Each primary source contributes at most 25 quoted words.
    Nonliteral private wording and a bibliography-only match were corrected before
    guarded curation.
  target_ids:
  - traitmech:000033
  command: uv run --offline --with beautifulsoup4==4.14.3 --with pymupdf==1.26.7 python
    .temp/causal-20261210/check_aom_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-identity
  name: protein-identity
  status: passed
  required: true
  summary: Native sequence and structure responses distinguish the current 567-residue
    Mnv1 reference, deleted historical BLZ2 accession and 397-residue environmental
    fragment. The later reference-proteome check confirms UP000218615; the earlier
    pending field is retained as historical state, not a current unresolved identity
    check.
  target_ids:
  - traitmech:000033
  command: uv run --offline --with biopython==1.88 python .temp/causal-20261210/verify_aom_protein_identity.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The maintained live UniProt audit passed for active A0A284VQI9 with zero
    findings.
  target_ids:
  - traitmech:000033
  command: uv run --offline python .temp/causal-20261210/run_aom_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/nature12619
  locator: https://www.nature.com/articles/nature12619.pdf
  accessed_at: '2026-12-11T19:37:48.702576Z'
  support: supports
  summary: 'Complete one-page primary correction visually assessed after rendering
    with cached PyMuPDF because pdftoppm was not on PATH. Equation1 adds CO2 to the
    products: CH4 +4NO3- -> CO2 +4NO2- +2H2O. This is the corrected net nitrate-AOM
    reaction, not a purified enzyme experiment. The original paper remains separately
    identified.'
  snapshot_sha256: fc774dacca94e84823351e3c977ce094d846bb1da594ce99e591e84c8b263992
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41467-025-63387-1
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12413448/fullTextXML
  accessed_at: '2026-12-11T19:37:48.899796Z'
  support: supports
  summary: Complete main scientific text, Methods, Table1, Figures1-4 captions and
    data availability assessed; figure pixels, supplements, raw diffraction and raw
    MS unassessed. Native MCR from distinct ANME-2c and two ANME-2d enrichments is
    structurally characterized, not reactivated for a turnover assay. Native9QR1 identifies
    a BLZ2 alpha sequence distinct from current A0A284VQI9. The webpage-linked A0A1Q1NAL3
    is a fragment; the deposited alpha reference A0A6A2FLY3 is deleted from current
    UniProt. Neither is adopted as an active structure-backed example. Methyl-CoM
    had low occupancy and was omitted from the deposited model; do not claim its deposited
    structural detection or direct methane turnover. Seven PTMs are structurally and
    LC-MS supported, but their causal functions remain proposed. No dedicated methane
    gas tunnel detected under the tested CAVER and Kr conditions; this does not exclude
    all dynamic access pathways.
  snapshot_sha256: 9a760e7252f9e60e5a66081cc5a0a3ee05e490453c9941ecd3f2ad9499d4ef3d
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1126/sciadv.abe4939
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8099194/fullTextXML
  accessed_at: '2026-12-11T19:37:49.093004Z'
  support: supports
  summary: Complete main scientific text, Methods, Table1 and Figures1-6 captions
    assessed; pixels, supplements and raw data unassessed. AOM50 ANME-1/Ca.Desulfofervidus
    auxilii consortia at50C support net methane oxidation, DIC production and sulfate
    dependence with separate gross forward/backward radiocarbon flux measurements.
    The intracellular reversibilities and energetic partition are model fits, not
    purified enzyme reactions. Results/Methods disagree on molybdate concentration
    and high-sulfate replicate count; exact conflicting values are not adopted. An
    incomplete DIC method sentence, a sulfide aliquot unit inconsistency and an HS-CoB
    naming error are retained as source limitations.
  snapshot_sha256: 12ea5b8167df6312d151e42ae8e00a711b8e6ef712759a2cf83fb9df500ab6d4
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1038/nature08883
  locator: https://cea.hal.science/cea-00907649v1/file/Ett.pdf
  accessed_at: '2026-12-11T19:37:49.671041Z'
  support: supports
  summary: Complete archived article and full Methods read as nine-page PDF including
    HAL cover; scientific pages2-6 and8-9 visually assessed, including Figures1-4
    and Table1. Ooij whole cells at30C,pH7.3 couple methane oxidation to nitrite-dependent
    N2 formation and support nitrite-derived oxygen production and pMMO involvement
    through isotope,propylene and acetylene assays. This is a mixed enrichment, not
    purified pMMO or NO dismutase. The NO-dismutating enzyme identity remains unassigned.
    Twente genomic sequence and Ooij population consensus differ and are not interchangeable
    assay stocks. No universal nitrate or N2O incapacity across Methylomirabilis is
    inferred; the tested Ooij condition was negative. Small N2O signals remain explicit.
    Micro-unit symbols were checked visually because extraction rendered them incorrectly.
  snapshot_sha256: fb596fe2797d4910ab3f3abcdd349bca667883c6f34c7f585d5195f2c74f6256
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1007/s00253-016-8065-8
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5266762/fullTextXML
  accessed_at: '2026-12-11T19:51:03.246841Z'
  support: supports
  summary: Complete main Introduction,Methods,Results,Discussion,Tables1-3 and Figures1-3
    captions assessed; pixels,supplements and raw sequences unassessed. The study
    designs and validates mcrA PCR/qPCR markers using six environmental sources and
    a Vercelli enrichment. It supports gene-family detection and phylogeny, not purified
    McrA catalysis or the exact current Mnv1 reference sequence. Copy counts do not
    measure AOM flux. Abstract/Results disagree on the sample carrying the lowest
    count, and Methods/Table1 disagree on the16S amplicon length; those values are
    not adopted. Current UniProt/proteome metadata supply accession-specific reference
    identity separately.
  snapshot_sha256: 96b7a67a904b9bb148765a9c2e21765edd41b251bb1620a514dcb1959089da40
- evidence_id: source-6
  kind: primary_source
  reference: source:nature:10.1038-nature12375-supplement-pdf
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fnature12375/MediaObjects/41586_2013_BFnature12375_MOESM40_ESM.pdf
  accessed_at: '2026-12-11T19:43:02.766810Z'
  support: supports
  summary: Complete17-page official supplement text assessed; pages1,3,4,15,16,17
    visually assessed. Tables1,6,10 distinguish mixed-community composition, narGH
    genome assignment and mass-balance inference. FiguresS12-14 support total methane/CO2
    trends, no clear BES inhibition and co-aggregation. Separate Excel tables and
    the main full Methods remain unassessed. Co-aggregation is not DIET and isotope-batch
    total-pool axes do not reproduce isotope measurements. Corrected reaction sourced
    separately from the erratum.
  snapshot_sha256: d413262563f1409d4dbbf203d6122fb6ca8f7ae97fb59de2f92e47e64cbb5500
- evidence_id: source-7
  kind: primary_source
  reference: source:nature:10.1038-nature09015-supplement-pdf
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fnature09015/MediaObjects/41586_2010_BFnature09015_MOESM260_ESM.pdf
  accessed_at: '2026-12-11T19:43:02.807120Z'
  support: supports
  summary: Complete11-page official supplement text assessed; pages1,4,5,6,7,8 visually
    assessed. Purified M.marburgensis MCR-I incorporates13CH4 into methyl-CoM in a
    near-equilibrium isotope-exchange assay at60C. NMR assignments, two time-course
    runs, pressure/temperature dependence and UV-visible enzyme state support biochemical
    methane functionalization. No whole-cell AOM phenotype, ANME stock equivalence
    or complete net methane oxidation is inferred. Main full assay recipe and raw
    spectra unassessed; proposed catalytic intermediates remain hypotheses.
  snapshot_sha256: 42387185e7d83b4cf8f9997fcd75f331f36bbfff2a6723b2638b2ac2d2538ab9
- evidence_id: source-8
  kind: database
  reference: source:pdb:9QR1-mmcif
  locator: https://files.rcsb.org/download/9QR1.cif
  accessed_at: '2026-12-11T19:43:02.850286Z'
  support: context_only
  summary: Native0.98A BLZ2 X-ray deposition and Muller2025 DOI verified. Alpha562/beta434/gamma249
    polymers, taxon2035255 and historical UniProt references inspected. Alpha modeled
    residues2-561. The alpha reference A0A6A2FLY3 is deleted in current UniProt; webpage-linked
    A0A1Q1NAL3 is a nonidentical397aa fragment. Active A0A284VQI9 is567aa and belongs
    to another reference taxon. Structure supports a generic complex, not catalytic
    turnover or an active exact UniProt example. Raw diffraction and independent refinement
    unassessed.
  snapshot_sha256: 799eb077133e9a2f874683f32f78ea4678df773365ad045d47b7ec801ed8b465
- evidence_id: source-9
  kind: database
  reference: source:uniprot:A0A1Q1NAL3-json
  locator: https://rest.uniprot.org/uniprotkb/A0A1Q1NAL3.json
  accessed_at: '2026-12-11T19:43:02.851429Z'
  support: context_only
  summary: Current unreviewed397aa environmental McrA fragment, taxon1821055, entry21/sequence1
    and homology-level existence. It does not equal the full9QR1 alpha polymer and
    has no native PDB cross-reference. Rejected as an exact structural protein example.
  snapshot_sha256: cc6f8b2485cd0511cdc41c8d0fefacda9f30f629ed33084a4f9d70468442fd86
- evidence_id: source-10
  kind: database
  reference: source:uniprot:A0A6A2FLY3-json
  locator: https://rest.uniprot.org/uniprotkb/A0A6A2FLY3.json
  accessed_at: '2026-12-11T19:43:02.852474Z'
  support: context_only
  summary: Native response explicitly identifies Inactive/DELETED status with reason
    not part of a reference proteome and UniParcUPI0006DA10CF. The historical9QR1
    alpha reference cannot be adopted as an active current UniProt example.
  snapshot_sha256: fa4153aadfd0107aa98443bf09c602ffd313531055b7ad0dfd23afc13d75efb0
- evidence_id: source-11
  kind: database
  reference: source:uniprot:A0A284VQI9-json
  locator: https://rest.uniprot.org/uniprotkb/A0A284VQI9.json
  accessed_at: '2026-12-11T19:43:02.853553Z'
  support: context_only
  summary: Active unreviewed McrA reference,567aa,taxon1392998,entry23/sequence1,proteomeUP000218615.
    Protein existence is inferred from homology, with no native PDB cross-reference;
    original citation is a2017 genome submission. It is distinct from the BLZ2 structural
    alpha, environmental amplicon and M.marburgensis assay enzyme. Reference-proteome
    metadata and primary literature are checked separately before retention. NativeUP000218615
    confirms a reference proteome for Mnv1; Vaksmaa2017 supplies bounded marker-family
    context, not an exact purified-protein assay. The live current-accession audit
    passed.
  snapshot_sha256: 846ee4e3acd36d89b4834be9936c64915bc76701040e53577c38eeb0714f13f2
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0044674-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0044674
  accessed_at: '2026-12-11T19:43:02.854502Z'
  support: context_only
  summary: Active cellular-component term for the methyl coenzyme M reductase alpha2beta2gamma2
    complex. Its methanogenesis wording is not a physiological directionality result.
    Protein complex, molecular activity and organismal phenotype remain separate.
  snapshot_sha256: 119fee86945f7b6375bea47cbc22445e10e65424a6212c76208df1f651c49321
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI16183-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16183
  accessed_at: '2026-12-11T19:43:02.855652Z'
  support: context_only
  summary: Active methane reference identity with formulaCH4 and neutral charge. Chemical
    identity alone does not establish oxidation, isotope flux, acceptor use or organismal
    phenotype.
  snapshot_sha256: 16f58df6e8eb109e9797afd26ebeef8d6ea26086c593ea6163a51178da50f1ad
- evidence_id: source-14
  kind: database
  reference: source:uniprot:UP000218615-json
  locator: https://rest.uniprot.org/proteomes/UP000218615.json
  accessed_at: '2026-12-11T19:43:02.856957Z'
  support: context_only
  summary: Native reference-proteome metadata for taxon1392998, current Ca.Methanoperedens
    nitratireducens label, Mnv1 assemblyGCA_900196725.1 and BioSampleSAMEA104141092.
    The2017 genome submission supports reference identity, not a purified protein
    or an axenic activity assay. Mnv1 is not the BLZ2 structural preparation or an
    environmental amplicon.
  snapshot_sha256: 3f6f0b0df5f383e31c29b483bb5dd9cbc1209536ad49a70a05dd497bb6e393f2
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI58286-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58286
  accessed_at: '2026-12-11T07:30:38.770147Z'
  support: context_only
  summary: Reused active native CHEBI:58286 identity. Reference chemical form is separate
    from measured protonation, reaction direction and physiological evidence.
  snapshot_sha256: 22ee24f738b7f9a19550bffb853dcf0895b5554956661e76ff34966266b68ff4
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI17790-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17790
  accessed_at: '2026-12-11T04:52:51Z'
  support: context_only
  summary: Reused active native CHEBI:17790 identity. Reference chemical form is separate
    from measured protonation, reaction direction and physiological evidence.
  snapshot_sha256: 3491493dc6d5bf336264dad362e643749413858dac1b10b47087f47613024b0c
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI58411-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58411
  accessed_at: '2026-12-11T06:55:37.859518Z'
  support: context_only
  summary: Reused active native CHEBI:58411 identity. Reference chemical form is separate
    from measured protonation, reaction direction and physiological evidence.
  snapshot_sha256: be3cd13619a676443a503dbdbee367da85f1ff9158c9adcafff1782fd0679520
- evidence_id: source-18
  kind: database
  reference: source:ols:CHEBI58596-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58596
  accessed_at: '2026-12-11T06:55:38.714925Z'
  support: context_only
  summary: Reused active native CHEBI:58596 identity. Reference chemical form is separate
    from measured protonation, reaction direction and physiological evidence.
  snapshot_sha256: ed01771afe75f410de3c08d9308e2cecad4e4de403a92e11715434b8b42e351d
- evidence_id: source-19
  kind: database
  reference: source:ols:CHEBI16189-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16189
  accessed_at: '2026-12-11T18:44:41.742850Z'
  support: context_only
  summary: Reused active native CHEBI:16189 identity. Reference chemical form is separate
    from measured protonation, reaction direction and physiological evidence.
  snapshot_sha256: abe9e3e485c59c95f4cea4e75fc8344091d966a6e5965a2ce8d6ca73fb322fe6
- evidence_id: source-20
  kind: database
  reference: source:ols4:CHEBI-17632-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:25.995291Z'
  support: context_only
  summary: Reused active native CHEBI:17632 identity. Reference chemical form is separate
    from measured protonation, reaction direction and physiological evidence.
  snapshot_sha256: c95e89368f43bacc14a4b3d503bba7e0f0aa2d6a5cbbf12852f015a310bf7ca3
- evidence_id: source-21
  kind: database
  reference: source:ols4:CHEBI-16301-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:24.219056Z'
  support: context_only
  summary: Reused active native CHEBI:16301 identity. Reference chemical form is separate
    from measured protonation, reaction direction and physiological evidence.
  snapshot_sha256: 3cc7ffe6a1ff81afc8976e6f306cf49f6cf9a01d5577242a6465d8f35bd9b320
- evidence_id: source-22
  kind: database
  reference: source:ols4:CHEBI-16480-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16480
  accessed_at: '2026-12-11T04:14:05Z'
  support: context_only
  summary: Reused active native CHEBI:16480 identity. Reference chemical form is separate
    from measured protonation, reaction direction and physiological evidence.
  snapshot_sha256: 66e5c16b3913b158c4491b614b440c49515ef0f18c46b3a8d51570ebe4628493
- evidence_id: source-23
  kind: database
  reference: source:ols4:CHEBI-17997-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17997
  accessed_at: '2026-12-11T04:12:42Z'
  support: context_only
  summary: Reused active native CHEBI:17997 identity. Reference chemical form is separate
    from measured protonation, reaction direction and physiological evidence.
  snapshot_sha256: 304f204398920b4b6bdc0a5acf2005e27101c2061d35dedb700321b69743ea6a
- evidence_id: source-24
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379
  accessed_at: '2026-12-11T13:02:13.205165Z'
  support: context_only
  summary: Reused active native CHEBI:15379 identity. Reference chemical form is separate
    from measured protonation, reaction direction and physiological evidence.
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
assessments:
- assessment_id: mcr-reverse-reaction
  area: graph
  topic: 'Edges 0–4: MCR-dependent methane functionalization'
  outcome: supported
  summary: Scheller supplementary time courses, pressure and temperature dependence,
    NMR assignments and enzyme-state measurements support purified M. marburgensis
    MCR-I incorporation of methane-derived carbon into methyl-CoM at 60 C. This is
    a near-equilibrium isotope-exchange system containing methyl-CoM and thiol/disulfide
    pools. CoB regeneration is distinct from protein synthesis. Complete main assay
    recipe and raw spectra remain unassessed; no net organismal AOM or native ANME
    turnover is claimed.
  target_ids:
  - traitmech:000033
  evidence_ids:
  - source-7
- assessment_id: archaeal-pathway-inference
  area: graph
  topic: 'Edges 5–6: bounded MCR contribution to archaeal pathways'
  outcome: supported
  summary: Wegener pathway interpretation and Muller native ANME structures connect
    methane functionalization to the archaeal branches as explicit pathway inference.
    The AOM50 consortium, three structural enrichments and purified methanogen enzyme
    are distinct preparations. Muller did not follow purification with reactivated
    methane-turnover assays; tentative methyl-CoM density was omitted from the final
    model. PTM functions, radical intermediates and gas tunnels remain hypotheses.
  target_ids:
  - traitmech:000033
  evidence_ids:
  - source-3
  - source-2
  - source-7
- assessment_id: sulfate-consortium
  area: graph
  topic: 'Edges 7–11: methane and sulfate inputs, carbon and sulfide products'
  outcome: supported
  summary: Wegener measures sulfate-linked net AOM in the 50 C ANME-1/SRB enrichment
    with methane, inorganic carbon, sulfate and sulfide assays. Gross forward/backward
    radiocarbon fluxes are distinct from net turnover and fitted intracellular reversibilities.
    Carbon-isotope shift alone is not a phenotype test. Conflicting molybdate concentrations,
    high-sulfate replication and malformed method units are not adopted. Neither protein
    conservation nor co-occurrence establishes DIET sufficiency.
  target_ids:
  - traitmech:000033
  evidence_ids:
  - source-3
- assessment_id: nitrate-archaeal-route
  area: graph
  topic: 'Edges 12–16: nitrate-linked Methanoperedens branch'
  outcome: supported
  summary: Haroon supplementary composition, narGH assignment and community mass balances
    support the nitrate-linked branch, while the primary erratum supplies corrected
    carbon-dioxide and nitrite products. Nitrate-to-nitrite allocation and anammox
    nitrite consumption are inferred from community balances, not independently measured
    population fluxes. Dinitrogen is therefore not assigned as the direct archaeal
    product. Co-aggregation and unsuccessful BES inhibition are not direct electron-transfer
    or isolated MCR perturbation evidence.
  target_ids:
  - traitmech:000033
  evidence_ids:
  - source-6
  - source-1
- assessment_id: nitrite-bacterial-route
  area: graph
  topic: 'Edges 17–20: nitrite-supported bacterial methane oxidation'
  outcome: supported
  summary: Ettwig whole-cell Ooij assays couple nitrite addition to methane consumption
    and labelled dinitrogen under externally anoxic conditions. Tested nitrate and
    N2O additions were negative until nitrite was supplied; these are condition-specific
    results, not universal lineage exclusions. Small N2O signals remain explicit.
    Twente genomic material and the Ooij enrichment differ; no exact sequence identity
    or pure-culture sufficiency is inferred.
  target_ids:
  - traitmech:000033
  evidence_ids:
  - source-4
- assessment_id: oxygen-production-and-pmmo
  area: graph
  topic: 'Edges 21–28: operational oxygen formation and inferred methane oxygenation'
  outcome: supported
  summary: Nitrite-derived oxygen release and whole-cell propylene oxidation with
    isotope incorporation and acetylene sensitivity support internal oxygen production
    and pMMO involvement. The methane-to-methanol activity is an explicitly labelled
    pathway inference from genomic/proteomic and surrogate-substrate evidence, not
    purified pMMO product identification. The oxygen-producing enzyme remains unidentified;
    no invented Nod identity or NorZ sufficiency is used. Pool-trapping controls do
    not exclude every tightly coupled alternative intermediate.
  target_ids:
  - traitmech:000033
  evidence_ids:
  - source-4
- assessment_id: reference-and-stock-identity
  area: grounding
  topic: Mnv1 reference, BLZ2 structure and environmental marker boundaries
  outcome: supported
  summary: Active A0A284VQI9 is an unreviewed 567-residue, homology-level reference
    at entry 23 and sequence 1. Native UP000218615 metadata confirms Mnv1 reference
    assembly GCA_900196725.1. Vaksmaa supplies tested marker-family context, not an
    exact purified-protein assay or flux measurement. The 562-residue BLZ2 structural
    alpha differs; its historical accession is deleted, while the webpage-linked 397-residue
    environmental fragment is nonidentical. Neither candidate replaces the current
    reference or transfers structural proof to it.
  target_ids:
  - traitmech:000033
  evidence_ids:
  - source-2
  - source-5
  - source-8
  - source-9
  - source-10
  - source-11
  - source-14
- assessment_id: chemical-activity-semantics
  area: grounding
  topic: Complex, activities, reference chemicals and operational pools
  outcome: supported
  summary: Active GO:0044674 identifies the MCR complex rather than physiological
    direction. Native chemical identities are separate from evidence for reaction
    direction, acceptor use or phenotype. Inorganic carbon and sulfide remain measured
    operational pools. The nitrite-linked oxygen-forming process has no invented enzyme
    identity, and pMMO complex and oxygenation activity remain distinct. Nitric oxide
    is retained as source context without an unsupported new intermediate edge.
  target_ids:
  - traitmech:000033
  evidence_ids:
  - source-12
  - source-13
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
- assessment_id: provenance-products
  area: provenance
  topic: 24 registered objects, 36 excerpts and guarded products
  outcome: supported
  summary: Fourteen newly registered and ten reused original objects match immutable
    library records and current receipts. Short primary excerpts exclude bibliography-only
    matches. Selected supplement, erratum and Ettwig PDF pages were visually inspected;
    XML figure pixels and raw data were not. Guarded curation, both history layers,
    regeneration, rendered/search equality and exact-source QC pass. Publication remains
    pending; the scientific review is author self-review.
  target_ids:
  - traitmech:000033
  evidence_ids:
  - source-6
  - source-7
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-8
  - source-9
  - source-10
  - source-11
  - source-14
findings: []
actions: []
links:
- research/aom-causal-research-2026-12-11.md
- research/aom-causal-sources-2026-12-11.json
- history/records/anaerobic_oxidation_of_methane/2026-12-11T195249Z-codex-a29c31.yaml
limitations:
- The graph combines distinct preparations. M.marburgensis MCR isotope exchange,ANME-1/SRB
  AOM50 physiology,nitrate-linked community mass balances,BLZ2 structures,Mnv1 sequence
  reference and Ooij bacterial assays are not interchangeable.
- Scheller2010 demonstrates biochemical reverse feasibility in a near-equilibrium
  isotope-exchange system. Muller2025 does not reactivate ANME MCR for turnover; a
  tentative methyl-CoM fit was omitted from the final deposited model.
- Wegener2021 distinguishes gross and net fluxes. Fitted intracellular reversibility
  and energetic partition are not isolated enzyme rates; Results/Methods inhibitor
  concentration and replication inconsistencies are not resolved by assumption.
- Haroon2013 branch allocation follows mixed-community mass balances. The erratum
  corrects chemical products; co-aggregation and negative BES inhibition do not demonstrate
  DIET or an isolated MCR lesion.
- Ettwig2010 supports nitrite-derived oxygen formation and pMMO involvement operationally.
  NO-dismutating enzyme identity,isolated sufficiency and fully reconstituted methane-to-methanol
  chemistry remain unresolved. Negative acceptor tests are limited to the tested Ooij
  condition.
- A0A284VQI9 remains an unreviewed annotation-level reference; native proteome metadata
  and primary marker-family evidence do not establish exact experimental-stock equivalence.
  Fragment and deleted structural candidates are explicitly rejected.
- Haroon/Scheller main full Methods,separate Haroon spreadsheets,unassessed supplements,raw
  data and XML-source figure pixels remain outside the evidence claim. Selected primary
  PDF pages were visually inspected.
- Fourteen newly registered and ten reused objects are checked against immutable records
  and current receipts. Publication remains pending,not successful Drive sharing.
  Native originals remain outside tracked research prose.
- Native electron transfer,energy coupling,oxygen-producing catalyst and alternate
  lineages remain OPEN. Definition,hierarchy,canonical example,REVIEWED status and
  two inherited context references are preserved without a new full review. Two unchanged
  missing-snippet warnings remain; scientific review independence is author self-review.
tags:
- microbiology
- anaerobic-methane-oxidation
- primary-evidence
- lineage-boundaries
```
