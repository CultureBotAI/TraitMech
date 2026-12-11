# Iodate respiration: native genetic necessity and whole-cell chemistry

- Review: 20261211T151908Z-iodate-genetic-necessity-whole-cell-chemistry
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T13:57:44Z
- Finished UTC: 2026-12-11T15:19:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

IR-12 native deletion/complementation and culture chemistry support a bounded respiratory iodate graph. SCT protein association is distinguished from genetic necessity. Exact chemical identities, complete study CDS comparisons and a reference-proteome link resolve entity context; proposed intermediate chemistry and full native electron delivery remain unresolved.

## Scope And Provenance

One graph with six nodes, seven edges and two reviewed protein references; corrected evidence notes, an added canonical example, historical clarification, an OPEN gap, history and affected generated products.

Selection: One existing microbiology respiration sketch selected after selenate. Native IR-12 main genetic/physiological evidence and three figures, SCT biochemical and original physiological evidence, selected2026 physiological boundary evidence and native protein/sequence/ontology records were assessed. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d068e379c6b7cc5ad161e4eaf5689664a6043554.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000203 | data/traits/metabolism/iodate_respiration.yaml | maintained | iodate respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000203 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000203 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000203 | Every declared public input matches its committed blob. |
| derived-products | passed | True | traitmech:000203 | Rendered scientific fields and search entry equal the curated record; other changed pages are timestamp-only. |
| source-identity-canary | passed | True | traitmech:000203 | Final private canary has no schema, graph, predicate, snippet or grounding findings. Nine excerpts, eight complete native study CDS translations and two eligible reviewed protein examples were checked. The initial IR-12 checker assumed a strain qualifier; that failed attempt was preserved and the checker corrected to the actual publication/BioProject linkage. |

## Scientific And Domain Assessments

### Edges0,3,4,5: measured inputs and donor/acceptor roles

graph: supported. Targets: traitmech:000203.

IR-12 acetate/iodate consumption accompanies growth and ion-chromatographic product formation. Acetate supplies both reducing equivalents and biomass carbon; the acetate-free control retains inoculum-associated micromolar reduction. The corrected carbon balance uses optical-density/dry-weight and biomass-carbon assumptions. Neither substrate-role edges nor molybdate depletion/rescue identify an upstream protein contact or cofactor-loading mechanism.

### Edge1: growth and phenotype context

graph: supported. Targets: traitmech:000203.

Anaerobic growth with iodate and the chemical/control measurements support the represented respiratory phenotype. The2007 SCT study independently supports organismal occurrence, with background-corrected extract activity and periplasmic fractionation, but its original culture differs from the later adapted SCT preparation. No direct ATP or proton-translocation stoichiometry is inferred.

### Edge2: conditional IR-12 IdrA necessity

graph: supported. Targets: traitmech:000203.

The in-frame idrA deletion abolishes iodate-supported growth; low-copy complementation restores growth below wild type, while the empty-vector control remains negative. Figure2B reports n8 and SD bars. Oxic growth is reported unimpaired. Main Methods and native plots support conditional native necessity; inaccessible construction/primer supplements prevent an independent construct-level check. No isolated-subunit sufficiency or universal necessity is asserted. The inherited SCT necessity overclaim was corrected.

### Edge6: overall iodide formation versus proposed intermediates

graph: supported. Targets: traitmech:000203.

Iodide is measured as the overall culture product. The graph does not infer that isolated IdrA directly produces iodide. Proposed hypoiodous-acid chemistry differs between the SCT and IR-12 models. SCT peroxide measurements used duplicate experiments with range bars, without assigning its enzymatic source or proving IdrP1/P2 detoxification. Cld-like oxygen production and native upstream electron delivery remain hypotheses.

### Node5: reviewed examples and complete native sequence links

grounding: supported. Targets: traitmech:000203.

All eight SCT/IR-12 reviewed PE1 references match their complete native genome CDS translations and MD5s. Only the two IdrA references are graph examples. SCT has an explicit strain qualifier; the IR-12 contig lacks one but directly cites the study and BioProject, and the reference proteome independently identifies IR12. Historical aio/ccp annotations do not establish function. Full engineered-stock identity, all observed peptides, exhaustive printed Figure3 sequence identity and individual B/P1/P2 necessity remain unverified.

### Nodes1-5: chemical/process identity and broader protein family

grounding: supported. Targets: traitmech:000203.

Active CHEBI29226 iodate, CHEBI16382 iodide and CHEBI30089 acetate identify the measured chemicals. GO0009061 remains a general anaerobic-respiration identity with explicit assay context, not an exact iodate enzyme activity. Active molybdate metadata supplies depletion/rescue context. IPR014066 and IPR014067 encompass Aio/Idr families; IPR014066 is retracted as an exact IdrA identity. The exact-label GO search is bounded, not proof of exhaustive ontology absence.

### Scope: reduction and gene association do not universally establish respiration

graph: supported. Targets: traitmech:000203.

