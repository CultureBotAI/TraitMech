# Methanol entry through MtaBC and MtaA in methyl-based methanogenesis

- Review: 20261211T080958Z-methyl-methanol-entry-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T07:43:55Z
- Finished UTC: 2026-12-11T08:09:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Native Fusaro MtaBC purification and coupled MtaA chemistry support methanol-to-coenzyme M methyl transfer. C2A-derived genetic and methane assays establish a bounded contribution to methanogenic growth. Native versus induced isozyme behavior and assay readouts remain distinct. Downstream Mcr/redox/energy coupling, other methyl substrates and hydrogen-dependent methyl reduction remain OPEN.

## Scope And Provenance

Every new graph node/edge, protein/canonical example, grounding decision and changed discussion. Inherited definition and overview citations are preserved outside comprehensive revalidation.

Selection: One graphless microbiology metabolism record with exact target/context/source inspection before guarded mutation and committed input verification after QC.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2e13703242300c75883726956c1f8e645ebebe1e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000192 | data/traits/metabolism/methyl_based_methanogenesis.yaml | maintained | methyl-based methanogenesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-graphs | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-graph-protein-taxa | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-predicate-domains | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-snippets | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-uniprot | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| ground-nodes | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| ground-predicates | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-proposals | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| check-biolink-coverage | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| gen-pages | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| gen-priority-dashboard | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| gen-discussions-data | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| validate-history | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| validate-products | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-writers | passed | True | traitmech:000192 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| qc | passed | True | traitmech:000192 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000192 | Public input hashes match exact committed blobs; private source hashes and inspected scope are retained in the manifest. |
| source-canary | passed | True | traitmech:000192 | Private schema, graph, predicate, excerpt, identity and protein coverage checks passed. Twelve short excerpts match retained source text. |
| derived-products | passed | True | traitmech:000192 | Search entry equals the curated record and rendered graph scientific fields match; unrelated changed pages contain corpus timestamps only. |
| Original PMC PDFs and Opulencia supplement | unavailable | False | traitmech:000192 | Bose/Opulencia original PDF attempts returned rejected captcha HTML and the checked cloud routes were unavailable. Complete retained main text and native main figures were inspected; text tables lack separate native visual certification. The Opulencia supplement was not inspected, and no dependent claim is certified. |

## Scientific And Domain Assessments

### MtaB/MtaC, MtaBC and edges 0–1

graph: supported. Targets: traitmech:000192.

Sauer native Fusaro purification, gels, peptide sequences and cofactor characterization identify the MtaB/MtaC assembly. The proposed 2B:1C composition is tentative and is not promoted into a fixed stoichiometry. Recombinant MtaA is an assay partner rather than evidence for a stable ABC heterotrimer. All eight published PDF pages were visually inspected.

### Coupled activity, chemical inputs/output and edges 2–6

graph: supported. Targets: traitmech:000192.

Sauer assays combine native MtaBC with excess recombinant MtaA, methanol, coenzyme M and artificial reductant. Coenzyme M thiol consumption supports the coupled methyl-transfer interpretation; it is not direct product mass spectrometry or autonomous-subunit catalysis. Free-cobalamin spectral experiments are separate, and ATP stimulation does not demonstrate ATP hydrolysis or cellular energy conservation.

### Contribution to the trait and edge 7

graph: supported. Targets: traitmech:000192.

Pritchett operon deletions support methanol growth with any one mtaCB operon and failure after all three are removed; the non-growing triple mutant was not assayed for induced activity. Opulencia induced complementation establishes functional combinations under controlled expression. Unequal protein abundance and unmeasured MtaB preclude intrinsic-rate equivalence. Growth, coupled extract thiol consumption and resting-cell methane production are distinct readouts. Native MtaA1 dependence in Bose is compatible with artificial MtaA2 rescue.

### Three locus-matched proteins and derivative-qualified C2A example

grounding: supported. Targets: traitmech:000192.

Native UniProt identifies F1SVL6 MtaB1 at MA_0455, F1SVM3 MtaC1 at MA_0456 and Q8TQC9 at MA_1615, named cmtM in the database and MtaA2 in the primary study. These unreviewed genome references retain predicted/homology existence levels and verified taxon 188937/proteome UP000002487 membership; they do not certify exact engineered stocks. The longer MtaA1 sequence is excluded because Bose favors an internal translation start. The canonical example identifies the C2A-derived WWM1 background and calibrated headspace methane assay without implying an H2 cosubstrate.

### Exact identities and explicit label-only decisions

grounding: supported. Targets: traitmech:000192.

Active IPR021079 is an MtaB family, while IPR012741 and IPR006360 are broader domains and are not exact whole-protein MtaC/MtaA identities. GO0047152 and GO1990088 describe partial reactions, GO0043853 specifies an ABC complex, and GO0019387 describes methanol methanogenesis rather than the full methyl-based trait. Checked methanol and coenzyme M anions are standard chemical identities, not measured assay protonation. These decisions preserve the record identity and its OPEN xref discussion.

