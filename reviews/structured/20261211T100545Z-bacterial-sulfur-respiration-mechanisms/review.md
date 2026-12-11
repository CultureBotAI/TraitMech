# Bacterial sulfur respiration: native genetics and terminal reduction

- Review: 20261211T100545Z-bacterial-sulfur-respiration-mechanisms
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T09:09:53Z
- Finished UTC: 2026-12-11T10:05:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three previously graphless traits now have bounded primary-supported mechanisms: MR-1 sulfur/thiosulfate genetic physiology and a separate Salmonella PhsABC electron-transfer branch. Exact primer/CDS checks resolve a PsrA gene-name collision; family, complex, assay and organism scopes remain distinct. Product balance, direct S0 catalysis, energy yield and other pathways remain open.

## Scope And Provenance

All nodes and edges of the three added graphs, all four protein-example declarations, three canonical examples, revised discussions, source-access clarification and both history layers. Inherited definitions and overview citations remain outside comprehensive revalidation.

Selection: Three related graphless microbiology metabolism traits identified in the live curation queue, with exact target inspection before research and guarded mutation. No paid provider or agent delegation was used.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base 7899607257da82ad1f5325bb8362c001f3e577e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000124 | data/traits/metabolism/respiration_of_sulfur_compounds.yaml | maintained | respiration of sulfur compounds |
| traitmech:000125 | data/traits/metabolism/sulfur_respiration.yaml | maintained | sulfur respiration |
| traitmech:000126 | data/traits/metabolism/thiosulfate_respiration.yaml | maintained | thiosulfate respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| initial validate-strict | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial audit-graphs | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial audit-graph-protein-taxa | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial audit-predicate-domains | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial audit-snippets | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial audit-uniprot | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial ground-nodes | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial ground-predicates | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial audit-proposals | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial check-biolink-coverage | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial gen-pages | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial gen-priority-dashboard | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial gen-discussions-data | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial validate-history | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial validate-products | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| initial audit-writers | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| scope-refresh validate-strict | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| scope-refresh gen-pages | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| scope-refresh gen-priority-dashboard | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| scope-refresh gen-discussions-data | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. The first attempt failed because the private wrapper omitted CLAW_SRC; the preserved retry passed with the pinned checkout. |
| scope-refresh validate-history | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| scope-refresh validate-products | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Maintained command passed. Initial structural/source checks precede the access-wording clarification; focused regeneration and exact-source QC validate the final state. |
| qc | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Every declared public input hash matches its committed blob. |
| derived-products | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | Search entries and rendered graph scientific fields match all three records; other page changes are corpus timestamps only. |
| source-and-identity-canaries | passed | True | traitmech:000124, traitmech:000125, traitmech:000126 | All three candidates passed schema/graph/predicate/snippet/protein checks, with 22 exact excerpt matches and six unique RT-PCR primer matches. Full reference CDS translation matches Q8EA47; the unrelated namesake is excluded. |
| Burns native figure images | unavailable | False | traitmech:000124, traitmech:000125, traitmech:000126 | The four selected publisher image downloads returned 403. Main text, tables and captions were assessed; no independent pixel or raw-data verification is claimed. Supplements were not assessed, rather than established unavailable. |

## Scientific And Domain Assessments

### resp_sulfur_large_subunit contributions in all three graphs

graph: supported. Targets: traitmech:000124, traitmech:000125, traitmech:000126.

In-frame deletion and chromosomal rescue support a native locus contribution. Downstream RT-PCR and rpoA/no-RT controls reduce transcript-level polarity concerns without certifying downstream protein abundance. These are whole-cell phenotypes, not autonomous protein sufficiency or direct S0 catalysis. Historical psrA nomenclature is resolved independently.

### Parent edges 0–2 and sulfur_respiration edges 0–2

graph: supported. Targets: traitmech:000124, traitmech:000125.

Wild-type and knock-in growth/clearing on sulfur plates, with loss in PSRA1, support the organismal branch. Solid-medium 40 mM sulfur and liquid 20 mM conditions remain distinct. Clearing does not identify the soluble active-site substrate or establish a direct sulfide balance. Native image pixels were unavailable, so support is from inspected Results and captions.

### Parent edges 3–5 and thiosulfate_respiration edges 0–2

graph: supported. Targets: traitmech:000124, traitmech:000126.

Cyanolysis and direct cell counts support depletion-associated anaerobic growth with lactate or formate. Ten counts are subsamples from two independent incubations. Tetrathionate-derived thiosulfate use is donor dependent; the lactate experiment does not show the subsequent consumption seen with formate. Raw-data reproducibility and complete product balance are not certified.

### thiosulfate_respiration edges 3–4 and resp_phsabc

graph: supported. Targets: traitmech:000126.

Recombinant E. coli carrying Salmonella phsABC and distinct native EB303 assays support the terminal system. Quinone mutants identify principal MK support while retaining low DMK-only activity and substantial artificial-donor catalysis. No absolute donor exclusivity or natural E. coli phenotype is asserted; P37600 is one component reference.

### thiosulfate_respiration edges 5–8

graph: supported. Targets: traitmech:000126.