SCT active-band comigration, partial peptide coverage and induction support biochemical association, not a purified stoichiometric complex or each component necessity. The2026 study reports no iodate-enhanced MR-1 growth, but increased total cellular protein in two marine strains at lower iodate concentrations. Strain, medium and concentration matter. Selected physiological Results and captions were assessed without figure pixels or detailed transcriptomic/mutant Results; no additional gene-causal steps are inferred.

### Twenty verified sources, guarded history and exact generated products

provenance: supported. Targets: traitmech:000203.

Seventeen selected native source imports and three reused ontology/family objects retain exact original hashes and pending local receipts. Four original publications are distinguished from source databases. The native-assets ZIP is task-created packaging of three main images and a manifest, not a publisher supplement archive; failed supplementary responses are excluded. Local import is not verified Drive publication. Guarded curation/history and generated products passed checks at the declared source revision.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/1462-2920.14988; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2F1462-2920.14988 | supports | Native 17-page Wiley PDF identity checked. Main text pages1-14, Figures1-6 and Tables1-5 assessed; rendered pages3,4,5,6,7,9,11 viewed. Gel-associated protein detection, expression and peroxide measurements are distinguished from proposed complete-chain chemistry. Figure5 uses duplicates and range bars. Supporting information, exhaustive printed-sequence comparison, raw data and complete bibliography are outside the assessment. |
| source-2 | doi:10.1038/s41396-021-01034-5; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8692401/fullTextXML | supports | Native Europe PMC JATS with verified DOI/PMID/PMC and CC-BY4.0 license. Culture/genetic/analytical Methods, respiratory and genetic Results, mechanism Discussion and Figure1-3 captions assessed; separately retained native Figures1-3 viewed. The low-copy idrA complement restores growth below wild-type level. Whole-cell iodide formation is distinct from proposed isolated-enzyme intermediates. Genomic/ecological discovery is context, not a complete assessment of Figures4-6 or metagenomic data. |
| source-3 | doi:10.1128/aem.00241-07; https://pmc.ncbi.nlm.nih.gov/articles/PMC2074906/ | supports | Native PMC HTML identity checked. Main Methods, Results, Tables1/2 and Discussion read. Original SCT culture physiology, enzyme-free assay correction and periplasmic fractionation with catalase control assessed. Figure captions read but native pixels not viewed; representative duplicate experiments differ from plotted culture means. No identified Idr sequence or clean genetic necessity is established by this 2007 paper. |
| source-4 | doi:10.1002/mlf2.70096; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13501091/fullTextXML | supports | Native CC-BY4.0 Europe PMC JATS publication identity checked. Main Methods, respiratory/competition/marine-strain Results, Discussion and Figure1-3 captions assessed; no figure-pixel, supplementary or raw-data assessment. MR-1 shows no iodate-enhanced growth versus no-acceptor controls under the tested conditions, whereas two marine strains show increased total cellular protein at 0.25/0.50 mM iodate. This is a taxon/condition boundary, not a universal Shewanella exclusion or a new causal pathway. Reported biological replication is distinct from pooled transcriptome samples. |
| source-5 | source:uniprot:iodate-sct-denitromonas-idr-reference-json; https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3ADenitromonas+OR+organism_id%3A412955%29+AND+%28gene%3AidrA+OR+gene%3AidrB+OR+gene%3AidrP1+OR+gene%3AidrP2+OR+protein_name%3Aiodate%29&amp;format=json&amp;size=500 | context_only | Eight current reviewed PE1 Idr entries checked for taxon, entry/sequence versions, MD5, study citation and native CDS links. Complete deposited CDS translations match all eight sequences. Only IdrA examples are selected for the graph. Review status and homology annotation do not establish every subunit function; native signal/chain annotations do not certify experimental processing or full peptide coverage. |
| source-6 | source:ncbi:BDJA01000015-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=BDJA01000015&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native SCT contig explicitly identifies strain SCT and taxon412955. Complete table11 CDS translations of PSCT_04482-04485 match current IdrP2/P1/B/A references. Historical ccp/aio annotations are distinct from primary iodate functional evidence. No complete experimental-stock or printed Figure3 sequence comparison is claimed. |
| source-7 | source:ncbi:JAEKFT010000003-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=JAEKFT010000003&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native species-level contig directly cites PMID34215855 and the paper BioProject PRJNA683738. Complete table11 CDSs I8J34_03775/03780/03785/03790 match current IdrA/B/P1/P2 references. No strain qualifier occurs in this contig; the paper/BioProject and separate proteome provide the IR-12 linkage. Full engineered constructs are not certified. |
| source-8 | source:uniprot:UP000694660-proteome-json; https://rest.uniprot.org/proteomes/UP000694660.json | context_only | Native reference proteome identifies Denitromonas iodatirespirans taxon2795389, strain ATCC TSD-242 / DSM113304 / IR12, BioSample SAMN17036199, WGS JAEKFT010000000 and assembly GCA_018524365.1, with direct PMID34215855 citation. This is a strain-linked reference, not a sequenced experimental mutant stock. |
| source-9 | source:ols:iodate-search-json; https://www.ebi.ac.uk/ols4/api/search?q=iodate&amp;ontology=chebi&amp;exact=true&amp;rows=20 | context_only | Native exact-label OLS search identifies iodate CHEBI29226; the full term is independently checked. Search identity is not physiological evidence. |
| source-10 | source:ols:iodide-search-json; https://www.ebi.ac.uk/ols4/api/search?q=iodide&amp;ontology=chebi&amp;exact=true&amp;rows=20 | context_only | Native exact-label OLS search identifies iodide CHEBI16382; the full term is independently checked. |
| source-11 | source:ols:molybdate-search-json; https://www.ebi.ac.uk/ols4/api/search?q=molybdate&amp;ontology=chebi&amp;exact=true&amp;rows=20 | context_only | Native exact-label OLS search identifies molybdate CHEBI36264, retained for interpreting the culture dependency experiment. |
| source-12 | source:ols:iodate-reductase-search-json; https://www.ebi.ac.uk/ols4/api/search?q=iodate+reductase+activity&amp;ontology=go&amp;exact=true&amp;rows=20 | context_only | The exact-label OLS GO search for iodate reductase activity returned zero results. This bounded query is not an exhaustive ontology absence finding and does not justify assigning arsenite-oxidase activity to IdrA. |
| source-13 | source:ols:CHEBI29226-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29226 | context_only | Active native iodate identity: IO3, charge minus one. Chemical substrate identity is distinct from the electron-acceptor role. |
| source-14 | source:ols:CHEBI16382-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16382 | context_only | Active native iodide identity: I, charge minus one. The graph represents a measured whole-cell product, not an immediate purified-IdrA product. |
| source-15 | source:ols:CHEBI36264-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A36264 | context_only | Active native molybdate identity: MoO4, charge minus two. Physiological molybdenum dependency does not establish uptake, cofactor assembly or a stoichiometric reaction input. |
| source-16 | source:ols:GO0009061-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009061 | context_only | Active native biological process anaerobic respiration. The graph retains this general process identity with explicit iodate-culture context; it does not label this GO class as an exact iodate-specific activity. |
| source-17 | source:pmc:PMC8692401-native-main-supplement-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC8692401/ | supports | Three unchanged native main figures from the DOI-validated PMC article were visually assessed: culture chemistry/molybdate rescue, idrA deletion/complementation and a proposed reaction model. The complemented curve is below wild type. Figures4-6 and raw data are outside this visual assessment. Direct supplementary downloads were CAPTCHA HTML; the EPMC archive timed out, publisher CDN requests failed and OA-package discovery returned404. No supplementary files are included in this task-created ZIP. |
| source-18 | source:ols:CHEBI30089-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089 | context_only | Active acetate identity, C2H3O2 and charge minus one; chemical identity is distinct from assay-specific ionic speciation. |
| source-19 | source:interpro:IPR014066-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR014066/ | context_only | Native alpha-subunit family includes both AioA and IdrA and is broader than a specifically named iodate-reductase catalytic subunit. |
| source-20 | source:interpro:IPR014067-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR014067/ | context_only | Native beta-subunit family includes both AioB and IdrB; family association does not establish iodate-specific chemistry or individual subunit necessity. |

