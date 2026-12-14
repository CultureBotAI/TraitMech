# Lipophagy: conditional LDO–Vac8 contact contribution

- Review: 20261214T070908Z-lipophagy-ldo-vac8-contact
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T05:30:20Z
- Finished UTC: 2026-12-14T07:09:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess an LDO–Vac8 contact contribution while keeping docking, uptake, surface-protein processing and lipid degradation distinct.

## Scope And Provenance

Whole record, all five nodes/four edges, two protein examples, one qualified laboratory canonical example, eleven new excerpt occurrences, unchanged legacy evidence, discussions, histories and affected products assessed.

Selection: One whole microbial phenotype record; no graph sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b1ed1bd2dc408b0a2ed8d3d118c8e914ad11aaea.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000644 | data/traits/physiology/lipophagy.yaml | maintained | lipophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000644 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000644 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000644 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000644 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000644 | Fourteen selected objects, actual library receipts and eleven bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000644 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000644 | Two reviewed S288c reference proteins passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Cargo-defined degradative phenotype and micro process

identity: supported. Targets: traitmech:000644.

The unchanged definition requires degradation, broader than the operational uptake readout in the 2024 contact paper. GO:0140504 represents a microautophagy process; GO macro conventions do not create an exact phenotype mapping or universal route. Droplet storage, cytosolic lipolysis and nuclear-cargo autophagy remain distinct.

### Tested Ldo16 contribution to contact; edge 0

graph: supported. Targets: traitmech:000644.

Ldo16 is attached as a tested representative of Osw5 family IPR031430. Targeting, truncation and retargeting experiments support membrane-contact function; destabilizing substitutions and DeltaC98/DeltaC94 wording limit exact residue claims. Family identity does not assert the function of every homolog or equate Ldo45 with the 148-residue Ldo16 reference.

### Vac8 contribution and binding interpretation; edge 1

graph: supported. Targets: traitmech:000644.

Vac8 loss/retargeting and GST-Vac8/Sumo-Ldo16 pull-down support the contact partner. Proteins were co-expressed in bacterial lysate, not separately purified for affinity or membrane reconstitution. Tag perturbation, ARM truncation pleiotropy and other Vac8 roles remain explicit. Predicted geometry and partner competition are not demonstrated structures or kinetics.

### Contact contributes within microlipophagy; edge 2

graph: supported. Targets: traitmech:000644.

The RO:0002418 edge captures an integrated conditional contribution. Artificial Faa4–Vph1 tethering does not restore uptake, and selected ATG mutants preserve contacts while reducing uptake. Residual late uptake in LDO mutants and excluded fragmented ESCRT genotypes preclude universal necessity or sufficiency. Downstream engulfment chemistry remains unresolved.

### Qualified degradative route supports phenotype; edge 3

graph: supported. Targets: traitmech:000644.

Original 2014 microscopy, vacuolar lipid analysis and fraction assays support degradation, with residual mutant activities and separate protein-marker endpoints. The 2024 contact/uptake and whole-cell TAG data complement this route without independently proving intravacuolar neutral-lipid destruction. Blocked-proteolysis images, droplet ratios and free GFP do not equal full cargo flux or mass balance.

### Cytosolic compensation and Atg15 substrate limits

evidence: supported. Targets: traitmech:000644.

Maeda supports compensating Tgl3/Tgl4-associated lipid consumption after atg15 loss, without complete direct regulation. Kagohashi supports processed Atg15-associated phospholipase activity and membrane disruption, with no TG/CE turnover under its selected assay. Its eluates/substrates differ from the 2014 vacuolar-fraction assay. No direct Atg15 TAG catalytic edge, universal substrate exclusion or complete lipid budget is inferred.

### Family identity and distinct reference stocks

grounding: supported. Targets: traitmech:000644.

P40219 entry146/sequence1 and P39968 entry207/sequence3 are reviewed S288c references of 148 and 578 residues, taxon559292/proteomeUP000002311; the focused live audit passes. IPR031430 and IPR045156 are family-level identities rather than generic GO functions, a broad ARM fold or taxon-specific PRO IDs. Native checksum/isoform/repeat distinctions remain explicit. The canonical species example cites the original 2014 BY4742-derived Faa4-GFP Methods and Figures 1/3: specified growth and 8 h nitrogen-starvation reporter assays support a qualified laboratory phenotype. It does not authenticate the 2024 stock, a natural isolate, exact sequence or complete lipid mass balance.

### Native and derived representations with exact-source checks

provenance: supported. Targets: traitmech:000644.