Protonophore/ionophore inhibition plus donor-oxidation, nitrate and artificial-donor controls support PMF involvement in physiological forward transfer. Residual activity, reverse reaction behavior and model-based geometry limit universal claims. HPLC monitors thiosulfate, while methylene blue measures sulfide in the Asr-deficient Salmonella background. Neither exact proton/ATP yield nor forward sulfite mass balance is inferred.

### Q8EA47/SO_4062, rejected Q8EE94/SO_2493 and P37600

grounding: supported. Targets: traitmech:000124, traitmech:000125, traitmech:000126.

All six primary RT-PCR primers match unique expected sites in AE014299.2. Complete AAN57036.1 translation equals 760 aa Q8EA47, whose current name phsA differs from the historical psrA. Its unreviewed PE3/proteome metadata are explicit; unrelated TetR regulator Q8EE94 is excluded. Reviewed P37600 is a qualified LT2 subunit reference without EB303/pAH2 sequence certification.

### Subunit family, complex, sulfur chemicals and PMF proposal

grounding: supported. Targets: traitmech:000124, traitmech:000125, traitmech:000126.

NCBIfam NF012032 identifies the subunit family rather than a complete complex. CHEBI16094 is thiosulfate; sulfur atom and S8 are not exact identities for an unspecified bulk reagent. The assay sulfide pool is not forced into one measured protonation state. PMF uses the existing local METPO:1007500 proposal with no certification of upstream acceptance or ATP synthesis.

### All 22 new excerpts, 11 selected assets, history, generated products and access clarification

provenance: supported. Targets: traitmech:000124, traitmech:000125, traitmech:000126.

Selected source/object/record hashes and pending receipts establish local durability without verified Drive publication. The Burns source is an explicitly labelled web extraction; a downloaded challenge page is excluded. Unassessed supplements are distinguished from failed image retrieval. Guarded record events, three primary history records and one coherent access-scope correction preserve attribution. The graphs remain bounded scientific mechanisms, not universal complete pathways.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/jb.06014-11; https://pmc.ncbi.nlm.nih.gov/articles/PMC3256639/ | supports | Scientific main text, Methods, Tables1–7 and captions assessed; native table identities and critical controls checked. EB303 is an asr-deficient LT2a derivative; E.coli carries heterologous phsABC. Quinone mutants support principal MK use with residual DMK-only activity. Physiological forward transfer is PMF-sensitive, artificial-donor catalysis and reverse activity are not. Internal electron paths and net energy yield remain inference/proposals; no direct ATP yield or forward sulfite mass balance. Four native figures assessed separately. Complete bibliography, raw data and supplemental material not certified. |
| source-2 | source:pmc:PMC3256639-native-main-figures; https://pmc.ncbi.nlm.nih.gov/articles/PMC3256639/ | supports | Four unchanged native main figures visually inspected against Results/Methods/captions. Figures1–2 are pathway and homology-based structural models, not measured cofactor geometry or proton stoichiometry. Figure3 supports strong protonophore inhibition with residual activity; Figure4 supports product-dependent limitation and continued sulfide formation after zinc addition. Neither establishes direct ATP yield or raw-data reproducibility. Task-created lossless ZIP of native image bytes and provenance, not a publisher archive. |
| source-3 | source:uniprot:sulfur-respiration-study-locus-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28reviewed%3Atrue+AND+gene%3AphsA+AND+organism_name%3A%22Salmonella%22%29+OR+%28reviewed%3Atrue+AND+gene%3ApsrA+AND+organism_name%3A%22Wolinella+succinogenes%22%29&amp;format=json&amp;size=500 | context_only | Native release2026_04 returned reviewed PhsA P37600 (LT2 tax99287,STM2065,entry150/sequence2,758aa,UP000001014,L32188/AAC36934.1) and PsrA P31075 (Wolinella tax273121,WS0116,entry136/sequence1,763aa,UP000000422). Sequence checksums and reference/strain scopes checked. P37600 cites Heinzinger1995 and Stoffels2012 but does not certify the EB303 stock or pAH2 insert. P31075 lacks a Dietrich2002 reference and has an alternative-initiation genome cross-reference; it remains a qualified candidate. Broad domains/families and generic GO terms do not establish exact whole-protein grounding. |
| source-4 | DOI:10.1128/AEM.00888-09; https://journals.asm.org/doi/10.1128/aem.00888-09 | supports | Selected web-reader text, not native publisher HTML/PDF. Scientific main text, Methods, Results, Discussion, Tables1–3 and figure captions assessed. Native Figures2–5 returned403; supplementalFigureS2 and other supplements/raw data unassessed. Native PMC ladder output was a challenge page and is excluded. MR-1 deletion/knock-in supports conditional whole-cell sulfur and thiosulfate phenotypes; no purified catalysis, direct sulfide balance, ATP yield or resolved extracellular cycling route. Exact original retrieval timestamps were not retained; bundle capture is local staging, not an invented download time. accessed_at records this review-time read and hash verification of the retained local extract, not its unknown original web retrieval time. |
| source-5 | source:uniprot:sulfur-respiration-mr1-reductase-search-json; https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A211586+AND+%28protein_name%3Apolysulfide+OR+protein_name%3Athiosulfate+OR+gene%3ASO_4062+OR+gene%3ASO4062%29&amp;format=json&amp;size=500 | context_only | Seven native search results inspected for the specific MR-1 sulfur-reductase locus. Q8EA47 is unreviewed SO_4062, currently phsA, entry146/sequence1,760aa,PE3,UP000008186,AAN57036.1/WP_011073774.1. Full sequence MD5 verified. This is a qualified reference candidate; primary primer-to-genome matching is separate evidence. Current entry does not cite Burns2009. Other returned sulfurtransferase, uptake and regulatory proteins are excluded; database EC/GO/PANTHER annotations do not prove exact chemistry. |
| source-6 | source:uniprot:sulfur-respiration-mr1-psra-json; https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A211586+AND+gene%3ApsrA&amp;format=json&amp;size=500 | context_only | Exact gene:psrA search returned Q8EE94/SO_2493, a213aa TetR-type fatty-acid-degradation transcriptional regulator,PE4. Native sequence/domain/name/locus metadata identify a gene-symbol collision. This entry is rejected as the sulfur-reductase example; matching the name and strain alone is insufficient. Retained solely as identity-resolution context, not evidence for sulfur reduction. |
| source-7 | source:ncbifam:NF012032-cdd-html; https://www.ncbi.nlm.nih.gov/Structure/cdd/NF012032 | context_only | Native NCBIfamNF012032/PRK15488 names thiosulfate reductase PhsA, with PSSM511074 and39 aligned rows. It is the large-subunit family candidate, not the complete PhsABC complex, a Tat signal or a generic molybdopterin-binding domain. UniProt cross-references both selected large-subunit references to this family. Model naming and alignment do not establish exact substrate specificity or catalysis; complete alignment rows were not independently re-derived. |
| source-8 | source:ncbi:AE014299-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AE014299&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native complete MR-1 genome AE014299.2 used for a bounded identity check. All six Burns2009 Table2 RT-PCR primers match uniquely, in expected orientations, within SO_4062/SO_4061/SO_4060 (currently phsABC). SO_4062 CDS AAN57036.1 and its independently translated sequence exactly equal760aa Q8EA47. This resolves the historical PsrA name and excludes TetR regulator Q8EE94/SO_2493. It is not complete genome annotation review, experimental-stock resequencing, construct reconstruction or proof of enzyme chemistry. Two ENA read timeouts preceded successful NCBI retrieval. |
| source-9 | source:ols:CHEBI16094-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16094 | context_only | Active thiosulfate dianion, O3S2 charge-2, with structure O=S(=O)([O-])[S-]. Appropriate standard input identity; no exact experimental protonation measurement is implied. |
| source-10 | source:ols4:CHEBI-26833-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_26833 | context_only | Semantic identity inspected: SQR family versus activity, S8 versus sulfur atom, or periplasmic compartment. Database descriptions do not independently establish experimental function. |
| source-11 | source:ols4:CHEBI-29385-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_29385 | context_only | Semantic identity inspected: SQR family versus activity, S8 versus sulfur atom, or periplasmic compartment. Database descriptions do not independently establish experimental function. |