## Limits And Additional Notes

- The graph represents IR-12 whole-cell chemistry and conditional IdrA genetic necessity. It does not establish isolated IdrA sufficiency, its immediate product or a universal iodate-respiration mechanism.
- The low-copy complemented growth curve remains below wild type. Acetate-free cultures retain inoculum-associated reduction. The corrected carbon balance depends on biomass conversion assumptions rather than direct biomass-carbon measurement.
- SCT activity-band association, partial peptide coverage and induction do not establish a purified stoichiometric IdrABP1P2 complex or individual subunit necessity. Historical aio/ccp annotations are not functional evidence.
- Peroxide production was measured in duplicate SCT experiments with range bars. Its enzymatic source, IdrP1/P2 detoxification, hypoiodous-acid intermediates, Cld-like oxygen production, native electron delivery and direct ATP/proton yield remain unresolved.
- Main IR-12 Methods and Figures1-3 were assessed. Supplementary Methods and TablesS1/S2 could not be retrieved through the attempted PMC, Europe PMC, publisher and OA-package routes; engineered construction and primers were not independently checked. Invalid HTML and failed downloads are excluded from selected source objects.
- Native SCT2020 main text, Figures1-6 and Tables1-5 were assessed, but supporting information and exhaustive printed-sequence comparison were not. SCT2007 main text, tables and captions were assessed without figure pixels. Original and later adapted SCT culture conditions differ.
- The2026 boundary study was assessed for native publication identity, Abstract, main Methods, selected physiological Results, Discussion and Figure1-3 captions. Its figure pixels, supplements, raw data and detailed transcriptomic/mutant Results were not assessed. MR-1 growth results cannot be generalized to marine strains with iodate-associated cellular-protein increases.
- All eight checked complete native CDS translations match current reviewed reference sequences. These links do not certify full engineered stocks, complete experimentally observed peptide coverage or individual IdrB/P1/P2 necessity. The IR-12 contig lacks a strain qualifier and is linked through the publication, BioProject and independently verified reference proteome.
- The exact-label GO search is bounded and does not prove the absence of every suitable ontology term. Broad protein families remain contextual rather than exact protein groundings.
- Library import and pending receipt status do not certify Drive publication. Definition, hierarchy, PROPOSED mapping status and other inherited organismal occurrence evidence remain outside comprehensive revalidation. This is author self-assessment, without independent or human scientific approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T151908Z-iodate-genetic-necessity-whole-cell-chemistry
kind: record
repository: culturebotai/TraitMech
title: 'Iodate respiration: native genetic necessity and whole-cell chemistry'
started_at: '2026-12-11T13:57:44Z'
finished_at: '2026-12-11T15:19:08Z'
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
summary: IR-12 native deletion/complementation and culture chemistry support a bounded
  respiratory iodate graph. SCT protein association is distinguished from genetic
  necessity. Exact chemical identities, complete study CDS comparisons and a reference-proteome
  link resolve entity context; proposed intermediate chemistry and full native electron
  delivery remain unresolved.