Fourteen objects comprise thirteen native representations and one derived 2024 primary-text extraction; three cached objects were freshly reverified. Eleven new excerpts pass, while one legacy Kang quote retains historical scope. Actual publication counts are {'pending': 13, 'shared': 1}; pending is not shared. Source-specific access, figure, stock, rights and raw-data limits remain explicit. Guarded writing, per-record/repository histories, maintained regeneration, target-scoped products and exact-source full QC pass. This is author self-review with PROPOSED status retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1091/mbc.e13-08-0448; https://pmc-oa-opendata.s3.amazonaws.com/PMC3890349.1/PMC3890349.1.xml?md5=e73e1c0cbae7afa45a7c12f8c90da7b8 | supports | Complete original scientific text, Introduction, seven Results subsections, Discussion, all seven main figure captions, five Methods subsections and acknowledgments read. Original pixels, separate supplement, raw data and stock sequences not inspected. |
| source-2 | doi:10.1091/mbc.e13-08-0448; https://pmc-oa-opendata.s3.amazonaws.com/PMC3890349.1/PMC3890349.1.pdf?md5=1ad66320bae2c756e26b036509b95559 | supports | All twelve original PDF pages290-301 and all seven main figures visually inspected; complete scientific text, Methods and references read. Separate supplement, raw data and complete stock sequences not inspected. |
| source-3 | source:lipoph-zutphen2014supp:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC3890349.1/supp_E13-08-0448v1_CombinedSupMats.pdf?md5=980147d55c34bff52f142f0d92221461 | supports | All four original supplement pages visually inspected: cover, both captions, Figure S1 microscopy and Figure S2 blots. Complete extracted text read; no raw data or complete stock sequences assessed. |
| source-4 | doi:10.1080/15548627.2015.1056969; https://pmc.ncbi.nlm.nih.gov/articles/PMC4590595/ | supports | Native PMC HTML front matter, abstract, complete Introduction, Results, Discussion and Methods read, plus available Figure2/3/5 captions and funding/conflicts. Figure1/4 captions are placeholders referring to journal pages; original pixels, PDF, raw data and linked ZIP supplement were not inspected. |
| source-5 | doi:10.1083/jcb.202306120; https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/PMC10622257.1.xml?md5=3a709fe70223ad9d8d8702ce182c88fc | supports | Previously assessed original Atg15 study reused unchanged. Current catalog identity, local original/object/record/receipt hashes and actual publication status reverified. Prior complete scientific JATS reading and selected original-panel inspection retain their exact scopes; no new full-paper or pixel reread claimed. |
| source-6 | doi:10.1083/jcb.202306120; https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/PMC10622257.1.pdf?md5=6e2f6b6a0072c3e5efdf63bc264507e6 | supports | Previously assessed original Atg15 study reused unchanged. Current catalog identity, local original/object/record/receipt hashes and actual publication status reverified. Prior complete scientific JATS reading and selected original-panel inspection retain their exact scopes; no new full-paper or pixel reread claimed. |
| source-7 | source:lipoph-alvarez2024web:extraction; https://discovery.ucl.ac.uk/id/eprint/10187477/1/1-s2.0-S1534580724000340-main.pdf | supports | Read searchable primary-paper Introduction, all Results, Discussion including stated limitations, all seven main figure captions, STAR Methods and key resource table, acknowledgments/conflicts. Native PDF download and web screenshot failed; source is an indexed in-press PDF text extraction. Generated figure descriptions and numerical reconstructions are not independently verified pixels. TablesS1-S6, supplementary figures, raw data and exact strain stocks were not inspected. |
| source-8 | source:uniprot:P40219-json; https://rest.uniprot.org/uniprotkb/P40219.json | context_only | Native identity, gene/alias fields, entry/sequence versions, full sequence checksum, all comments and residue features, reference title/identifier metadata, and GO/InterPro/Pfam/Proteomes/PRO/GeneID/SGD cross-references inspected. Other linked resources and exact experimental-stock sequences were not acquired through this response. |
| source-9 | source:uniprot:P39968-json; https://rest.uniprot.org/uniprotkb/P39968.json | context_only | Native identity, gene/alias fields, entry/sequence versions, full sequence checksum, all comments and residue features, reference title/identifier metadata, and GO/InterPro/Pfam/Proteomes/PRO/GeneID/SGD cross-references inspected. Other linked resources and exact experimental-stock sequences were not acquired through this response. |
| source-10 | source:interpro:IPR031430-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR031430/ | context_only | Complete native InterPro JSON read: accession, family type, name, full description, member databases, hierarchy, GO terms, literature metadata, overlaps, counters and representative-structure metadata. Linked studies, alignments and structures were not separately acquired. |
| source-11 | source:interpro:IPR045156-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045156/ | context_only | Complete native InterPro JSON read: accession, family type, name, full description, member databases, hierarchy, GO terms, literature metadata, overlaps, counters and representative-structure metadata. Linked studies, alignments and structures were not separately acquired. |
| source-12 | source:ols:GO0140177-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0140177 | context_only | Complete native OLS response read and compared with the locked GO term: active identity, definition, namespace, synonym scope, definition citations and links. Linked hierarchy endpoints and cited studies were not separately fetched. |
| source-13 | source:ols:GO0140504-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0140504 | context_only | Complete native OLS response read and compared with the locked GO term: active identity, definition, namespace, synonym scope, definition citations and links. Linked hierarchy endpoints and cited studies were not separately fetched. |
| source-14 | source:uniprot-taxonomy:4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Previously fully inspected native response reused unchanged; current catalog identity, native hash, local-object/record/receipt hashes, publication status and required semantic identity fields reverified for lipophagy. No new remote acquisition or independently authenticated stock claimed. |