### Source bundle, excerpts, guarded writer and history

provenance: supported. Targets: traitmech:000192.

Nineteen selected source assets have verified originals, library objects and native record/receipt hashes. Pending receipts establish local durability without claiming Drive publication. Twelve brief excerpts match retained text. Both native Wiley PDFs, complete retained PMC main text and native PMC figures were inspected within the documented scope. Guarded writing, per-record curation history, append-only repository history and maintained regeneration preserve provenance.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/j.1365-2958.2005.04616.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1365-2958.2005.04616.x | supports | Main text, Methods, four figures, four tables and references inspected. Native pages1–6 and8–10 visually checked, including Southern deletion validation and all four tables; text-only pages7/11/12 not separately visually certified. Engineered C2A-derived growth and coupled crude-extract thiol-consumption assays do not establish intrinsic isozyme kinetics or a full pathway. The 2009 promoter-swap study qualifies the earlier apparent isozyme-efficiency interpretation. Cultivation35C versus growth-assay37C, washed inocula, model Figure1 and unassayed triple-mutant enzyme activity remain explicit boundaries. |
| source-2 | doi:10.1111/j.1432-1033.1997.t01-1-00670.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1997.t01-1-00670.x | supports | All eight native pages, six figures, two tables, Methods and references inspected. Native Fusaro DSM804 MtaBC is distinct from C2A genetics. Subunits were identified by gels and peptide sequencing, but the proposed2B:1C stoichiometry is tentative. TiIII citrate reduction and coupled assays with excess recombinant MtaA are explicit. Free-cobalamin methylation was followed spectrophotometrically and by HPLC reported without data; it is an artificial acceptor. ATP stimulation is not ATP hydrolysis, physiological reductive activation or cellular energy conservation. Histidine ligation is inferred by homology here, not directly mutated. PDF extraction contains OCR and micro-unit errors; native pages control interpretation. |
| source-3 | source:uniprot:methyl-c2a-underscore-locus-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3AMA_0455+OR+gene_exact%3AMA_0456+OR+gene_exact%3AMA_4379+OR+gene_exact%3AMA_1615%29+AND+organism_id%3A188937&amp;format=json&amp;size=500 | context_only | Native C2A taxon188937, gene/locus, entry status, sequence lengths/MD5, proteomeUP000002487, versions and citations checked. Three candidate reference examples are MtaB1, MtaC1 and the MA_1615 locus named cmtM natively and mtaA2 in the primary studies. The unreviewed predicted/homology existence labels are preserved. Artificially expressed MtaA2 function is not native MtaA1 dispensability. Q8THX9 at MA_4379 is retained as rejected sequence-example context because the 2008 study favors a shorter internal start than its342-residue annotation. Automated porphyrin and zinc annotations do not establish mechanism; no exact experimental-stock sequence is certified. |
| source-4 | source:ols:GO0047152-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047152 | context_only | Active molecular function for the first methanol/corrinoid methyl-transfer reaction; narrower than the represented combined MT1/MT2 activity. Not a generic protein grounding. |
| source-5 | source:ols:GO1990088-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A1990088 | context_only | Active molecular function for methylated methanol-specific corrinoid to coenzymeM transfer; narrower than the represented combined activity. |
| source-6 | source:ols:GO0043853-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043853 | context_only | Active cellular-component definition specifies an MtaA/B/C heterotrimer. It is not an exact identity for the purified MtaBC assembly; the selected source does not prove stable MtaABC stoichiometry. |
| source-7 | source:ols:GO0019387-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019387 | context_only | Active biological process describes methanogenesis from methanol only. It is narrower than methyl-based methanogenesis, which also includes other methylated substrates and both dismutation and reductive routes; not an exact record xref. |
| source-8 | source:ols:CHEBI17827-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17827 | context_only | Active neutral methyl-CoM parent, formulaC3H8O3S2 and structure inspected as candidate context. Prefer the separately checked monoanion for the graph, without claiming measured assay protonation. |
| source-9 | source:ols:CHEBI58286-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58286 | context_only | Active methyl-CoM monoanion, formulaC3H7O3S2 and charge-1, checked as the standard output identity. This is not a direct mass-spectrometric product measurement in the selected coupled assays. |
| source-10 | source:interpro:IPR021079-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR021079/ | context_only | Native family covers MtaB methanol-cobalamin methyltransferase B subunits; appropriate taxon-agnostic MtaB class. Structural/metal annotations are context, not independent experimental graph assertions. |
| source-11 | source:interpro:IPR012741-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012741/ | context_only | Native domain entry covers cognate corrinoid proteins for multiple methyltransferases. It is not an exact whole-protein methanol-specific MtaC identity. |
| source-12 | source:interpro:IPR006360-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006360/ | context_only | Native domain entry spans methanogenic methyltransferases and bacterial CmuA. It is not an exact whole-protein methanol-specific MtaA identity. |
| source-13 | source:pmc:PMC2395032-native-images; https://pmc.ncbi.nlm.nih.gov/articles/PMC2395032/ | supports | Complete retained main text, Methods, Tables 1–8, references and all four native figures inspected. Tables were read from the text derivative, not separately certified as native visual tables. Engineered C2A deletion strains, condition-specific native MtaA1 requirement, reduced methane rate after MtaA2 deletion, unmeasured methane activity in non-growing MtaA1 mutants, and annotated-start uncertainty are distinguished. Headspace gas chromatography used washed resting cells and no H2 co-substrate. Acetate phenotypes, suppressor identities, zinc motifs and native promoter mechanisms are not promoted to established molecular mechanisms. Original PDF returned rejected captcha HTML; the attempted cloud manifest returned404. |
| source-14 | doi:10.1128/jb.00117-08; https://pmc.ncbi.nlm.nih.gov/articles/PMC2395032 | supports | Complete retained main text, Methods, Tables 1–8, references and all four native figures inspected. Tables were read from the text derivative, not separately certified as native visual tables. Engineered C2A deletion strains, condition-specific native MtaA1 requirement, reduced methane rate after MtaA2 deletion, unmeasured methane activity in non-growing MtaA1 mutants, and annotated-start uncertainty are distinguished. Headspace gas chromatography used washed resting cells and no H2 co-substrate. Acetate phenotypes, suppressor identities, zinc motifs and native promoter mechanisms are not promoted to established molecular mechanisms. Original PDF returned rejected captcha HTML; the attempted cloud manifest returned404. |
| source-15 | source:pmc:PMC2772496-native-images; https://pmc.ncbi.nlm.nih.gov/articles/PMC2772496/ | supports | Complete retained main text, Methods, Tables 1–4, references and all three native figures inspected. Tables were read from the text derivative, not separately certified as native visual tables. Engineered C2A strains, artificial induction, all 18 functional C/B/A combinations, coupled crude-extract thiol-consumption assays and unequal protein abundance are distinguished from intrinsic kinetics. Methane methods were followed to Bose2008. No isolated-component catalysis or specific transcript-decay mechanism is inferred. Original PDF returned rejected captcha HTML; the attempted cloud manifest returned404. Separate supplement remains uninspected. |
| source-16 | doi:10.1128/jb.00947-09; https://pmc.ncbi.nlm.nih.gov/articles/PMC2772496 | supports | Complete retained main text, Methods, Tables 1–4, references and all three native figures inspected. Tables were read from the text derivative, not separately certified as native visual tables. Engineered C2A strains, artificial induction, all 18 functional C/B/A combinations, coupled crude-extract thiol-consumption assays and unequal protein abundance are distinguished from intrinsic kinetics. Methane methods were followed to Bose2008. No isolated-component catalysis or specific transcript-decay mechanism is inferred. Original PDF returned rejected captcha HTML; the attempted cloud manifest returned404. Separate supplement remains uninspected. |
| source-17 | source:ols:CHEBI17790-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17790 | context_only | Active native chemical identity, formula and charge re-inspected for methanol methyl transfer. Standard chemical identity does not certify exact assay protonation. |
| source-18 | source:ols:CHEBI58319-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58319 | context_only | Active native chemical identity, formula and charge re-inspected for methanol methyl transfer. Standard chemical identity does not certify exact assay protonation. |
| source-19 | source:uniprot:UP000002487-proteome-json; https://rest.uniprot.org/proteomes/UP000002487.json | context_only | Native C2A reference-proteome membership and assembly inspected; this does not certify exact engineered experimental-stock sequences or automated functional annotations. |