## Limits And Additional Notes

- Author self-review without independent or human scientific sign-off. All three PROPOSED statuses and inherited definitions/hierarchy remain unchanged; inherited overview claims are outside comprehensive revalidation.
- MR-1 deletion and chromosomal rescue support whole-cell contributions, not isolated enzyme catalysis, direct attack on elemental sulfur, extracellular intermediate identity, a sulfide mass balance or ATP yield. Downstream transcripts do not prove unchanged downstream protein abundance.
- Elemental-sulfur plate growth/clearing is a qualitative phenotype; liquid and solid sulfur concentrations are distinct. Thiosulfate chemistry and cell counts come from separate liquid time courses.
- Burns main text, tables and captions were read through selected web extracts. Native figure downloads returned 403, and supplemental Figure S2, other supplements and raw data were not assessed. A downloaded challenge page is rejected as evidence.
- Stoffels scientific main text, Tables 1–7 and four native main figures were assessed. Homology-model cofactor positions, reverse-loop geometry, proton stoichiometry and net energy yield remain proposals. No direct forward sulfite mass balance is claimed.
- Principal menaquinol use retains low DMK-only activity; physiological forward transfer is PMF-sensitive, whereas artificial-donor catalysis and reverse activity retain substantial activity. Salmonella/heterologous E. coli findings are not automatically assigned to MR-1.
- The current MR-1 psrA namesake Q8EE94 is a regulator, not the reductase. Qualified Q8EA47/SO_4062 is unreviewed, PE3, with a native proteome and exact primer/CDS reference linkage. Reference equality is not certification of every stock or construct.
- P37600 represents one PhsA component of PhsABC, not the complete complex. NF012032 is a subunit-family identity; sequence annotation alone does not establish exact substrate chemistry.
- METPO:1007500 is an existing repository proposal for PMF. Unspecified bulk sulfur is not grounded to a sulfur atom or a certified S8 allotrope, and assay sulfide is not forced into one measured protonation state.
- Heinzinger 1995 and Dietrich 2002 remain partially assessed acquisition leads, not support for new assertions. Other sulfur/sulfate pathways, taxa, membrane carriers and energetic/product balances remain OPEN.
- All selected sources have verified local objects, native library records and pending publication receipts. This establishes local durability, not successful Drive sharing. Unknown original web retrieval timestamps remain null rather than being replaced by registration time.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T100545Z-bacterial-sulfur-respiration-mechanisms
kind: batch
repository: culturebotai/TraitMech
title: 'Bacterial sulfur respiration: native genetics and terminal reduction'
started_at: '2026-12-11T09:09:53Z'
finished_at: '2026-12-11T10:05:45Z'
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
summary: 'Three previously graphless traits now have bounded primary-supported mechanisms:
  MR-1 sulfur/thiosulfate genetic physiology and a separate Salmonella PhsABC electron-transfer
  branch. Exact primer/CDS checks resolve a PsrA gene-name collision; family, complex,
  assay and organism scopes remain distinct. Product balance, direct S0 catalysis,
  energy yield and other pathways remain open.'