## Limits And Additional Notes

- One representative LDO–Vac8 branch links protein families, membrane-adaptor activity, microlipophagy and the broader microbial phenotype. Family membership does not establish conserved lipophagy function in every homolog. Contact contributes within the pathway but is insufficient for uptake or degradation. The preserved definition covers source-qualified micro and macro routes; GO:0140504 is a biological process rather than an exact organismal-phenotype mapping. Definition text/source, hierarchy, identifier and PROPOSED status remain unchanged.
- Van Zutphen 2014: complete scientific JATS text and Methods, all twelve PDF pages/seven main figures and all four supplemental PDF pages were inspected. BY4742-derived cultures, nitrogen starvation, carbon conditions and proteolysis-blocked microscopy are distinct assays. Lipid analysis and radio-triolein hydrolysis used isolated/trypsin-treated vacuolar fractions, not purified Atg15. Mutant residual activity and differential TAG/SE results remain explicit; no direct Atg15 neutral-lipid catalytic edge follows. Supplemental puncta are qualitative, and GFP/GAPDH processing is not full lipid mass balance. No exact stock sequences or independent raw-data analysis.
- Maeda 2015: complete accessible primary HTML scientific body and Methods with F2/F3/F5 captions were read. F1/F4 have caption placeholders, and original pixels/PDF/supplemental ZIP were not inspected. BY4741-derived post-diauxic atg15 mutants can have fewer droplets and reduced total TAG/SE through cytosolic Tgl3/Tgl4-associated compensation. Bulk-autophagy and vacuolar-protease genetic interactions, protein localization/abundance and phosphorylation do not prove a direct kinase/proteasome mechanism. HDEL localization is described as data not shown. Cell counts are not automatically biological-replicate counts. Public access is not an open-license grant; rights remain unknown.
- Kagohashi 2023: reused original JATS/PDF with fresh catalog, object, record and publication-receipt verification. Prior complete scientific reading and selected PDF pages 1, 3, 5, 6, 7, 9, 10, 17–21 cover all main/supplemental figure panels. The current reuse does not claim a second complete visual read. Processed Atg15-associated phospholipase activity and autophagic-body membrane disruption differ from neutral-lipid hydrolysis. Figure 5F did not detect TG/CE turnover under that assay; this is not universal absence. Immunopurified eluates and fluorescent substrates differ from the 2014 vacuolar-fraction preparations and radio-triolein assays.
- Alvarez-Guerra 2024: complete searchable scientific main text, all seven main captions, Discussion limitations, STAR Methods and key resources were read through retained web extraction of an indexed institutional in-press PDF. Native PDF download, native publisher HTML and screenshot failed; public Elsevier XML provided core metadata only. This source is a derived extraction, not original PDF bytes. Generated figure descriptions and numerical reconstructions are not verified pixels. In-press pagination is not silently replaced by final journal pages. Supplemental Tables S1–S6/figures, raw data and exact laboratory stocks were not inspected.
- The 2024 contact interpretation combines LDO/Vac8 perturbation, retargeting and GST pull-down from E. coli co-expressing Sumo-Ldo16 residues 50–148 and GST-Vac8. It is not separately purified binary affinity or membrane reconstitution. Artificial Faa4–Vph1 tethering fails to restore uptake. LDO deletion retains late uptake, Vac8 is pleiotropic, tags perturb function, and fragmented ESCRT mutants were excluded from uptake scoring. Thus contact, engulfment and degradation remain distinct. Predicted binding geometry/partner competition and the invagination/neutral-lipid mobilization chemistry remain unresolved. DeltaC98/DeltaC94 and 57 cells/sections discrepancies are extraction-limited; no unverified claim of a native-paper error.
- Whole-cell TAG, droplet-dye inside/outside ratios, free-GFP/GAPDH and PI-negative survival have distinct endpoints; none alone measures complete intravacuolar neutral-lipid flux or CFU. No-lipase TAG background and dga1/lro1 controls improve specificity but do not give a complete synthesis/destruction balance. The represented process-to-trait contribution combines the qualified 2014 degradative evidence with 2024 contact/uptake evidence, without claiming all experiments measured the same construct or condition.
- Reviewed UniProt P40219 is S288c LDO16/OSW5/YMR148W, 148 residues, entry 146/sequence 1; P39968 is S288c VAC8/YEB3/YEL013W, 578 residues, entry 207/sequence 3. Both reference taxon 559292/proteome UP000002311, not exact BY4741/BY4742 assay stocks. P40219-1 Ldo16 and external P40218-1 Ldo45 are distinct sequences. IPR031430 is the broader Osw5 family including LDO16; IPR045156 is the Vac8 family rather than a generic ARM fold. Nine annotated ARM features/eight Pfam matches are not the same counting system as twelve structural repeats. Registry GO annotations citing the same 2024 paper are not independent replication. The qualified canonical example is the 2014 BY4742-derived Faa4-GFP laboratory reporter; original Methods and Figures 1/3 support its conditional phenotype without authenticating the 2024 stock, a natural isolate or exact sequence.
- Fourteen source objects represent four primary studies and seven registry responses: thirteen native representations and one derived web extraction. Three cached objects were freshly reverified. Eleven new excerpt occurrences total five words from the 2014 study, 24 from the 2024 contact study, 15 from Maeda and two from Kagohashi. One Kang legacy quote is unchanged with its historical front-matter XML scope and inconclusive resolver status. Current full-text requests encountered an empty selected cloud prefix, browser-check HTML and publisher 403; no such page was ingested as scientific full text. Failed lookup is not remote absence, and pending publication is not shared.
- The parallel Diep 2024 paper, preprint and author thesis remain discovery leads rather than established graph evidence. Bounded web discovery and retained CBORG budget failures do not establish exhaustive literature or correction/retraction surveillance. No paid research, access-control bypass, author contact, independent sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T070908Z-lipophagy-ldo-vac8-contact
kind: record
repository: culturebotai/TraitMech
title: 'Lipophagy: conditional LDO–Vac8 contact contribution'
started_at: '2026-12-14T05:30:20Z'
finished_at: '2026-12-14T07:09:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Assess an LDO–Vac8 contact contribution while keeping docking, uptake, surface-protein
  processing and lipid degradation distinct.