## Limits And Additional Notes

- Author self-review without independent or human scientific sign-off; PROPOSED status preserved.
- The branch does not reconstruct terminal Mcr chemistry, methyl oxidation/redox balance, ATP conservation, other methylated substrates or hydrogen-dependent methyl reduction. These remain OPEN.
- Purified native Fusaro MT1, recombinant MtaA and engineered C2A-derived genetic systems are distinct. Neither a stable ABC heterotrimer nor fixed MT1 stoichiometry is asserted.
- Coupled thiol consumption infers coenzymeM methylation; it is not direct methyl-CoM mass spectrometry or net methane flux. Native reductive activation, ATP hydrolysis and atomistic zinc/histidine mechanisms are not certified.
- Genetic growth phenotypes, crude-extract activity and resting-cell methane production have different endpoints. Non-growing mutants were not assigned zero enzyme or methane activity; substrate-shift lags and inoculum carryover remain explicit.
- Artificially expressed MtaA2 function does not imply native MtaA1 dispensability. Protein abundance differences prevent intrinsic isozyme-rate comparisons; specific RNA-decay mechanisms remain unproven.
- Three unreviewed UniProt genome references have verified native loci, versions, sequences and proteome membership. This is not certification of exact experimental-stock sequences. The MtaA1 candidate with a questioned start annotation is retained as rejection context, not an example.
- Sauer native PDF was visually inspected throughout. Pritchett text-only pages7/11/12 were not separately visually certified. Both PMC derivatives were read completely with native main figures, but text tables lack separate native visual certification. Opulencia supplementary material remains uninspected.
- Rejected captcha originals, failed first registrations and unavailable cloud manifests remain private provenance. Library pending receipts establish local durability only; Drive publication is not verified.
- The complete trait and inherited overview citations were not comprehensively revalidated. Native GO0019387 is narrower than the record, and partial functions/broader domains do not become exact identities.
- This assessment covers the bounded new methanol-entry graph, not every methyl-based mechanism or every inherited record claim.
- Passing corpus checks do not certify pre-existing scientific or snippet baselines.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T080958Z-methyl-methanol-entry-mechanism
kind: record
repository: culturebotai/TraitMech
title: Methanol entry through MtaBC and MtaA in methyl-based methanogenesis
started_at: '2026-12-11T07:43:55Z'
finished_at: '2026-12-11T08:09:58Z'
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
summary: Native Fusaro MtaBC purification and coupled MtaA chemistry support methanol-to-coenzyme
  M methyl transfer. C2A-derived genetic and methane assays establish a bounded contribution
  to methanogenic growth. Native versus induced isozyme behavior and assay readouts
  remain distinct. Downstream Mcr/redox/energy coupling, other methyl substrates and
  hydrogen-dependent methyl reduction remain OPEN.