source:
  git_revision: 7899607257da82ad1f5325bb8362c001f3e577e1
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
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 53fa942c6022ab323fe271501c77c5c756fd9e54f31f2bba14c7dec18d9d461c
    role: context
  - path: app/dashboard/priority.json
    sha256: 4cebe39d63c73bee334b8861566bd86b96a6ab8fbe9d9920a8c36b48ebc60430
    role: context
  - path: app/discussions/data.js
    sha256: 619534b49c286f248252c4790981fe83e40dff4c2c4d1c78e54218bac6c2a5c6
    role: context
  - path: data/traits/metabolism/respiration_of_sulfur_compounds.yaml
    sha256: 2c87b3165a0a1cfc1ebf8d2430aa73653bc6db9e6f1920031456e1396de8822d
    role: target
  - path: data/traits/metabolism/sulfur_respiration.yaml
    sha256: fb37f02eb350e88ecf2e293d0093e68957e08c6f992102efe25ac2b31c07f971
    role: target
  - path: data/traits/metabolism/thiosulfate_respiration.yaml
    sha256: 3454d671aa98b14c6767f906a93dc65537f9954534c79c926a4a128b9e3c3079
    role: target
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
  - path: history/other/sulfur-respiration-source-access-scope/2026-12-11T094850Z-codex-18483c.yaml
    sha256: 98ed9167d7333eead2a589565919c80f1b66b8c1e0dc3f9c2f91c984420ca40d
    role: context
  - path: history/records/respiration_of_sulfur_compounds/2026-12-11T094141Z-codex-474387.yaml
    sha256: ee9eb67ecfbbf87474a40a58be4b7e146bd195151144eb7cfad6685fe16bd059
    role: context
  - path: history/records/sulfur_respiration/2026-12-11T094143Z-codex-4e28e1.yaml
    sha256: 3e57cb60b5fc9b543796b73307d87de7aca318b06164e01b7b3ed2231cd19f5b
    role: context
  - path: history/records/thiosulfate_respiration/2026-12-11T094145Z-codex-e68509.yaml
    sha256: 93ea6105b59787acf5ee7abc7837ee6b14813e613ff70ac26b1e349c6fc27dab
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 536e37371b96d8cfc35eb5d43301d52983923abe6a3ff191aa23490390e682ed
    role: context
  - path: pages/traits/metabolism/respiration_of_sulfur_compounds.html
    sha256: bf71c5b0c47aeaa489247c28688325f8d8b3a8cff3e5e59341de10a81d48657b
    role: context
  - path: pages/traits/metabolism/sulfur_respiration.html
    sha256: 893bddd36c62e50c01ee16e23d227cc2988aa02bdf5425ac641a01e94ace9d7c
    role: context
  - path: pages/traits/metabolism/thiosulfate_respiration.html
    sha256: 9c2d908380549f968edfb5235c3dd6f248160f387d7f8519bbc6a5f2f91c538c
    role: context
  - path: proposals/metpo_traitmech_v3/metpo_proposal_classes_robot.tsv
    sha256: 1a1cc789782cfae195c1fc81ddaf848d06d162c7434d94cceb66838de98ab6fa
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8584a4d1c0e6668f9f85ea2790548e8efe1671087caf98c7add92d51dab13efb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: bbc3c081aa9933d8a1131610f659edd0e044b0e47232e32ff982b6918cb875ad
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 67add92f966352073bb70391ca30496e6da7d3d2b8447f34907b484f2d750d8d
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 6e7e82284b54e73b1b57b06f8e1e14c5cf30585b7035d6a75befd7ef87ef46a5
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 045d9fca3b774e0a0b51b762208cc8e0ec29c4d6d7e4a66c9f48cc74c3830953
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 85cd2ae2e5f00c2864307ba10d09950cde5c7eb0a71a6dfe38788db7022a8f96
    role: context
  - path: research/dark-sulfur-causal-sources-2026-12-11.json
    sha256: 1496b3a683150b04dc2356adb9fcdb8caf18636c0dfce5d801087a6cf3b59b1f
    role: context
  - path: research/sulfur-respiration-causal-research-2026-12-11.md
    sha256: 21d37487906dd7425c968d240d32cd2d437e7b6fab39dcc713feb9a4299659ee
    role: context
  - path: research/sulfur-respiration-causal-sources-2026-12-11.json
    sha256: aec4842e339410f2a26cabc7362bbaa145f013a1a4bcd37c0d9003ccf0c6da66
    role: context
  - path: research/sulfur_globule-causal-sources-2026-12-10.json
    sha256: 60ce630d4c0995abe09afc0f9e96c40a78d4f5431cd45e639589745963cd7f8c
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000124
  path: data/traits/metabolism/respiration_of_sulfur_compounds.yaml
  label: respiration of sulfur compounds
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
- target_id: traitmech:000125
  path: data/traits/metabolism/sulfur_respiration.yaml
  label: sulfur respiration
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
- target_id: traitmech:000126
  path: data/traits/metabolism/thiosulfate_respiration.yaml
  label: thiosulfate respiration
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: All nodes and edges of the three added graphs, all four protein-example
    declarations, three canonical examples, revised discussions, source-access clarification
    and both history layers. Inherited definitions and overview citations remain outside
    comprehensive revalidation.
  selection: Three related graphless microbiology metabolism traits identified in
    the live curation queue, with exact target inspection before research and guarded
    mutation. No paid provider or agent delegation was used.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Inherited definitions, synonyms, hierarchy, PROPOSED statuses and overview
      evidence
    reason: Preserved outside the bounded graph assessment.
  - target: Direct MR-1 catalysis, soluble sulfur intermediates, sulfur-product/ATP
      balances and other taxa or sulfur routes
    reason: Not directly resolved by the selected experiments; OPEN follow-up retained.
  - target: Burns native figures, supplements and raw data; experimental stock and
      construct resequencing
    reason: Native figure downloads failed; the other materials were not assessed.
      Reference identity is not stock certification.