source:
  git_revision: b1ed1bd2dc408b0a2ed8d3d118c8e914ad11aaea
  state: git_commit
  inputs:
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
    sha256: 51565e46efd81c7518ffc97c96307451c4dc6f703577e953c2acf6249653268a
    role: context
  - path: app/dashboard/priority.json
    sha256: b4f27a7d293c14276b213779ac5edef6b486ba788742004b4b692762e3f4e093
    role: context
  - path: app/discussions/data.js
    sha256: 52afd58d9dddd807b85b0cb31369d631fd3697876713731f1f53761fc03dcfe1
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/lipophagy.yaml
    sha256: bb5929b77d7ad0584b95cdabecee2a3d284f4ebcb6338f9b219a19c151af724d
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
  - path: history/records/lipophagy/2026-12-14T064239Z-codex-e01b2c.yaml
    sha256: 13d1eb2adc7bad17651f187dacdb6697c0b6db3adeed4e2f4d9eadfe38dfe59f
    role: context
  - path: pages/browse.html
    sha256: 10888dffaee424e54f501beabcf68deb0b210b9dab8a9ead5efbee6632e318c7
    role: context
  - path: pages/category/physiology.html
    sha256: 0c1b799247693a943098d24e6783ee2e1d2a042a2aad0e87c26981a88c97ab90
    role: context
  - path: pages/data/traits.json
    sha256: e037fa88874822b05d0f8f8a9e628ec4f6b67ba23df44f37cf9a0e0597dc1f61
    role: context
  - path: pages/traits/physiology/lipophagy.html
    sha256: 100ecc2c61161f25e6b5e307244917f8893315abe8d78bd84b68caea0e57abb6
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 7ac9704fc08437d15ef27e0884ad13d4f46ab31b1adb0d234dffcf9387ac33af
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 61166cb27903883cfb397e08c12cf8eb78593d4aa4da92b9feb76324c872a12e
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 4533e1d85a0fa25577f1d37a24648c08296ecedff69e04f2df0381c39a6581c3
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 58cbc068ca96579bb0799b5ff3620fb0188963191f91dcaae7e864af38540ad1
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: c52b709f85d79338a067c3869393cc0ac38ffc8059d9e5cc8ad9c2c8c23377ed
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: a22efc202005d59c4b7363282e6582d312bea0baad81cfb662d9ed53ffca5af6
    role: context
  - path: research/lipophagy-causal-research-2026-12-14.md
    sha256: d67ed7cbcb131ffaac4f37fbdd750ea2d65ccc2c236360c37e72450ed21a1c7d
    role: context
  - path: research/lipophagy-causal-sources-2026-12-14.json
    sha256: bbf15cc98b2541f4ac075182e4e29b228bac4c553a7b158bdc1446b7e738c872
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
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
- target_id: traitmech:000644
  path: data/traits/physiology/lipophagy.yaml
  label: lipophagy
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, all five nodes/four edges, two protein examples, one
    qualified laboratory canonical example, eleven new excerpt occurrences, unchanged
    legacy evidence, discussions, histories and affected products assessed.
  selection: One whole microbial phenotype record; no graph sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000644
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Original Alvarez-Guerra 2024 pixels, supplemental figures/Tables S1–S6
      and raw data; Maeda original figures/PDF/supplement; all exact stock sequences.
      The 2024 source is derived web extraction.
  - target: Kang full text
    reason: Historical front-matter XML quote retained; fresh browser-check/403/selected-cloud-prefix
      outcomes do not provide full text.
  - target: Other routes and catalytic chemistry
    reason: Other microbial lipophagy routes, universal family function, exact uptake
      machinery and intravacuolar neutral-lipid catalyst are not established.
  - target: Comprehensive surveillance
    reason: Bounded web discovery and retained CBORG budget failures do not establish
      exhaustive literature or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000644
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000644
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000644
  command: uv run --offline python .temp/causal-20261210/inspect_lipoph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000644
  command: uv run --offline python .temp/causal-20261210/verify_lipoph_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fourteen selected objects, actual library receipts and eleven bounded excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000644
  command: uv run --offline python .temp/causal-20261210/verify_lipoph_sources.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000644
  command: uv run --offline python .temp/causal-20261210/check_lipoph_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Two reviewed S288c reference proteins passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000644
  command: uv run --offline python .temp/causal-20261210/run_lipoph_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1091/mbc.e13-08-0448
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3890349.1/PMC3890349.1.xml?md5=e73e1c0cbae7afa45a7c12f8c90da7b8
  accessed_at: '2026-12-14T06:38:19.014549Z'
  support: supports
  summary: Complete original scientific text, Introduction, seven Results subsections,
    Discussion, all seven main figure captions, five Methods subsections and acknowledgments
    read. Original pixels, separate supplement, raw data and stock sequences not inspected.
  snapshot_sha256: 36d13345c5a6b54f47860a90e67b79509277a15cb334bb12ef9953b1d2a88be6
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1091/mbc.e13-08-0448
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3890349.1/PMC3890349.1.pdf?md5=1ad66320bae2c756e26b036509b95559
  accessed_at: '2026-12-14T06:38:19.044270Z'
  support: supports
  summary: All twelve original PDF pages290-301 and all seven main figures visually
    inspected; complete scientific text, Methods and references read. Separate supplement,
    raw data and complete stock sequences not inspected.
  snapshot_sha256: 0047333bbe8ad3d6b257429c29e9c3c840aea2db5b9202063d015472f1ceb2dd