source:
  git_revision: 2e13703242300c75883726956c1f8e645ebebe1e
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: f8a318cbd0d3e8a122d9023b2ed21e8abe81ca39921bc1260646c397a16252b7
    role: context
  - path: app/dashboard/priority.json
    sha256: 9807f0be496b5f586219108219cca85b6ff582f0ca3d8dd760a594b120ca9cfb
    role: context
  - path: app/discussions/data.js
    sha256: 956c4411dc1387b49bcc09415fb07c6792baeeee169fdfe440c83d69a8e9d3af
    role: context
  - path: data/traits/metabolism/methanogenesis.yaml
    sha256: 84595431d4026c5d2dee03b9c9fad279aed018336fd649adc7153a4d2b8b8e1f
    role: context
  - path: data/traits/metabolism/methyl_based_methanogenesis.yaml
    sha256: 4c42bd2ee9c990184c9a3f0f622c605d681181875d49632e86ad3673bb201d1f
    role: target
  - path: data/traits/physiology/methylotrophic.yaml
    sha256: d9297bef2ea4830d4609f65822d7fb3d2c12c23c72c368ef922e3ec7ab3d49a0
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
  - path: history/records/methyl_based_methanogenesis/2026-12-11T074415Z-codex-3d2e1c.yaml
    sha256: 4bc2e8a212fab9507312413d12798805854590d674fdf47e954420b293d696e4
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 3b75be37d75e9204eb67337e757653624922ad6fb66e16a807b7895026d3bee8
    role: context
  - path: pages/traits/metabolism/methyl_based_methanogenesis.html
    sha256: 3a217c948d14481480520813fb8807b4dad9b1a8d697cd60420688c6f1d8bb77
    role: context
  - path: proposals/metpo_traitmech_v69/proposal.md
    sha256: ed5de7ed2ccd79e08aa36658617d5585a1137afee5cb286b55befdef8dfce4b4
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: d335e1a8367c4ac72f2772cedf821ece031cc10c71057beb0c14d73de27c7788
    role: context
  - path: research/methyl-causal-research-2026-12-11.md
    sha256: c390820f3740b76aa4141843d0f88c0c7dae39cabebca25905f720d94803aa43
    role: context
  - path: research/methyl-causal-sources-2026-12-11.json
    sha256: 5645332b33eec5c13f5287b22a3a86cd9998553f799673228fe6cb2661b4a347
    role: context
  - path: research/traits/metabolism/methanogenesis-deep-research-falcon.md
    sha256: ffa0ee4cf8003190b8acf904e17f12b1b5a1ca2b59e6353b4fc90c0049aff69e
    role: context
  - path: research/traits/physiology/hydrogenotrophic-deep-research-falcon.md
    sha256: da651f04e67adad6ba07f808397e867334061f066835b4c6818af43dc5f61b3c
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000192
  path: data/traits/metabolism/methyl_based_methanogenesis.yaml
  label: methyl-based methanogenesis
  kind: maintained
  ownership_note: Hand-curated source TraitRecord; guarded writer and both history
    layers required.