checks:
- check_id: initial-validate-strict
  name: initial validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-audit-graphs
  name: initial audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-audit-graph-protein-taxa
  name: initial audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-audit-predicate-domains
  name: initial audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-audit-snippets
  name: initial audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-audit-uniprot
  name: initial audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just audit-uniprot --merge-existing --accession Q8EA47 --accession P37600
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-ground-nodes
  name: initial ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-ground-predicates
  name: initial ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-audit-proposals
  name: initial audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-check-biolink-coverage
  name: initial check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-gen-pages
  name: initial gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-gen-priority-dashboard
  name: initial gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-gen-discussions-data
  name: initial gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-validate-history
  name: initial validate-history
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-validate-products
  name: initial validate-products
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-audit-writers
  name: initial audit-writers
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: scope-refresh-validate-strict
  name: scope-refresh validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: scope-refresh-gen-pages
  name: scope-refresh gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: scope-refresh-gen-priority-dashboard
  name: scope-refresh gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: scope-refresh-gen-discussions-data
  name: scope-refresh gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state. The first attempt failed because the private wrapper omitted
    CLAW_SRC; the preserved retry passed with the pinned checkout.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: scope-refresh-validate-history
  name: scope-refresh validate-history
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: scope-refresh-validate-products
  name: scope-refresh validate-products
  status: passed
  required: true
  summary: Maintained command passed. Initial structural/source checks precede the
    access-wording clarification; focused regeneration and exact-source QC validate
    the final state.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input hash matches its committed blob.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: uv run --offline python .temp/causal-20261210/inspect_sulfur_respiration_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Search entries and rendered graph scientific fields match all three records;
    other page changes are corpus timestamps only.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: uv run --offline python .temp/causal-20261210/verify_sulfur_respiration_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-and-identity-canaries
  name: source-and-identity-canaries
  status: passed
  required: true
  summary: All three candidates passed schema/graph/predicate/snippet/protein checks,
    with 22 exact excerpt matches and six unique RT-PCR primer matches. Full reference
    CDS translation matches Q8EA47; the unrelated namesake is excluded.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  command: Private per-target check_sulfur_respiration_drafts.py plus verify_sulfur_respiration_primers.py
  exit_code: 0
  expected_exit_code: 0
- check_id: burns-native-figures
  name: Burns native figure images
  status: unavailable
  required: false
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  summary: The four selected publisher image downloads returned 403. Main text, tables
    and captions were assessed; no independent pixel or raw-data verification is claimed.
    Supplements were not assessed, rather than established unavailable.
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/jb.06014-11
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3256639/
  support: supports
  summary: Scientific main text, Methods, Tables1–7 and captions assessed; native
    table identities and critical controls checked. EB303 is an asr-deficient LT2a
    derivative; E.coli carries heterologous phsABC. Quinone mutants support principal
    MK use with residual DMK-only activity. Physiological forward transfer is PMF-sensitive,
    artificial-donor catalysis and reverse activity are not. Internal electron paths
    and net energy yield remain inference/proposals; no direct ATP yield or forward
    sulfite mass balance. Four native figures assessed separately. Complete bibliography,
    raw data and supplemental material not certified.
  snapshot_sha256: 59ad6feb09e5170fd3f9a93222c8f65b1603ad9802e0e83a2ee64e5dac1e6918
  accessed_at: '2026-12-11T09:15:55.610099Z'
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:PMC3256639-native-main-figures
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3256639/
  support: supports
  summary: Four unchanged native main figures visually inspected against Results/Methods/captions.
    Figures1–2 are pathway and homology-based structural models, not measured cofactor
    geometry or proton stoichiometry. Figure3 supports strong protonophore inhibition
    with residual activity; Figure4 supports product-dependent limitation and continued
    sulfide formation after zinc addition. Neither establishes direct ATP yield or
    raw-data reproducibility. Task-created lossless ZIP of native image bytes and
    provenance, not a publisher archive.
  snapshot_sha256: 2828c9aa1ef228f76c7a7548846d00f696c14a706c525af59bf45dd9edddfd7f
  accessed_at: '2026-12-11T09:21:20.697017Z'