- evidence_id: source-3
  kind: primary_source
  reference: source:lipoph-zutphen2014supp:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3890349.1/supp_E13-08-0448v1_CombinedSupMats.pdf?md5=980147d55c34bff52f142f0d92221461
  accessed_at: '2026-12-14T06:38:19.088927Z'
  support: supports
  summary: 'All four original supplement pages visually inspected: cover, both captions,
    Figure S1 microscopy and Figure S2 blots. Complete extracted text read; no raw
    data or complete stock sequences assessed.'
  snapshot_sha256: e93a5fbc1bd511e82aa68bdb5a612c44ebeeec47bea4480caa35b374c0e981c2
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1080/15548627.2015.1056969
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4590595/
  accessed_at: '2026-12-14T06:38:19.092164Z'
  support: supports
  summary: Native PMC HTML front matter, abstract, complete Introduction, Results,
    Discussion and Methods read, plus available Figure2/3/5 captions and funding/conflicts.
    Figure1/4 captions are placeholders referring to journal pages; original pixels,
    PDF, raw data and linked ZIP supplement were not inspected.
  snapshot_sha256: 96703b38889f5cd6e877d1798d4edcc914ef525d4bb3c03c52125574e1fb293d
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1083/jcb.202306120
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/PMC10622257.1.xml?md5=3a709fe70223ad9d8d8702ce182c88fc
  accessed_at: '2026-12-14T06:38:19.094895Z'
  support: supports
  summary: Previously assessed original Atg15 study reused unchanged. Current catalog
    identity, local original/object/record/receipt hashes and actual publication status
    reverified. Prior complete scientific JATS reading and selected original-panel
    inspection retain their exact scopes; no new full-paper or pixel reread claimed.
  snapshot_sha256: 671e2176450d8d4cb951d532adbc6cd827a4d621813bec9ce2e7d1bf686637ab
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1083/jcb.202306120
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/PMC10622257.1.pdf?md5=6e2f6b6a0072c3e5efdf63bc264507e6
  accessed_at: '2026-12-14T06:38:19.137321Z'
  support: supports
  summary: Previously assessed original Atg15 study reused unchanged. Current catalog
    identity, local original/object/record/receipt hashes and actual publication status
    reverified. Prior complete scientific JATS reading and selected original-panel
    inspection retain their exact scopes; no new full-paper or pixel reread claimed.
  snapshot_sha256: bca082419c36a3465f04844c8120f43bf552f9b674190bf4f05762ef87d8028c
- evidence_id: source-7
  kind: primary_source
  reference: source:lipoph-alvarez2024web:extraction
  locator: https://discovery.ucl.ac.uk/id/eprint/10187477/1/1-s2.0-S1534580724000340-main.pdf
  accessed_at: '2026-12-14T06:38:19.139810Z'
  support: supports
  summary: Read searchable primary-paper Introduction, all Results, Discussion including
    stated limitations, all seven main figure captions, STAR Methods and key resource
    table, acknowledgments/conflicts. Native PDF download and web screenshot failed;
    source is an indexed in-press PDF text extraction. Generated figure descriptions
    and numerical reconstructions are not independently verified pixels. TablesS1-S6,
    supplementary figures, raw data and exact strain stocks were not inspected.
  snapshot_sha256: b0984dce51e501d46c1760a357a628fd72ac6aa164f5854985ac6cf90ea70e44