source:
  git_revision: d068e379c6b7cc5ad161e4eaf5689664a6043554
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
    sha256: 929905cc799f4298aa4c56d50d60d817d67737cfaa90991925bce2de5ba9985d
    role: context
  - path: app/dashboard/priority.json
    sha256: 9d7c7c87156830abdfa501be8d398f6c0252505f119a514a7a6329507c01a5ac
    role: context
  - path: app/discussions/data.js
    sha256: 7d107d78f64dd6af4ee9d5fa027f1409fd1dfd6b14f37767aeb3849f349182b6
    role: context
  - path: data/traits/metabolism/iodate_respiration.yaml
    sha256: 3907df36d80e7283255e65e0f0c816d2a23f8a78a89abfdeccacdfe8f6e2bb81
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
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: history/records/iodate_respiration/2026-12-11T145826Z-codex-da9953.yaml
    sha256: f51b01a6a55fcaac0073f74f2e8c097609b1d143611716f4ec1e0a8d8b2b6e3e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 7db2638e836233c522930b698136947ab94c29cc7b61877e3dae63acb86cfd99
    role: context
  - path: pages/traits/metabolism/iodate_respiration.html
    sha256: d22b32cdfe3bbec74ba1d45bd0367aa25789aed995e661c290e3507b37a1dea6
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8584a4d1c0e6668f9f85ea2790548e8efe1671087caf98c7add92d51dab13efb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 45c59e0ebbb4be5781d2a9ab4cf70610f725ab3e37a132389a36033016962cd1
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 02e5af199efb15fa035728acabe7588964359fdddd581366269b41de1de8bf16
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 7020194cece2e2c5c70d7ddd296697fc9dfcb9ffeff82fdde38cd22f460b4e5a
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 045d9fca3b774e0a0b51b762208cc8e0ec29c4d6d7e4a66c9f48cc74c3830953
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f7c4baff620b6a47f9268ff6652f4af4c5cf1c12b8301af501f68318c4f5410e
    role: context
  - path: research/iodate-causal-research-2026-12-11.md
    sha256: cea88dc80e2d5477a77e07c6fb874273453807bcaa52cf80639277bb2e4a94fc
    role: context
  - path: research/iodate-causal-sources-2026-12-11.json
    sha256: 2e68d166faf7048a6976107a8b73eb7f69880290b144cefb7c0ff6d604fa5800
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
- target_id: traitmech:000203
  path: data/traits/metabolism/iodate_respiration.yaml
  label: iodate respiration
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: One graph with six nodes, seven edges and two reviewed protein references;
    corrected evidence notes, an added canonical example, historical clarification,
    an OPEN gap, history and affected generated products.
  selection: One existing microbiology respiration sketch selected after selenate.
    Native IR-12 main genetic/physiological evidence and three figures, SCT biochemical
    and original physiological evidence, selected2026 physiological boundary evidence
    and native protein/sequence/ontology records were assessed. No paid research or
    delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000203
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Inherited definition, hierarchy, PROPOSED status and other organismal
      occurrence evidence
    reason: Preserved outside comprehensive revalidation.
  - target: Native electron delivery, individual IdrB/P1/P2 necessity, isolated IdrA
      product and sufficiency, hypoiodous-acid/Cld chemistry and directly measured
      ATP/proton yield
    reason: Not established by the selected experiments; an OPEN discussion remains.
  - target: Unavailable supplements, full engineered stocks/constructs, raw datasets,
      exhaustive printed protein/peptide comparison, image integrity and complete
      bibliographies
    reason: Unavailable or outside the bounded assessed evidence scope.
  - target: Wang2026 figure pixels, supplements and detailed transcriptomic/mutant
      Results; Amachi2007 figure pixels
    reason: The selected textual and caption assessment does not certify these uninspected
      materials.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just audit-uniprot --merge-existing --accession A0A391NTR7 --accession
    P0DV66
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000203
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000203
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input matches its committed blob.
  target_ids:
  - traitmech:000203
  command: uv run --offline python .temp/causal-20261210/inspect_iodate_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and search entry equal the curated record; other
    changed pages are timestamp-only.
  target_ids:
  - traitmech:000203
  command: uv run --offline python .temp/causal-20261210/verify_iodate_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-identity-canary
  name: source-identity-canary
  status: passed
  required: true
  summary: Final private canary has no schema, graph, predicate, snippet or grounding
    findings. Nine excerpts, eight complete native study CDS translations and two
    eligible reviewed protein examples were checked. The initial IR-12 checker assumed
    a strain qualifier; that failed attempt was preserved and the checker corrected
    to the actual publication/BioProject linkage.
  target_ids:
  - traitmech:000203
  command: uv run --offline python .temp/causal-20261210/check_iodate_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/1462-2920.14988
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2F1462-2920.14988
  accessed_at: '2026-12-11T14:25:46.535563Z'
  support: supports
  summary: Native 17-page Wiley PDF identity checked. Main text pages1-14, Figures1-6
    and Tables1-5 assessed; rendered pages3,4,5,6,7,9,11 viewed. Gel-associated protein
    detection, expression and peroxide measurements are distinguished from proposed
    complete-chain chemistry. Figure5 uses duplicates and range bars. Supporting information,
    exhaustive printed-sequence comparison, raw data and complete bibliography are
    outside the assessment.
  snapshot_sha256: f613b75282bd483c3940a7d0f1611ee1941e127a563bd369863ab40fe7c2b9c8
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41396-021-01034-5
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8692401/fullTextXML
  accessed_at: '2026-12-11T14:26:08.178103Z'
  support: supports
  summary: Native Europe PMC JATS with verified DOI/PMID/PMC and CC-BY4.0 license.
    Culture/genetic/analytical Methods, respiratory and genetic Results, mechanism
    Discussion and Figure1-3 captions assessed; separately retained native Figures1-3
    viewed. The low-copy idrA complement restores growth below wild-type level. Whole-cell
    iodide formation is distinct from proposed isolated-enzyme intermediates. Genomic/ecological
    discovery is context, not a complete assessment of Figures4-6 or metagenomic data.
  snapshot_sha256: ffb0cb9b48ed0534fce0417746355fa76153b970b22dc450dbada686aca88edf
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/aem.00241-07
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2074906/
  accessed_at: '2026-12-11T14:26:31.130506Z'
  support: supports
  summary: Native PMC HTML identity checked. Main Methods, Results, Tables1/2 and
    Discussion read. Original SCT culture physiology, enzyme-free assay correction
    and periplasmic fractionation with catalase control assessed. Figure captions
    read but native pixels not viewed; representative duplicate experiments differ
    from plotted culture means. No identified Idr sequence or clean genetic necessity
    is established by this 2007 paper.
  snapshot_sha256: 8ce1663e7d47bb6652242420172c019d71fe93d16f6c1502f9447ba637944b6b
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1002/mlf2.70096
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13501091/fullTextXML
  accessed_at: '2026-12-11T14:50:45.831987Z'
  support: supports
  summary: Native CC-BY4.0 Europe PMC JATS publication identity checked. Main Methods,
    respiratory/competition/marine-strain Results, Discussion and Figure1-3 captions
    assessed; no figure-pixel, supplementary or raw-data assessment. MR-1 shows no
    iodate-enhanced growth versus no-acceptor controls under the tested conditions,
    whereas two marine strains show increased total cellular protein at 0.25/0.50
    mM iodate. This is a taxon/condition boundary, not a universal Shewanella exclusion
    or a new causal pathway. Reported biological replication is distinct from pooled
    transcriptome samples.
  snapshot_sha256: d40a0fe705453303fba04d6de0b63e723e39d825f02da88f096a8509a8542b65