- evidence_id: source-3
  kind: database
  reference: source:uniprot:sulfur-respiration-study-locus-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28reviewed%3Atrue+AND+gene%3AphsA+AND+organism_name%3A%22Salmonella%22%29+OR+%28reviewed%3Atrue+AND+gene%3ApsrA+AND+organism_name%3A%22Wolinella+succinogenes%22%29&format=json&size=500
  support: context_only
  summary: Native release2026_04 returned reviewed PhsA P37600 (LT2 tax99287,STM2065,entry150/sequence2,758aa,UP000001014,L32188/AAC36934.1)
    and PsrA P31075 (Wolinella tax273121,WS0116,entry136/sequence1,763aa,UP000000422).
    Sequence checksums and reference/strain scopes checked. P37600 cites Heinzinger1995
    and Stoffels2012 but does not certify the EB303 stock or pAH2 insert. P31075 lacks
    a Dietrich2002 reference and has an alternative-initiation genome cross-reference;
    it remains a qualified candidate. Broad domains/families and generic GO terms
    do not establish exact whole-protein grounding.
  snapshot_sha256: 37e528c69542f3409a3316e0b2d316e00afbd529d79ae12f12c1f7deaddcfc74
  accessed_at: '2026-12-11T09:18:18.082312Z'
- evidence_id: source-4
  kind: primary_source
  reference: DOI:10.1128/AEM.00888-09
  locator: https://journals.asm.org/doi/10.1128/aem.00888-09
  support: supports
  summary: Selected web-reader text, not native publisher HTML/PDF. Scientific main
    text, Methods, Results, Discussion, Tables1–3 and figure captions assessed. Native
    Figures2–5 returned403; supplementalFigureS2 and other supplements/raw data unassessed.
    Native PMC ladder output was a challenge page and is excluded. MR-1 deletion/knock-in
    supports conditional whole-cell sulfur and thiosulfate phenotypes; no purified
    catalysis, direct sulfide balance, ATP yield or resolved extracellular cycling
    route. Exact original retrieval timestamps were not retained; bundle capture is
    local staging, not an invented download time. accessed_at records this review-time
    read and hash verification of the retained local extract, not its unknown original
    web retrieval time.
  snapshot_sha256: f746dcd2b66b5ca421c96cd6d99c94a32ba12247b5c684d7bd8ead7189148443
  accessed_at: '2026-12-11T10:05:45Z'
- evidence_id: source-5
  kind: database
  reference: source:uniprot:sulfur-respiration-mr1-reductase-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A211586+AND+%28protein_name%3Apolysulfide+OR+protein_name%3Athiosulfate+OR+gene%3ASO_4062+OR+gene%3ASO4062%29&format=json&size=500
  support: context_only
  summary: Seven native search results inspected for the specific MR-1 sulfur-reductase
    locus. Q8EA47 is unreviewed SO_4062, currently phsA, entry146/sequence1,760aa,PE3,UP000008186,AAN57036.1/WP_011073774.1.
    Full sequence MD5 verified. This is a qualified reference candidate; primary primer-to-genome
    matching is separate evidence. Current entry does not cite Burns2009. Other returned
    sulfurtransferase, uptake and regulatory proteins are excluded; database EC/GO/PANTHER
    annotations do not prove exact chemistry.
  snapshot_sha256: efee984a1ce736c8f18bc48a7f20d6f694e06c102de39901e486acecf60310e0
  accessed_at: '2026-12-11T09:29:10.068290Z'
- evidence_id: source-6
  kind: database
  reference: source:uniprot:sulfur-respiration-mr1-psra-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A211586+AND+gene%3ApsrA&format=json&size=500
  support: context_only
  summary: Exact gene:psrA search returned Q8EE94/SO_2493, a213aa TetR-type fatty-acid-degradation
    transcriptional regulator,PE4. Native sequence/domain/name/locus metadata identify
    a gene-symbol collision. This entry is rejected as the sulfur-reductase example;
    matching the name and strain alone is insufficient. Retained solely as identity-resolution
    context, not evidence for sulfur reduction.
  snapshot_sha256: ee194bc651ae8f9af86fc26b30a64c62fcab760d00a072b86222f8ab1c6625d0
  accessed_at: '2026-12-11T09:27:56.741403Z'
- evidence_id: source-7
  kind: database
  reference: source:ncbifam:NF012032-cdd-html
  locator: https://www.ncbi.nlm.nih.gov/Structure/cdd/NF012032
  support: context_only
  summary: Native NCBIfamNF012032/PRK15488 names thiosulfate reductase PhsA, with
    PSSM511074 and39 aligned rows. It is the large-subunit family candidate, not the
    complete PhsABC complex, a Tat signal or a generic molybdopterin-binding domain.
    UniProt cross-references both selected large-subunit references to this family.
    Model naming and alignment do not establish exact substrate specificity or catalysis;
    complete alignment rows were not independently re-derived.
  snapshot_sha256: 0e9f37fdd0bbb3e96e5c7e299b3f9af3463df918f4c519147e161388e84869d9
  accessed_at: '2026-12-11T09:33:05.253641Z'