scope:
  description: Every new graph node/edge, protein/canonical example, grounding decision
    and changed discussion. Inherited definition and overview citations are preserved
    outside comprehensive revalidation.
  selection: One graphless microbiology metabolism record with exact target/context/source
    inspection before guarded mutation and committed input verification after QC.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000192
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Mcr, redox and energy conservation, other methyl substrates and hydrogen-dependent
      methyl reduction
    reason: Outside this experimentally bounded entry branch; OPEN follow-up retained.
  - target: Stable MtaABC assembly, fixed MT1 stoichiometry and intrinsic isozyme-rate
      rankings
    reason: Not established by the selected experiments.
  - target: Unacquired PMC original PDFs and Opulencia supplement
    reason: No dependent claim is certified.
  - target: Inherited definition, synonyms and overview citations
    reason: Outside comprehensive revalidation of this new-graph assessment.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just audit-uniprot --merge-existing --accession F1SVL6 --accession F1SVM3
    --accession Q8TQC9
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000192
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000192
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public input hashes match exact committed blobs; private source hashes
    and inspected scope are retained in the manifest.
  target_ids:
  - traitmech:000192
  command: uv run python .temp/causal-20261210/inspect_methyl_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Private schema, graph, predicate, excerpt, identity and protein coverage
    checks passed. Twelve short excerpts match retained source text.
  target_ids:
  - traitmech:000192
  command: uv run python .temp/causal-20261210/check_methyl_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Search entry equals the curated record and rendered graph scientific fields
    match; unrelated changed pages contain corpus timestamps only.
  target_ids:
  - traitmech:000192
  command: uv run python .temp/causal-20261210/verify_methyl_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: original-pmc-and-supplement
  name: Original PMC PDFs and Opulencia supplement
  status: unavailable
  required: false
  target_ids:
  - traitmech:000192
  summary: Bose/Opulencia original PDF attempts returned rejected captcha HTML and
    the checked cloud routes were unavailable. Complete retained main text and native
    main figures were inspected; text tables lack separate native visual certification.
    The Opulencia supplement was not inspected, and no dependent claim is certified.
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.2005.04616.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1365-2958.2005.04616.x
  accessed_at: '2026-12-11T07:12:52.705450Z'
  support: supports
  summary: Main text, Methods, four figures, four tables and references inspected.
    Native pages1–6 and8–10 visually checked, including Southern deletion validation
    and all four tables; text-only pages7/11/12 not separately visually certified.
    Engineered C2A-derived growth and coupled crude-extract thiol-consumption assays
    do not establish intrinsic isozyme kinetics or a full pathway. The 2009 promoter-swap
    study qualifies the earlier apparent isozyme-efficiency interpretation. Cultivation35C
    versus growth-assay37C, washed inocula, model Figure1 and unassayed triple-mutant
    enzyme activity remain explicit boundaries.
  snapshot_sha256: a7f8aed710abcb222ef81a819d789511aeaaccfab24e6a7ecb992f9faf6538e9
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1997.t01-1-00670.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1997.t01-1-00670.x
  accessed_at: '2026-12-11T07:23:37.563139Z'
  support: supports
  summary: All eight native pages, six figures, two tables, Methods and references
    inspected. Native Fusaro DSM804 MtaBC is distinct from C2A genetics. Subunits
    were identified by gels and peptide sequencing, but the proposed2B:1C stoichiometry
    is tentative. TiIII citrate reduction and coupled assays with excess recombinant
    MtaA are explicit. Free-cobalamin methylation was followed spectrophotometrically
    and by HPLC reported without data; it is an artificial acceptor. ATP stimulation
    is not ATP hydrolysis, physiological reductive activation or cellular energy conservation.
    Histidine ligation is inferred by homology here, not directly mutated. PDF extraction
    contains OCR and micro-unit errors; native pages control interpretation.
  snapshot_sha256: ab658c4b06c5b5123bfecc4cef06a1c524da0e02c2d17be29ab1d82bbea4a10e
- evidence_id: source-3
  kind: database
  reference: source:uniprot:methyl-c2a-underscore-locus-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3AMA_0455+OR+gene_exact%3AMA_0456+OR+gene_exact%3AMA_4379+OR+gene_exact%3AMA_1615%29+AND+organism_id%3A188937&format=json&size=500
  accessed_at: '2026-12-11T07:22:48.278353Z'
  support: context_only
  summary: Native C2A taxon188937, gene/locus, entry status, sequence lengths/MD5,
    proteomeUP000002487, versions and citations checked. Three candidate reference
    examples are MtaB1, MtaC1 and the MA_1615 locus named cmtM natively and mtaA2
    in the primary studies. The unreviewed predicted/homology existence labels are
    preserved. Artificially expressed MtaA2 function is not native MtaA1 dispensability.
    Q8THX9 at MA_4379 is retained as rejected sequence-example context because the
    2008 study favors a shorter internal start than its342-residue annotation. Automated
    porphyrin and zinc annotations do not establish mechanism; no exact experimental-stock
    sequence is certified.
  snapshot_sha256: be29e00a07381e3882120645ddd881534563a0618c34e76747a92849dd095371
- evidence_id: source-4
  kind: database
  reference: source:ols:GO0047152-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047152
  accessed_at: '2026-12-11T07:26:41.536326Z'
  support: context_only
  summary: Active molecular function for the first methanol/corrinoid methyl-transfer
    reaction; narrower than the represented combined MT1/MT2 activity. Not a generic
    protein grounding.
  snapshot_sha256: 371e6b3a71c9f557cbe88040819db49965dc85dba3f38d856038635daad28891