- evidence_id: source-5
  kind: database
  reference: source:uniprot:iodate-sct-denitromonas-idr-reference-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3ADenitromonas+OR+organism_id%3A412955%29+AND+%28gene%3AidrA+OR+gene%3AidrB+OR+gene%3AidrP1+OR+gene%3AidrP2+OR+protein_name%3Aiodate%29&format=json&size=500
  accessed_at: '2026-12-11T14:30:21.070674Z'
  support: context_only
  summary: Eight current reviewed PE1 Idr entries checked for taxon, entry/sequence
    versions, MD5, study citation and native CDS links. Complete deposited CDS translations
    match all eight sequences. Only IdrA examples are selected for the graph. Review
    status and homology annotation do not establish every subunit function; native
    signal/chain annotations do not certify experimental processing or full peptide
    coverage.
  snapshot_sha256: ba4ddb229c713cb0a1796d18757b5fafe0ba8814ad94e1cda6b2290f5c3c0c81
- evidence_id: source-6
  kind: database
  reference: source:ncbi:BDJA01000015-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=BDJA01000015&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T14:36:50.063061Z'
  support: context_only
  summary: Native SCT contig explicitly identifies strain SCT and taxon412955. Complete
    table11 CDS translations of PSCT_04482-04485 match current IdrP2/P1/B/A references.
    Historical ccp/aio annotations are distinct from primary iodate functional evidence.
    No complete experimental-stock or printed Figure3 sequence comparison is claimed.
  snapshot_sha256: 28b9728e79af95b0c7342e3d7af915aeb4470f7aa8b340d856ebb191bc72fe01