- evidence_id: source-8
  kind: database
  reference: source:uniprot:P40219-json
  locator: https://rest.uniprot.org/uniprotkb/P40219.json
  accessed_at: '2026-12-14T06:38:19.141049Z'
  support: context_only
  summary: Native identity, gene/alias fields, entry/sequence versions, full sequence
    checksum, all comments and residue features, reference title/identifier metadata,
    and GO/InterPro/Pfam/Proteomes/PRO/GeneID/SGD cross-references inspected. Other
    linked resources and exact experimental-stock sequences were not acquired through
    this response.
  snapshot_sha256: 7d718b249184c0375254d4a8623a124da31fcfc15a67ff4565316943264f6d8f
- evidence_id: source-9
  kind: database
  reference: source:uniprot:P39968-json
  locator: https://rest.uniprot.org/uniprotkb/P39968.json
  accessed_at: '2026-12-14T06:38:19.142149Z'
  support: context_only
  summary: Native identity, gene/alias fields, entry/sequence versions, full sequence
    checksum, all comments and residue features, reference title/identifier metadata,
    and GO/InterPro/Pfam/Proteomes/PRO/GeneID/SGD cross-references inspected. Other
    linked resources and exact experimental-stock sequences were not acquired through
    this response.
  snapshot_sha256: bbfd60666e88a0f395ca01414c1adc49efd284f839780cbd9ad77e33f6879c2b
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR031430-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR031430/
  accessed_at: '2026-12-14T06:38:19.143317Z'
  support: context_only
  summary: 'Complete native InterPro JSON read: accession, family type, name, full
    description, member databases, hierarchy, GO terms, literature metadata, overlaps,
    counters and representative-structure metadata. Linked studies, alignments and
    structures were not separately acquired.'
  snapshot_sha256: a595fdc665a867d5cdaa1549360fbaa13744bb24841ee73e69e1cc806207c9c4
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR045156-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045156/
  accessed_at: '2026-12-14T06:38:19.144611Z'
  support: context_only
  summary: 'Complete native InterPro JSON read: accession, family type, name, full
    description, member databases, hierarchy, GO terms, literature metadata, overlaps,
    counters and representative-structure metadata. Linked studies, alignments and
    structures were not separately acquired.'
  snapshot_sha256: 847a731243feaf5e74b40b8ee44d233aaf11a62c97066d41ae242532cb3ebb6d
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0140177-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0140177
  accessed_at: '2026-12-14T06:38:19.145795Z'
  support: context_only
  summary: 'Complete native OLS response read and compared with the locked GO term:
    active identity, definition, namespace, synonym scope, definition citations and
    links. Linked hierarchy endpoints and cited studies were not separately fetched.'
  snapshot_sha256: 29d7f492590c09e1752e866917961a8f694102d288c0b5ecce28f2ecc8da072c
- evidence_id: source-13
  kind: database
  reference: source:ols:GO0140504-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0140504
  accessed_at: '2026-12-14T06:38:19.147711Z'
  support: context_only
  summary: 'Complete native OLS response read and compared with the locked GO term:
    active identity, definition, namespace, synonym scope, definition citations and
    links. Linked hierarchy endpoints and cited studies were not separately fetched.'
  snapshot_sha256: 9b21fa01e0dfb7ed2a3a7d9e8ef52e92a601308c7ccd988ce3d7662777543821
- evidence_id: source-14
  kind: database
  reference: source:uniprot-taxonomy:4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-14T06:38:19.148616Z'
  support: context_only
  summary: Previously fully inspected native response reused unchanged; current catalog
    identity, native hash, local-object/record/receipt hashes, publication status
    and required semantic identity fields reverified for lipophagy. No new remote
    acquisition or independently authenticated stock claimed.
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
assessments:
- assessment_id: identity
  area: identity
  topic: Cargo-defined degradative phenotype and micro process
  outcome: supported
  summary: The unchanged definition requires degradation, broader than the operational
    uptake readout in the 2024 contact paper. GO:0140504 represents a microautophagy
    process; GO macro conventions do not create an exact phenotype mapping or universal
    route. Droplet storage, cytosolic lipolysis and nuclear-cargo autophagy remain
    distinct.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - source-1
  - source-13
- assessment_id: ldo
  area: graph
  topic: Tested Ldo16 contribution to contact; edge 0
  outcome: supported
  summary: Ldo16 is attached as a tested representative of Osw5 family IPR031430.
    Targeting, truncation and retargeting experiments support membrane-contact function;
    destabilizing substitutions and DeltaC98/DeltaC94 wording limit exact residue
    claims. Family identity does not assert the function of every homolog or equate
    Ldo45 with the 148-residue Ldo16 reference.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - source-7
  - source-8
  - source-10
  - source-12
- assessment_id: vac8
  area: graph
  topic: Vac8 contribution and binding interpretation; edge 1
  outcome: supported
  summary: Vac8 loss/retargeting and GST-Vac8/Sumo-Ldo16 pull-down support the contact
    partner. Proteins were co-expressed in bacterial lysate, not separately purified
    for affinity or membrane reconstitution. Tag perturbation, ARM truncation pleiotropy
    and other Vac8 roles remain explicit. Predicted geometry and partner competition
    are not demonstrated structures or kinetics.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - source-7
  - source-9
  - source-11