- evidence_id: source-5
  kind: database
  reference: source:ols:GO1990088-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A1990088
  accessed_at: '2026-12-11T07:26:45.333447Z'
  support: context_only
  summary: Active molecular function for methylated methanol-specific corrinoid to
    coenzymeM transfer; narrower than the represented combined activity.
  snapshot_sha256: 1a566aa9ce2a071d6abf13b95baf4305edca7c82c76c1383c01e6acef8ea9765
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0043853-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043853
  accessed_at: '2026-12-11T07:26:48.521284Z'
  support: context_only
  summary: Active cellular-component definition specifies an MtaA/B/C heterotrimer.
    It is not an exact identity for the purified MtaBC assembly; the selected source
    does not prove stable MtaABC stoichiometry.
  snapshot_sha256: 5d759727bb13ae46a9bd525f153f004a6b4bc305608bd8bc7a6175828521c609
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0019387-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019387
  accessed_at: '2026-12-11T07:26:49.289947Z'
  support: context_only
  summary: Active biological process describes methanogenesis from methanol only.
    It is narrower than methyl-based methanogenesis, which also includes other methylated
    substrates and both dismutation and reductive routes; not an exact record xref.
  snapshot_sha256: 63db90e575e580caee4b1103b8616ccc81a193ac39892800eeed72984d368259
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI17827-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17827
  accessed_at: '2026-12-11T07:26:59.471598Z'
  support: context_only
  summary: Active neutral methyl-CoM parent, formulaC3H8O3S2 and structure inspected
    as candidate context. Prefer the separately checked monoanion for the graph, without
    claiming measured assay protonation.
  snapshot_sha256: 17ac600ff31bf8fbd0231ec0cbdc9c7f3d6afca2ed47e47ed8cd69861e2526c0
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI58286-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58286
  accessed_at: '2026-12-11T07:30:38.770147Z'
  support: context_only
  summary: Active methyl-CoM monoanion, formulaC3H7O3S2 and charge-1, checked as the
    standard output identity. This is not a direct mass-spectrometric product measurement
    in the selected coupled assays.
  snapshot_sha256: 22ee24f738b7f9a19550bffb853dcf0895b5554956661e76ff34966266b68ff4
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR021079-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR021079/
  accessed_at: '2026-12-11T07:27:00.220798Z'
  support: context_only
  summary: Native family covers MtaB methanol-cobalamin methyltransferase B subunits;
    appropriate taxon-agnostic MtaB class. Structural/metal annotations are context,
    not independent experimental graph assertions.
  snapshot_sha256: d75a1400a12deb9c9cbb29dcbe138afdee24292945dc2d9da6e3ad3de15f57bb
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR012741-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012741/
  accessed_at: '2026-12-11T07:29:01.322123Z'
  support: context_only
  summary: Native domain entry covers cognate corrinoid proteins for multiple methyltransferases.
    It is not an exact whole-protein methanol-specific MtaC identity.
  snapshot_sha256: 2f0c5be4faf99d2bfd971a9ea9f09e6bfc2f399d7b327eb40c2e78b9dff40391
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR006360-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006360/
  accessed_at: '2026-12-11T07:29:02.084408Z'
  support: context_only
  summary: Native domain entry spans methanogenic methyltransferases and bacterial
    CmuA. It is not an exact whole-protein methanol-specific MtaA identity.
  snapshot_sha256: 6f932b30883d983da73784588a6f4dc06ad39b74cbc27c83ce2c8dedfdb60149
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:PMC2395032-native-images
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2395032/
  accessed_at: '2026-12-11T07:22:19.823938Z'
  support: supports
  summary: Complete retained main text, Methods, Tables 1–8, references and all four
    native figures inspected. Tables were read from the text derivative, not separately
    certified as native visual tables. Engineered C2A deletion strains, condition-specific
    native MtaA1 requirement, reduced methane rate after MtaA2 deletion, unmeasured
    methane activity in non-growing MtaA1 mutants, and annotated-start uncertainty
    are distinguished. Headspace gas chromatography used washed resting cells and
    no H2 co-substrate. Acetate phenotypes, suppressor identities, zinc motifs and
    native promoter mechanisms are not promoted to established molecular mechanisms.
    Original PDF returned rejected captcha HTML; the attempted cloud manifest returned404.
  snapshot_sha256: 9f5424aeab7a71a351fec7bde5826ea6da804f697a9ecfd9c0225a7f29770dfb
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1128/jb.00117-08
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2395032
  accessed_at: '2026-12-11T07:15:40.908348Z'
  support: supports
  summary: Complete retained main text, Methods, Tables 1–8, references and all four
    native figures inspected. Tables were read from the text derivative, not separately
    certified as native visual tables. Engineered C2A deletion strains, condition-specific
    native MtaA1 requirement, reduced methane rate after MtaA2 deletion, unmeasured
    methane activity in non-growing MtaA1 mutants, and annotated-start uncertainty
    are distinguished. Headspace gas chromatography used washed resting cells and
    no H2 co-substrate. Acetate phenotypes, suppressor identities, zinc motifs and
    native promoter mechanisms are not promoted to established molecular mechanisms.
    Original PDF returned rejected captcha HTML; the attempted cloud manifest returned404.
  snapshot_sha256: 732796b4f76955e5b8b0d98dedbba1b70b03da9c9a43c9dff16df63c9be04f7f
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:PMC2772496-native-images
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2772496/
  accessed_at: '2026-12-11T07:17:03.305558Z'
  support: supports
  summary: Complete retained main text, Methods, Tables 1–4, references and all three
    native figures inspected. Tables were read from the text derivative, not separately
    certified as native visual tables. Engineered C2A strains, artificial induction,
    all 18 functional C/B/A combinations, coupled crude-extract thiol-consumption
    assays and unequal protein abundance are distinguished from intrinsic kinetics.
    Methane methods were followed to Bose2008. No isolated-component catalysis or
    specific transcript-decay mechanism is inferred. Original PDF returned rejected
    captcha HTML; the attempted cloud manifest returned404. Separate supplement remains
    uninspected.
  snapshot_sha256: 42984ca7d7e50fd4210a25151143de8fa62e277b40f6152f100bf3ab83b2a1bb
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1128/jb.00947-09
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2772496
  accessed_at: '2026-12-11T07:09:44.298611Z'
  support: supports
  summary: Complete retained main text, Methods, Tables 1–4, references and all three
    native figures inspected. Tables were read from the text derivative, not separately
    certified as native visual tables. Engineered C2A strains, artificial induction,
    all 18 functional C/B/A combinations, coupled crude-extract thiol-consumption
    assays and unequal protein abundance are distinguished from intrinsic kinetics.
    Methane methods were followed to Bose2008. No isolated-component catalysis or
    specific transcript-decay mechanism is inferred. Original PDF returned rejected
    captcha HTML; the attempted cloud manifest returned404. Separate supplement remains
    uninspected.
  snapshot_sha256: 001227cb8aec753f912a71973de70631d66715e263d33de663aa5dab66b77ee9
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI17790-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17790
  accessed_at: '2026-12-11T04:52:51Z'
  support: context_only
  summary: Active native chemical identity, formula and charge re-inspected for methanol
    methyl transfer. Standard chemical identity does not certify exact assay protonation.
  snapshot_sha256: 3491493dc6d5bf336264dad362e643749413858dac1b10b47087f47613024b0c