- evidence_id: source-8
  kind: database
  reference: source:ncbi:AE014299-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AE014299&rettype=gbwithparts&retmode=text
  support: context_only
  summary: Native complete MR-1 genome AE014299.2 used for a bounded identity check.
    All six Burns2009 Table2 RT-PCR primers match uniquely, in expected orientations,
    within SO_4062/SO_4061/SO_4060 (currently phsABC). SO_4062 CDS AAN57036.1 and
    its independently translated sequence exactly equal760aa Q8EA47. This resolves
    the historical PsrA name and excludes TetR regulator Q8EE94/SO_2493. It is not
    complete genome annotation review, experimental-stock resequencing, construct
    reconstruction or proof of enzyme chemistry. Two ENA read timeouts preceded successful
    NCBI retrieval.
  snapshot_sha256: 24867620ed19ec41ecc65c2cadc102116af035f94a76adbfe54b61bba78fb308
  accessed_at: '2026-12-11T09:35:41.414991Z'
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI16094-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16094
  support: context_only
  summary: Active thiosulfate dianion, O3S2 charge-2, with structure O=S(=O)([O-])[S-].
    Appropriate standard input identity; no exact experimental protonation measurement
    is implied.
  snapshot_sha256: 583321c58bdb6c4664de3739874cb2af94c5421cdba122eaa23ef0415c7f0502
  accessed_at: '2026-12-11T07:56:36.585438Z'
- evidence_id: source-10
  kind: database
  reference: source:ols4:CHEBI-26833-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_26833
  support: context_only
  summary: 'Semantic identity inspected: SQR family versus activity, S8 versus sulfur
    atom, or periplasmic compartment. Database descriptions do not independently establish
    experimental function.'
  snapshot_sha256: 777cfeb9ebab10f6327b708614584b10dee72062f509c0e577601bfb3e3d0db2
  accessed_at: '2026-12-10T16:03:09Z'
- evidence_id: source-11
  kind: database
  reference: source:ols4:CHEBI-29385-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_29385
  support: context_only
  summary: 'Semantic identity inspected: SQR family versus activity, S8 versus sulfur
    atom, or periplasmic compartment. Database descriptions do not independently establish
    experimental function.'
  snapshot_sha256: 74555fb204449402227ae11233d8a033c5d7f3144155bb72ba3563ce9c95f800
  accessed_at: '2026-12-10T16:03:22Z'
assessments:
- assessment_id: mr1-genetic-contribution
  area: graph
  topic: resp_sulfur_large_subunit contributions in all three graphs
  outcome: supported
  summary: In-frame deletion and chromosomal rescue support a native locus contribution.
    Downstream RT-PCR and rpoA/no-RT controls reduce transcript-level polarity concerns
    without certifying downstream protein abundance. These are whole-cell phenotypes,
    not autonomous protein sufficiency or direct S0 catalysis. Historical psrA nomenclature
    is resolved independently.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  evidence_ids:
  - source-4
  - source-8
  - source-5
- assessment_id: elemental-sulfur-phenotype
  area: graph
  topic: Parent edges 0–2 and sulfur_respiration edges 0–2
  outcome: supported
  summary: Wild-type and knock-in growth/clearing on sulfur plates, with loss in PSRA1,
    support the organismal branch. Solid-medium 40 mM sulfur and liquid 20 mM conditions
    remain distinct. Clearing does not identify the soluble active-site substrate
    or establish a direct sulfide balance. Native image pixels were unavailable, so
    support is from inspected Results and captions.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  evidence_ids:
  - source-4
- assessment_id: thiosulfate-native-physiology
  area: graph
  topic: Parent edges 3–5 and thiosulfate_respiration edges 0–2
  outcome: supported
  summary: Cyanolysis and direct cell counts support depletion-associated anaerobic
    growth with lactate or formate. Ten counts are subsamples from two independent
    incubations. Tetrathionate-derived thiosulfate use is donor dependent; the lactate
    experiment does not show the subsequent consumption seen with formate. Raw-data
    reproducibility and complete product balance are not certified.
  target_ids:
  - traitmech:000124
  - traitmech:000126
  evidence_ids:
  - source-4
- assessment_id: phsabc-donor-dependence
  area: graph
  topic: thiosulfate_respiration edges 3–4 and resp_phsabc
  outcome: supported
  summary: Recombinant E. coli carrying Salmonella phsABC and distinct native EB303
    assays support the terminal system. Quinone mutants identify principal MK support
    while retaining low DMK-only activity and substantial artificial-donor catalysis.
    No absolute donor exclusivity or natural E. coli phenotype is asserted; P37600
    is one component reference.
  target_ids:
  - traitmech:000126
  evidence_ids:
  - source-1
  - source-3
- assessment_id: pmf-and-products
  area: graph
  topic: thiosulfate_respiration edges 5–8
  outcome: supported
  summary: Protonophore/ionophore inhibition plus donor-oxidation, nitrate and artificial-donor
    controls support PMF involvement in physiological forward transfer. Residual activity,
    reverse reaction behavior and model-based geometry limit universal claims. HPLC
    monitors thiosulfate, while methylene blue measures sulfide in the Asr-deficient
    Salmonella background. Neither exact proton/ATP yield nor forward sulfite mass
    balance is inferred.
  target_ids:
  - traitmech:000126
  evidence_ids:
  - source-1
  - source-2