- evidence_id: source-7
  kind: database
  reference: source:ncbi:JAEKFT010000003-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=JAEKFT010000003&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T14:38:04.477499Z'
  support: context_only
  summary: Native species-level contig directly cites PMID34215855 and the paper BioProject
    PRJNA683738. Complete table11 CDSs I8J34_03775/03780/03785/03790 match current
    IdrA/B/P1/P2 references. No strain qualifier occurs in this contig; the paper/BioProject
    and separate proteome provide the IR-12 linkage. Full engineered constructs are
    not certified.
  snapshot_sha256: 2c71c6e5bf2e83e097b97233c9a95322b4c94ad5ea643e55d58ecd788eb79593
- evidence_id: source-8
  kind: database
  reference: source:uniprot:UP000694660-proteome-json
  locator: https://rest.uniprot.org/proteomes/UP000694660.json
  accessed_at: '2026-12-11T14:38:58.457848Z'
  support: context_only
  summary: Native reference proteome identifies Denitromonas iodatirespirans taxon2795389,
    strain ATCC TSD-242 / DSM113304 / IR12, BioSample SAMN17036199, WGS JAEKFT010000000
    and assembly GCA_018524365.1, with direct PMID34215855 citation. This is a strain-linked
    reference, not a sequenced experimental mutant stock.
  snapshot_sha256: 3ae3646b2a7aadeb7833367e1fd5288f59b1dc7e0dd82e43d97ae8b6f2476114
- evidence_id: source-9
  kind: database
  reference: source:ols:iodate-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=iodate&ontology=chebi&exact=true&rows=20
  accessed_at: '2026-12-11T14:35:29.060280Z'
  support: context_only
  summary: Native exact-label OLS search identifies iodate CHEBI29226; the full term
    is independently checked. Search identity is not physiological evidence.
  snapshot_sha256: bc214c9cc2caa96d1e23568accca084ff9f294131ce3bbd1c354bdf4972c0289
- evidence_id: source-10
  kind: database
  reference: source:ols:iodide-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=iodide&ontology=chebi&exact=true&rows=20
  accessed_at: '2026-12-11T14:35:29.977603Z'
  support: context_only
  summary: Native exact-label OLS search identifies iodide CHEBI16382; the full term
    is independently checked.
  snapshot_sha256: 5f6138e00a8110f58bb94990a6c1345df54f83a08d66e36ffc807ce5f3c845e6
- evidence_id: source-11
  kind: database
  reference: source:ols:molybdate-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=molybdate&ontology=chebi&exact=true&rows=20
  accessed_at: '2026-12-11T14:35:30.763398Z'
  support: context_only
  summary: Native exact-label OLS search identifies molybdate CHEBI36264, retained
    for interpreting the culture dependency experiment.
  snapshot_sha256: f3a64c1ed7cab73ade0733f8270c9b8385d3ebf329aa0aacff9216387aa88572
- evidence_id: source-12
  kind: database
  reference: source:ols:iodate-reductase-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=iodate+reductase+activity&ontology=go&exact=true&rows=20
  accessed_at: '2026-12-11T14:35:31.454745Z'
  support: context_only
  summary: The exact-label OLS GO search for iodate reductase activity returned zero
    results. This bounded query is not an exhaustive ontology absence finding and
    does not justify assigning arsenite-oxidase activity to IdrA.
  snapshot_sha256: 8d33fdeb26a2d16294a3c5f4a7f444578bb462aa6036d45a15e9bfadfe47fbd2
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI29226-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29226
  accessed_at: '2026-12-11T14:48:18.109911Z'
  support: context_only
  summary: 'Active native iodate identity: IO3, charge minus one. Chemical substrate
    identity is distinct from the electron-acceptor role.'
  snapshot_sha256: 96933843450884d12ee7a45d3cf8712489ce4c8015e3233203f1fc3147a6a6a1
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI16382-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16382
  accessed_at: '2026-12-11T14:49:00.460117Z'
  support: context_only
  summary: 'Active native iodide identity: I, charge minus one. The graph represents
    a measured whole-cell product, not an immediate purified-IdrA product.'
  snapshot_sha256: e20baf9c4cda9f3c4fb853942750ca6047be78453251a11f79f8793da4bfe637
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI36264-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A36264
  accessed_at: '2026-12-11T14:49:01.160491Z'
  support: context_only
  summary: 'Active native molybdate identity: MoO4, charge minus two. Physiological
    molybdenum dependency does not establish uptake, cofactor assembly or a stoichiometric
    reaction input.'
  snapshot_sha256: f1e3a04c69c9b9551e566e4ff04165f9c4d06ab4d97240a943f5236116ae5b7c
- evidence_id: source-16
  kind: database
  reference: source:ols:GO0009061-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009061
  accessed_at: '2026-12-11T14:50:01.860231Z'
  support: context_only
  summary: Active native biological process anaerobic respiration. The graph retains
    this general process identity with explicit iodate-culture context; it does not
    label this GO class as an exact iodate-specific activity.
  snapshot_sha256: c34b7b45704d3ef30b8d30ad475b731f9469ab6b3b8969ca33b1bf8ae0360d91
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:PMC8692401-native-main-supplement-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC8692401/
  accessed_at: '2026-12-11T14:29:47.996068Z'
  support: supports
  summary: 'Three unchanged native main figures from the DOI-validated PMC article
    were visually assessed: culture chemistry/molybdate rescue, idrA deletion/complementation
    and a proposed reaction model. The complemented curve is below wild type. Figures4-6
    and raw data are outside this visual assessment. Direct supplementary downloads
    were CAPTCHA HTML; the EPMC archive timed out, publisher CDN requests failed and
    OA-package discovery returned404. No supplementary files are included in this
    task-created ZIP.'
  snapshot_sha256: ca4b0cf98a83b2c494a3babc79ee538e65c28a28508ebe492f787f988b354b21