- assessment_id: contribution
  area: graph
  topic: Contact contributes within microlipophagy; edge 2
  outcome: supported
  summary: The RO:0002418 edge captures an integrated conditional contribution. Artificial
    Faa4–Vph1 tethering does not restore uptake, and selected ATG mutants preserve
    contacts while reducing uptake. Residual late uptake in LDO mutants and excluded
    fragmented ESCRT genotypes preclude universal necessity or sufficiency. Downstream
    engulfment chemistry remains unresolved.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - source-7
  - source-12
  - source-13
- assessment_id: phenotype
  area: graph
  topic: Qualified degradative route supports phenotype; edge 3
  outcome: supported
  summary: Original 2014 microscopy, vacuolar lipid analysis and fraction assays support
    degradation, with residual mutant activities and separate protein-marker endpoints.
    The 2024 contact/uptake and whole-cell TAG data complement this route without
    independently proving intravacuolar neutral-lipid destruction. Blocked-proteolysis
    images, droplet ratios and free GFP do not equal full cargo flux or mass balance.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-7
- assessment_id: biochemistry
  area: evidence
  topic: Cytosolic compensation and Atg15 substrate limits
  outcome: supported
  summary: Maeda supports compensating Tgl3/Tgl4-associated lipid consumption after
    atg15 loss, without complete direct regulation. Kagohashi supports processed Atg15-associated
    phospholipase activity and membrane disruption, with no TG/CE turnover under its
    selected assay. Its eluates/substrates differ from the 2014 vacuolar-fraction
    assay. No direct Atg15 TAG catalytic edge, universal substrate exclusion or complete
    lipid budget is inferred.
  target_ids:
  - traitmech:000644
  evidence_ids:
  - source-4
  - source-5
  - source-6
  - source-1
- assessment_id: grounding
  area: grounding
  topic: Family identity and distinct reference stocks
  outcome: supported
  summary: 'P40219 entry146/sequence1 and P39968 entry207/sequence3 are reviewed S288c
    references of 148 and 578 residues, taxon559292/proteomeUP000002311; the focused
    live audit passes. IPR031430 and IPR045156 are family-level identities rather
    than generic GO functions, a broad ARM fold or taxon-specific PRO IDs. Native
    checksum/isoform/repeat distinctions remain explicit. The canonical species example
    cites the original 2014 BY4742-derived Faa4-GFP Methods and Figures 1/3: specified
    growth and 8 h nitrogen-starvation reporter assays support a qualified laboratory
    phenotype. It does not authenticate the 2024 stock, a natural isolate, exact sequence
    or complete lipid mass balance.'
  target_ids:
  - traitmech:000644
  evidence_ids:
  - source-8
  - source-9
  - source-10
  - source-11
  - source-14
- assessment_id: provenance
  area: provenance
  topic: Native and derived representations with exact-source checks
  outcome: supported
  summary: 'Fourteen objects comprise thirteen native representations and one derived
    2024 primary-text extraction; three cached objects were freshly reverified. Eleven
    new excerpts pass, while one legacy Kang quote retains historical scope. Actual
    publication counts are {''pending'': 13, ''shared'': 1}; pending is not shared.
    Source-specific access, figure, stock, rights and raw-data limits remain explicit.
    Guarded writing, per-record/repository histories, maintained regeneration, target-scoped
    products and exact-source full QC pass. This is author self-review with PROPOSED
    status retained.'
  target_ids:
  - traitmech:000644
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
findings: []
actions: []
links:
- research/lipophagy-causal-sources-2026-12-14.json
- research/lipophagy-causal-research-2026-12-14.md
- history/records/lipophagy/2026-12-14T064239Z-codex-e01b2c.yaml
limitations:
- One representative LDO–Vac8 branch links protein families, membrane-adaptor activity,
  microlipophagy and the broader microbial phenotype. Family membership does not establish
  conserved lipophagy function in every homolog. Contact contributes within the pathway
  but is insufficient for uptake or degradation. The preserved definition covers source-qualified
  micro and macro routes; GO:0140504 is a biological process rather than an exact
  organismal-phenotype mapping. Definition text/source, hierarchy, identifier and
  PROPOSED status remain unchanged.
- 'Van Zutphen 2014: complete scientific JATS text and Methods, all twelve PDF pages/seven
  main figures and all four supplemental PDF pages were inspected. BY4742-derived
  cultures, nitrogen starvation, carbon conditions and proteolysis-blocked microscopy
  are distinct assays. Lipid analysis and radio-triolein hydrolysis used isolated/trypsin-treated
  vacuolar fractions, not purified Atg15. Mutant residual activity and differential
  TAG/SE results remain explicit; no direct Atg15 neutral-lipid catalytic edge follows.
  Supplemental puncta are qualitative, and GFP/GAPDH processing is not full lipid
  mass balance. No exact stock sequences or independent raw-data analysis.'