- evidence_id: source-18
  kind: database
  reference: source:ols:CHEBI58319-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58319
  accessed_at: '2026-12-11T06:55:36.952697Z'
  support: context_only
  summary: Active native chemical identity, formula and charge re-inspected for methanol
    methyl transfer. Standard chemical identity does not certify exact assay protonation.
  snapshot_sha256: a1ca203697b83fcbcfad74662f5cb6f555eddf9d0d317b3c470156687075aa92
- evidence_id: source-19
  kind: database
  reference: source:uniprot:UP000002487-proteome-json
  locator: https://rest.uniprot.org/proteomes/UP000002487.json
  accessed_at: '2026-12-11T06:18:56.388373Z'
  support: context_only
  summary: Native C2A reference-proteome membership and assembly inspected; this does
    not certify exact engineered experimental-stock sequences or automated functional
    annotations.
  snapshot_sha256: 88a0eeebe1691b28bb8664e49985ea428af49f4d2821cb9ff51be8b7ed2655ca
assessments:
- assessment_id: native-assembly
  area: graph
  topic: MtaB/MtaC, MtaBC and edges 0–1
  outcome: supported
  summary: Sauer native Fusaro purification, gels, peptide sequences and cofactor
    characterization identify the MtaB/MtaC assembly. The proposed 2B:1C composition
    is tentative and is not promoted into a fixed stoichiometry. Recombinant MtaA
    is an assay partner rather than evidence for a stable ABC heterotrimer. All eight
    published PDF pages were visually inspected.
  target_ids:
  - traitmech:000192
  evidence_ids:
  - source-2
- assessment_id: coupled-chemistry
  area: graph
  topic: Coupled activity, chemical inputs/output and edges 2–6
  outcome: supported
  summary: Sauer assays combine native MtaBC with excess recombinant MtaA, methanol,
    coenzyme M and artificial reductant. Coenzyme M thiol consumption supports the
    coupled methyl-transfer interpretation; it is not direct product mass spectrometry
    or autonomous-subunit catalysis. Free-cobalamin spectral experiments are separate,
    and ATP stimulation does not demonstrate ATP hydrolysis or cellular energy conservation.
  target_ids:
  - traitmech:000192
  evidence_ids:
  - source-2
- assessment_id: genetic-contribution
  area: graph
  topic: Contribution to the trait and edge 7
  outcome: supported
  summary: Pritchett operon deletions support methanol growth with any one mtaCB operon
    and failure after all three are removed; the non-growing triple mutant was not
    assayed for induced activity. Opulencia induced complementation establishes functional
    combinations under controlled expression. Unequal protein abundance and unmeasured
    MtaB preclude intrinsic-rate equivalence. Growth, coupled extract thiol consumption
    and resting-cell methane production are distinct readouts. Native MtaA1 dependence
    in Bose is compatible with artificial MtaA2 rescue.
  target_ids:
  - traitmech:000192
  evidence_ids:
  - source-1
  - source-16
  - source-14