- evidence_id: source-18
  kind: database
  reference: source:ols:CHEBI30089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089
  accessed_at: '2026-12-11T06:18:51.240490Z'
  support: context_only
  summary: Active acetate identity, C2H3O2 and charge minus one; chemical identity
    is distinct from assay-specific ionic speciation.
  snapshot_sha256: c746bb01aa92fe3e7dec17634cd63447c02d30c64dcbee8968d1b0fd225cc37a
- evidence_id: source-19
  kind: database
  reference: source:interpro:IPR014066-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR014066/
  accessed_at: '2026-12-11T01:39:04Z'
  support: context_only
  summary: Native alpha-subunit family includes both AioA and IdrA and is broader
    than a specifically named iodate-reductase catalytic subunit.
  snapshot_sha256: c21766360919e808f5b7a711f94e3fb1c7074e656573221540c41dd6f8ead174
- evidence_id: source-20
  kind: database
  reference: source:interpro:IPR014067-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR014067/
  accessed_at: '2026-12-11T01:39:05Z'
  support: context_only
  summary: Native beta-subunit family includes both AioB and IdrB; family association
    does not establish iodate-specific chemistry or individual subunit necessity.
  snapshot_sha256: a869e8a2dbce8084df05c43a97310239907c747f529d239fae5fe33649079a65
assessments:
- assessment_id: substrate-context
  area: graph
  topic: 'Edges0,3,4,5: measured inputs and donor/acceptor roles'
  outcome: supported
  summary: IR-12 acetate/iodate consumption accompanies growth and ion-chromatographic
    product formation. Acetate supplies both reducing equivalents and biomass carbon;
    the acetate-free control retains inoculum-associated micromolar reduction. The
    corrected carbon balance uses optical-density/dry-weight and biomass-carbon assumptions.
    Neither substrate-role edges nor molybdate depletion/rescue identify an upstream
    protein contact or cofactor-loading mechanism.
  target_ids:
  - traitmech:000203
  evidence_ids:
  - source-2
  - source-17
- assessment_id: respiratory-phenotype
  area: graph
  topic: 'Edge1: growth and phenotype context'
  outcome: supported
  summary: Anaerobic growth with iodate and the chemical/control measurements support
    the represented respiratory phenotype. The2007 SCT study independently supports
    organismal occurrence, with background-corrected extract activity and periplasmic
    fractionation, but its original culture differs from the later adapted SCT preparation.
    No direct ATP or proton-translocation stoichiometry is inferred.
  target_ids:
  - traitmech:000203
  evidence_ids:
  - source-2
  - source-17
  - source-3
  - source-1
- assessment_id: native-genetic-causality
  area: graph
  topic: 'Edge2: conditional IR-12 IdrA necessity'
  outcome: supported
  summary: The in-frame idrA deletion abolishes iodate-supported growth; low-copy
    complementation restores growth below wild type, while the empty-vector control
    remains negative. Figure2B reports n8 and SD bars. Oxic growth is reported unimpaired.
    Main Methods and native plots support conditional native necessity; inaccessible
    construction/primer supplements prevent an independent construct-level check.
    No isolated-subunit sufficiency or universal necessity is asserted. The inherited
    SCT necessity overclaim was corrected.
  target_ids:
  - traitmech:000203
  evidence_ids:
  - source-2
  - source-17
  - source-1
- assessment_id: whole-cell-product
  area: graph
  topic: 'Edge6: overall iodide formation versus proposed intermediates'
  outcome: supported
  summary: Iodide is measured as the overall culture product. The graph does not infer
    that isolated IdrA directly produces iodide. Proposed hypoiodous-acid chemistry
    differs between the SCT and IR-12 models. SCT peroxide measurements used duplicate
    experiments with range bars, without assigning its enzymatic source or proving
    IdrP1/P2 detoxification. Cld-like oxygen production and native upstream electron
    delivery remain hypotheses.
  target_ids:
  - traitmech:000203
  evidence_ids:
  - source-2
  - source-17
  - source-1
- assessment_id: protein-identity
  area: grounding
  topic: 'Node5: reviewed examples and complete native sequence links'
  outcome: supported
  summary: All eight SCT/IR-12 reviewed PE1 references match their complete native
    genome CDS translations and MD5s. Only the two IdrA references are graph examples.
    SCT has an explicit strain qualifier; the IR-12 contig lacks one but directly
    cites the study and BioProject, and the reference proteome independently identifies
    IR12. Historical aio/ccp annotations do not establish function. Full engineered-stock
    identity, all observed peptides, exhaustive printed Figure3 sequence identity
    and individual B/P1/P2 necessity remain unverified.
  target_ids:
  - traitmech:000203
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-6
  - source-7
  - source-8