- 'Maeda 2015: complete accessible primary HTML scientific body and Methods with F2/F3/F5
  captions were read. F1/F4 have caption placeholders, and original pixels/PDF/supplemental
  ZIP were not inspected. BY4741-derived post-diauxic atg15 mutants can have fewer
  droplets and reduced total TAG/SE through cytosolic Tgl3/Tgl4-associated compensation.
  Bulk-autophagy and vacuolar-protease genetic interactions, protein localization/abundance
  and phosphorylation do not prove a direct kinase/proteasome mechanism. HDEL localization
  is described as data not shown. Cell counts are not automatically biological-replicate
  counts. Public access is not an open-license grant; rights remain unknown.'
- 'Kagohashi 2023: reused original JATS/PDF with fresh catalog, object, record and
  publication-receipt verification. Prior complete scientific reading and selected
  PDF pages 1, 3, 5, 6, 7, 9, 10, 17–21 cover all main/supplemental figure panels.
  The current reuse does not claim a second complete visual read. Processed Atg15-associated
  phospholipase activity and autophagic-body membrane disruption differ from neutral-lipid
  hydrolysis. Figure 5F did not detect TG/CE turnover under that assay; this is not
  universal absence. Immunopurified eluates and fluorescent substrates differ from
  the 2014 vacuolar-fraction preparations and radio-triolein assays.'
- 'Alvarez-Guerra 2024: complete searchable scientific main text, all seven main captions,
  Discussion limitations, STAR Methods and key resources were read through retained
  web extraction of an indexed institutional in-press PDF. Native PDF download, native
  publisher HTML and screenshot failed; public Elsevier XML provided core metadata
  only. This source is a derived extraction, not original PDF bytes. Generated figure
  descriptions and numerical reconstructions are not verified pixels. In-press pagination
  is not silently replaced by final journal pages. Supplemental Tables S1–S6/figures,
  raw data and exact laboratory stocks were not inspected.'
- The 2024 contact interpretation combines LDO/Vac8 perturbation, retargeting and
  GST pull-down from E. coli co-expressing Sumo-Ldo16 residues 50–148 and GST-Vac8.
  It is not separately purified binary affinity or membrane reconstitution. Artificial
  Faa4–Vph1 tethering fails to restore uptake. LDO deletion retains late uptake, Vac8
  is pleiotropic, tags perturb function, and fragmented ESCRT mutants were excluded
  from uptake scoring. Thus contact, engulfment and degradation remain distinct. Predicted
  binding geometry/partner competition and the invagination/neutral-lipid mobilization
  chemistry remain unresolved. DeltaC98/DeltaC94 and 57 cells/sections discrepancies
  are extraction-limited; no unverified claim of a native-paper error.
- Whole-cell TAG, droplet-dye inside/outside ratios, free-GFP/GAPDH and PI-negative
  survival have distinct endpoints; none alone measures complete intravacuolar neutral-lipid
  flux or CFU. No-lipase TAG background and dga1/lro1 controls improve specificity
  but do not give a complete synthesis/destruction balance. The represented process-to-trait
  contribution combines the qualified 2014 degradative evidence with 2024 contact/uptake
  evidence, without claiming all experiments measured the same construct or condition.
- Reviewed UniProt P40219 is S288c LDO16/OSW5/YMR148W, 148 residues, entry 146/sequence
  1; P39968 is S288c VAC8/YEB3/YEL013W, 578 residues, entry 207/sequence 3. Both reference
  taxon 559292/proteome UP000002311, not exact BY4741/BY4742 assay stocks. P40219-1
  Ldo16 and external P40218-1 Ldo45 are distinct sequences. IPR031430 is the broader
  Osw5 family including LDO16; IPR045156 is the Vac8 family rather than a generic
  ARM fold. Nine annotated ARM features/eight Pfam matches are not the same counting
  system as twelve structural repeats. Registry GO annotations citing the same 2024
  paper are not independent replication. The qualified canonical example is the 2014
  BY4742-derived Faa4-GFP laboratory reporter; original Methods and Figures 1/3 support
  its conditional phenotype without authenticating the 2024 stock, a natural isolate
  or exact sequence.
- 'Fourteen source objects represent four primary studies and seven registry responses:
  thirteen native representations and one derived web extraction. Three cached objects
  were freshly reverified. Eleven new excerpt occurrences total five words from the
  2014 study, 24 from the 2024 contact study, 15 from Maeda and two from Kagohashi.
  One Kang legacy quote is unchanged with its historical front-matter XML scope and
  inconclusive resolver status. Current full-text requests encountered an empty selected
  cloud prefix, browser-check HTML and publisher 403; no such page was ingested as
  scientific full text. Failed lookup is not remote absence, and pending publication
  is not shared.'
- The parallel Diep 2024 paper, preprint and author thesis remain discovery leads
  rather than established graph evidence. Bounded web discovery and retained CBORG
  budget failures do not establish exhaustive literature or correction/retraction
  surveillance. No paid research, access-control bypass, author contact, independent
  sign-off, PR or merge is claimed.
tags:
- microbiology
- budding-yeast
- lipophagy
- LDO
- Vac8
- primary-evidence
```