- assessment_id: protein-canonical-identity
  area: grounding
  topic: Three locus-matched proteins and derivative-qualified C2A example
  outcome: supported
  summary: Native UniProt identifies F1SVL6 MtaB1 at MA_0455, F1SVM3 MtaC1 at MA_0456
    and Q8TQC9 at MA_1615, named cmtM in the database and MtaA2 in the primary study.
    These unreviewed genome references retain predicted/homology existence levels
    and verified taxon 188937/proteome UP000002487 membership; they do not certify
    exact engineered stocks. The longer MtaA1 sequence is excluded because Bose favors
    an internal translation start. The canonical example identifies the C2A-derived
    WWM1 background and calibrated headspace methane assay without implying an H2
    cosubstrate.
  target_ids:
  - traitmech:000192
  evidence_ids:
  - source-1
  - source-16
  - source-14
  - source-3
  - source-19
- assessment_id: ontology-semantics
  area: grounding
  topic: Exact identities and explicit label-only decisions
  outcome: supported
  summary: Active IPR021079 is an MtaB family, while IPR012741 and IPR006360 are broader
    domains and are not exact whole-protein MtaC/MtaA identities. GO0047152 and GO1990088
    describe partial reactions, GO0043853 specifies an ABC complex, and GO0019387
    describes methanol methanogenesis rather than the full methyl-based trait. Checked
    methanol and coenzyme M anions are standard chemical identities, not measured
    assay protonation. These decisions preserve the record identity and its OPEN xref
    discussion.
  target_ids:
  - traitmech:000192
  evidence_ids:
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-17
  - source-18
- assessment_id: source-provenance
  area: provenance
  topic: Source bundle, excerpts, guarded writer and history
  outcome: supported
  summary: Nineteen selected source assets have verified originals, library objects
    and native record/receipt hashes. Pending receipts establish local durability
    without claiming Drive publication. Twelve brief excerpts match retained text.
    Both native Wiley PDFs, complete retained PMC main text and native PMC figures
    were inspected within the documented scope. Guarded writing, per-record curation
    history, append-only repository history and maintained regeneration preserve provenance.
  target_ids:
  - traitmech:000192
  evidence_ids:
  - source-2
  - source-1
  - source-16
  - source-14
findings: []
actions: []
links:
- research/methyl-causal-research-2026-12-11.md
- research/methyl-causal-sources-2026-12-11.json
- history/records/methyl_based_methanogenesis/2026-12-11T074415Z-codex-3d2e1c.yaml
limitations:
- Author self-review without independent or human scientific sign-off; PROPOSED status
  preserved.
- The branch does not reconstruct terminal Mcr chemistry, methyl oxidation/redox balance,
  ATP conservation, other methylated substrates or hydrogen-dependent methyl reduction.
  These remain OPEN.
- Purified native Fusaro MT1, recombinant MtaA and engineered C2A-derived genetic
  systems are distinct. Neither a stable ABC heterotrimer nor fixed MT1 stoichiometry
  is asserted.
- Coupled thiol consumption infers coenzymeM methylation; it is not direct methyl-CoM
  mass spectrometry or net methane flux. Native reductive activation, ATP hydrolysis
  and atomistic zinc/histidine mechanisms are not certified.
- Genetic growth phenotypes, crude-extract activity and resting-cell methane production
  have different endpoints. Non-growing mutants were not assigned zero enzyme or methane
  activity; substrate-shift lags and inoculum carryover remain explicit.
- Artificially expressed MtaA2 function does not imply native MtaA1 dispensability.
  Protein abundance differences prevent intrinsic isozyme-rate comparisons; specific
  RNA-decay mechanisms remain unproven.
- Three unreviewed UniProt genome references have verified native loci, versions,
  sequences and proteome membership. This is not certification of exact experimental-stock
  sequences. The MtaA1 candidate with a questioned start annotation is retained as
  rejection context, not an example.
- Sauer native PDF was visually inspected throughout. Pritchett text-only pages7/11/12
  were not separately visually certified. Both PMC derivatives were read completely
  with native main figures, but text tables lack separate native visual certification.
  Opulencia supplementary material remains uninspected.
- Rejected captcha originals, failed first registrations and unavailable cloud manifests
  remain private provenance. Library pending receipts establish local durability only;
  Drive publication is not verified.
- The complete trait and inherited overview citations were not comprehensively revalidated.
  Native GO0019387 is narrower than the record, and partial functions/broader domains
  do not become exact identities.
- This assessment covers the bounded new methanol-entry graph, not every methyl-based
  mechanism or every inherited record claim.
- Passing corpus checks do not certify pre-existing scientific or snippet baselines.
tags:
- microbiology
- methyl-based-methanogenesis
- methanol
- mta
- causal-graphs
- primary-evidence
```