- assessment_id: chemical-family-identity
  area: grounding
  topic: 'Nodes1-5: chemical/process identity and broader protein family'
  outcome: supported
  summary: Active CHEBI29226 iodate, CHEBI16382 iodide and CHEBI30089 acetate identify
    the measured chemicals. GO0009061 remains a general anaerobic-respiration identity
    with explicit assay context, not an exact iodate enzyme activity. Active molybdate
    metadata supplies depletion/rescue context. IPR014066 and IPR014067 encompass
    Aio/Idr families; IPR014066 is retracted as an exact IdrA identity. The exact-label
    GO search is bounded, not proof of exhaustive ontology absence.
  target_ids:
  - traitmech:000203
  evidence_ids:
  - source-13
  - source-14
  - source-18
  - source-16
  - source-15
  - source-19
  - source-20
  - source-12
- assessment_id: physiological-boundaries
  area: graph
  topic: 'Scope: reduction and gene association do not universally establish respiration'
  outcome: supported
  summary: SCT active-band comigration, partial peptide coverage and induction support
    biochemical association, not a purified stoichiometric complex or each component
    necessity. The2026 study reports no iodate-enhanced MR-1 growth, but increased
    total cellular protein in two marine strains at lower iodate concentrations. Strain,
    medium and concentration matter. Selected physiological Results and captions were
    assessed without figure pixels or detailed transcriptomic/mutant Results; no additional
    gene-causal steps are inferred.
  target_ids:
  - traitmech:000203
  evidence_ids:
  - source-1
  - source-4
- assessment_id: provenance-products
  area: provenance
  topic: Twenty verified sources, guarded history and exact generated products
  outcome: supported
  summary: Seventeen selected native source imports and three reused ontology/family
    objects retain exact original hashes and pending local receipts. Four original
    publications are distinguished from source databases. The native-assets ZIP is
    task-created packaging of three main images and a manifest, not a publisher supplement
    archive; failed supplementary responses are excluded. Local import is not verified
    Drive publication. Guarded curation/history and generated products passed checks
    at the declared source revision.
  target_ids:
  - traitmech:000203
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-17
  - source-5
  - source-6
  - source-7
  - source-8
findings: []
actions: []
links:
- research/iodate-causal-research-2026-12-11.md
- research/iodate-causal-sources-2026-12-11.json
- history/records/iodate_respiration/2026-12-11T145826Z-codex-da9953.yaml
limitations:
- The graph represents IR-12 whole-cell chemistry and conditional IdrA genetic necessity.
  It does not establish isolated IdrA sufficiency, its immediate product or a universal
  iodate-respiration mechanism.
- The low-copy complemented growth curve remains below wild type. Acetate-free cultures
  retain inoculum-associated reduction. The corrected carbon balance depends on biomass
  conversion assumptions rather than direct biomass-carbon measurement.
- SCT activity-band association, partial peptide coverage and induction do not establish
  a purified stoichiometric IdrABP1P2 complex or individual subunit necessity. Historical
  aio/ccp annotations are not functional evidence.
- Peroxide production was measured in duplicate SCT experiments with range bars. Its
  enzymatic source, IdrP1/P2 detoxification, hypoiodous-acid intermediates, Cld-like
  oxygen production, native electron delivery and direct ATP/proton yield remain unresolved.
- Main IR-12 Methods and Figures1-3 were assessed. Supplementary Methods and TablesS1/S2
  could not be retrieved through the attempted PMC, Europe PMC, publisher and OA-package
  routes; engineered construction and primers were not independently checked. Invalid
  HTML and failed downloads are excluded from selected source objects.
- Native SCT2020 main text, Figures1-6 and Tables1-5 were assessed, but supporting
  information and exhaustive printed-sequence comparison were not. SCT2007 main text,
  tables and captions were assessed without figure pixels. Original and later adapted
  SCT culture conditions differ.
- The2026 boundary study was assessed for native publication identity, Abstract, main
  Methods, selected physiological Results, Discussion and Figure1-3 captions. Its
  figure pixels, supplements, raw data and detailed transcriptomic/mutant Results
  were not assessed. MR-1 growth results cannot be generalized to marine strains with
  iodate-associated cellular-protein increases.
- All eight checked complete native CDS translations match current reviewed reference
  sequences. These links do not certify full engineered stocks, complete experimentally
  observed peptide coverage or individual IdrB/P1/P2 necessity. The IR-12 contig lacks
  a strain qualifier and is linked through the publication, BioProject and independently
  verified reference proteome.
- The exact-label GO search is bounded and does not prove the absence of every suitable
  ontology term. Broad protein families remain contextual rather than exact protein
  groundings.
- Library import and pending receipt status do not certify Drive publication. Definition,
  hierarchy, PROPOSED mapping status and other inherited organismal occurrence evidence
  remain outside comprehensive revalidation. This is author self-assessment, without
  independent or human scientific approval.
tags:
- microbiology
- iodate
- respiration
- genetic-necessity
- primary-evidence
```