- assessment_id: protein-identity
  area: grounding
  topic: Q8EA47/SO_4062, rejected Q8EE94/SO_2493 and P37600
  outcome: supported
  summary: All six primary RT-PCR primers match unique expected sites in AE014299.2.
    Complete AAN57036.1 translation equals 760 aa Q8EA47, whose current name phsA
    differs from the historical psrA. Its unreviewed PE3/proteome metadata are explicit;
    unrelated TetR regulator Q8EE94 is excluded. Reviewed P37600 is a qualified LT2
    subunit reference without EB303/pAH2 sequence certification.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  evidence_ids:
  - source-4
  - source-8
  - source-5
  - source-6
  - source-3
- assessment_id: semantic-identity
  area: grounding
  topic: Subunit family, complex, sulfur chemicals and PMF proposal
  outcome: supported
  summary: NCBIfam NF012032 identifies the subunit family rather than a complete complex.
    CHEBI16094 is thiosulfate; sulfur atom and S8 are not exact identities for an
    unspecified bulk reagent. The assay sulfide pool is not forced into one measured
    protonation state. PMF uses the existing local METPO:1007500 proposal with no
    certification of upstream acceptance or ATP synthesis.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  evidence_ids:
  - source-7
  - source-9
  - source-10
  - source-11
- assessment_id: provenance-and-scope
  area: provenance
  topic: All 22 new excerpts, 11 selected assets, history, generated products and
    access clarification
  outcome: supported
  summary: Selected source/object/record hashes and pending receipts establish local
    durability without verified Drive publication. The Burns source is an explicitly
    labelled web extraction; a downloaded challenge page is excluded. Unassessed supplements
    are distinguished from failed image retrieval. Guarded record events, three primary
    history records and one coherent access-scope correction preserve attribution.
    The graphs remain bounded scientific mechanisms, not universal complete pathways.
  target_ids:
  - traitmech:000124
  - traitmech:000125
  - traitmech:000126
  evidence_ids:
  - source-4
  - source-1
  - source-8
findings: []
actions: []
links:
- research/sulfur-respiration-causal-research-2026-12-11.md
- research/sulfur-respiration-causal-sources-2026-12-11.json
- history/records/respiration_of_sulfur_compounds/2026-12-11T094141Z-codex-474387.yaml
- history/records/sulfur_respiration/2026-12-11T094143Z-codex-4e28e1.yaml
- history/records/thiosulfate_respiration/2026-12-11T094145Z-codex-e68509.yaml
- history/other/sulfur-respiration-source-access-scope/2026-12-11T094850Z-codex-18483c.yaml
limitations:
- Author self-review without independent or human scientific sign-off. All three PROPOSED
  statuses and inherited definitions/hierarchy remain unchanged; inherited overview
  claims are outside comprehensive revalidation.
- MR-1 deletion and chromosomal rescue support whole-cell contributions, not isolated
  enzyme catalysis, direct attack on elemental sulfur, extracellular intermediate
  identity, a sulfide mass balance or ATP yield. Downstream transcripts do not prove
  unchanged downstream protein abundance.
- Elemental-sulfur plate growth/clearing is a qualitative phenotype; liquid and solid
  sulfur concentrations are distinct. Thiosulfate chemistry and cell counts come from
  separate liquid time courses.
- Burns main text, tables and captions were read through selected web extracts. Native
  figure downloads returned 403, and supplemental Figure S2, other supplements and
  raw data were not assessed. A downloaded challenge page is rejected as evidence.
- Stoffels scientific main text, Tables 1–7 and four native main figures were assessed.
  Homology-model cofactor positions, reverse-loop geometry, proton stoichiometry and
  net energy yield remain proposals. No direct forward sulfite mass balance is claimed.
- Principal menaquinol use retains low DMK-only activity; physiological forward transfer
  is PMF-sensitive, whereas artificial-donor catalysis and reverse activity retain
  substantial activity. Salmonella/heterologous E. coli findings are not automatically
  assigned to MR-1.
- The current MR-1 psrA namesake Q8EE94 is a regulator, not the reductase. Qualified
  Q8EA47/SO_4062 is unreviewed, PE3, with a native proteome and exact primer/CDS reference
  linkage. Reference equality is not certification of every stock or construct.
- P37600 represents one PhsA component of PhsABC, not the complete complex. NF012032
  is a subunit-family identity; sequence annotation alone does not establish exact
  substrate chemistry.
- METPO:1007500 is an existing repository proposal for PMF. Unspecified bulk sulfur
  is not grounded to a sulfur atom or a certified S8 allotrope, and assay sulfide
  is not forced into one measured protonation state.
- Heinzinger 1995 and Dietrich 2002 remain partially assessed acquisition leads, not
  support for new assertions. Other sulfur/sulfate pathways, taxa, membrane carriers
  and energetic/product balances remain OPEN.
- All selected sources have verified local objects, native library records and pending
  publication receipts. This establishes local durability, not successful Drive sharing.
  Unknown original web retrieval timestamps remain null rather than being replaced
  by registration time.
tags:
- microbiology
- sulfur-respiration
- thiosulfate
- psra
- phsabc
- causal-graphs
- primary-evidence
```
