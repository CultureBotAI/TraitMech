# Photolithotrophic: sulfur and iron donor mechanisms

- Review: 20261212T212703Z-photolithotrophic-sulfur-iron-donors
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T20:47:28Z
- Finished UTC: 2026-12-12T21:27:03Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess two representative inorganic-donor mechanisms, distinguishing native growth and processing from recombinant, membrane-fraction and reconstituted electron-transfer assays. Unmeasured native handoffs and energy/carbon budgets remain explicit.

## Scope And Provenance

Complete representative sulfur and iron graphs, identity, canonical examples, protein references, evidence, discussion, history and affected generated products.

Selection: One complete physiology record, not sampled edges or a bulk cohort.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 41fe48cb766a7f4c2481a7948f4d9d1262ec32c4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000658 | data/traits/physiology/photolithotrophic.yaml | maintained | photolithotrophic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000658 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000658 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1000658 | Public inputs match the exact committed regular-file blobs. |
| derived-products | passed | True | METPO:1000658 | Both graph/search representations agree with the record; definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | METPO:1000658 | Fourteen selected source objects and immutable local library records verified; publication pending is not shared. |
| candidate-science | passed | True | METPO:1000658 | Forty-four exact evidence occurrences and complete graph, predicate, snippet, anchor and grounding audits passed. The prior reused-snippet finding is retained with its corrected candidate. |
| focused-uniprot | passed | True | METPO:1000658 | Q8KAY0, Q8KG51, Q8KDG3 and A1EBT4 passed the maintained live audit; component references do not authenticate historical experimental stocks. |

## Scientific And Domain Assessments

### Light energy and inorganic donors

identity: supported. Targets: METPO:1000658.

The unchanged broad identity separates light energy from inorganic electron donors. Chlorobaculum sulfide growth and TIE-1 iron phototrophy support representative canonical examples. CO2 assimilation in TIE-1 does not make autotrophy a universal requirement. Removing the prior cyanobacterial example does not establish incapability; the historical definition citation is retained without a new full-source review.

### SQR activity with a surrogate quinone

graph: supported. Targets: METPO:1000658.

CT0117 and CT1087 support the functional SQR node as distinct component examples. Anaerobic native and recombinant membrane-fraction assays measure sulfide-dependent decyl-ubiquinone reduction; they are neither purified-enzyme turnover nor native quinone-specificity measurements. CT0876 is assay-negative and is excluded as a positive example. No universal sulfur product, exact balanced reaction, SQR-to-PscC handoff or native sulfide-to-NADPH chain is inferred.

### Dose-dependent yield and separate growth-rate endpoints

evidence: supported. Targets: METPO:1000658.

CT1087 and double CT0117/CT1087 transposon mutants lose growth at different sulfide thresholds, while thiosulfate growth remains. Yield is distinct from doubling time measured where growth occurs. No complementation was performed, so polar or secondary effects are not fully excluded. Residual low-sulfide growth may involve other enzymes/acceptors or thiosulfate formed in the medium; expression alone does not establish a positive alternative route or regulatory pathway. Fractionation supports membrane association without proving exact orientation.

### Ferredoxin transfer and the heterologous FNR endpoint

graph: supported. Targets: METPO:1000658.

The purified Chlorobaculum reaction-center/ferredoxin system uses spinach FNR, NADP, ascorbate and DCPIP under illumination. Its coupled reduction endpoint does not identify native FNR or measure native NADPH, ATP, carbon fixation or growth. PscA is a component, not the complete reaction center. Abstract-level FMO-RC architecture is distinguished from inspected functional assays. FdA/B gene assignments conflict within the manuscript, and the FdC/D relationship remains unresolved.

### Native PioAB processing and separate redox assays

graph: supported. Targets: METPO:1000658.

The retained TIE-1 realization distinguishes native PioA processing and PioAB-dependent iron oxidation from purified alkaline PioAC redox capacity and reconstituted PioC/cytochrome-c2 reaction-center donation. The mature PioA region is 298 residues, 243-540, after cleavage at Val242/Ala243; processing protease and chronology remain unresolved. PioC potential at pH9 and relaxation describe their assay conditions, not a universal intrinsic rate. Direct PioA-to-PioC transfer is unmeasured. The 2007/2019 PioB discrepancy and inconclusive CycA FeII-growth result remain explicit. Electrode uptake is not FeII flux, and operational FeII pools do not identify ferric mineral products.

### Reference components and experimental construct limits

grounding: supported. Targets: METPO:1000658.

Q8KG51/CT0117 and Q8KDG3/CT1087 are unreviewed TLS entry112/sequence1 references of 485 and 390 residues. Primary functional evidence is separate from registry prediction status. Locus/taxon correspondence does not prove old NP-to-current-WP sequence equivalence or authenticate WT2321 and recombinant stocks. Q8KAY0 is a PscA component reference. A1EBT4 is a 94-residue PioC precursor with NMR6XYV linked to the recombinant 54-residue fragment41-94. PioA remains a sequence reference without a qualifying example route; accessions do not confer the trait.

### Representative graph coverage without unsupported bridges

completeness: supported. Targets: METPO:1000658.

All 35 edges are assessed. Functional protein classes and incident light retain reviewed local identities where available ontology terms are broader or describe emission quality. Shared mapping owners and the ontology lock are preserved. Carbon-fixation and CO2 terms provide identities without a specific measured cycle. Separate native and reconstituted studies do not form one matched donor-to-ATP/carbon budget. Direct photosynthesis-to-biomass and universal sulfide-to-elemental-sulfur shortcuts were removed.

### Retained sources, guarded write and validated products

provenance: supported. Targets: METPO:1000658.

Fourteen selected source objects and immutable local library records plus forty-four exact evidence occurrences are retained with source-specific access limits. The initial candidate reused one quotation; a distinct exact excerpt fixed the second candidate without changing validators or baselines. A preparation-helper import error occurred before commands and was resolved with an external wrapper preserving the frozen helper. Maintained preparation, focused protein checks, product checks and full source-commit QC passed. Publication remains pending. CBORG budget and Elsevier failures were respected without policy changes or retries; no paid research, independent review or status promotion is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1128/JB.01154-08; https://journals.asm.org/doi/full/10.1128/jb.01154-08 | supports | Publisher HTML text extracted through the OpenAI web tool: all lines73-280 covering identity, complete abstract, Introduction, Methods, Results, Discussion, five figure captions and Tables1-2 were read. No original HTML/PDF, figure pixels, supplementary primer table, external media protocols or raw data were acquired or reanalysed. The extraction is a provider artifact, not a native original. PDF text was seen as an access lead only and is not selected evidence; its comparison-symbol encoding differs from the HTML. |
| source-2 | source:uniprot:taxon194439-sqr-search-json-20261212; https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A194439%29+AND+%28%28gene%3ACT0117%29+OR+%28gene%3ACT1087%29+OR+%28gene%3ACT0876%29%29&amp;format=json&amp;size=25 | context_only | All three native query results inspected for accession/status, organism/locus, entry/sequence version, complete sequence/checksum, protein-existence level, domain features, references and cross-references. The exact-locus query is bounded and does not establish an exhaustive inventory of sulfur enzymes. No external RefSeq sequence, structure or genome paper was acquired through this registry. |
| source-3 | DOI:10.1073/pnas.2216734120; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A36693097+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Native MED identity, DOI/PMID/PMCID, authors, date, journal, open-access flag, full-text link metadata and complete abstract inspected. No full Methods, figure pixels, supplements, map quality, model coordinates or transfer kinetics were inspected. Structural claims are author reports at abstract level; energy-transfer and donor-function statements are background context rather than newly inspected functional measurements. |
| source-4 | DOI:10.1016/S0005-2728(00)00245-0; https://kanazawa-u.repo.nii.ac.jp/record/10206/files/SC-PR-SEO-T-BBA%202001.pdf | supports | All 23 pages of the official university repository manuscript were visually inspected: repository cover, title, summary, introduction, complete Methods/Results/Discussion, references, all four figures with captions, and both tables. Layout text extraction was cross-checked against page pixels. This is an author manuscript, not an inspected publisher version of record. Original raw data and referenced papers were not inspected through this source; no independent reanalysis was performed. |
| source-5 | source:uniprot:Q8KAY0-json; https://rest.uniprot.org/uniprotkb/Q8KAY0.json | context_only | Inspected native accession/status, protein name, taxon/strain, CT2020 locus, versions, sequence length, protein-existence level, Proteomes/InterPro/KEGG/PDB cross-references and the Xie 2023 DOI/PMID-to-7Z6Q citation link. No raw structure, residue-level construct comparison or independent whole-sequence experimental validation was performed. |
| source-6 | DOI:10.1128/JB.00776-06; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:17189359%20AND%20SRC:MED&amp;resultType=core&amp;format=json | supports | Native MED identity, DOI/PMID/PMCID, authors, online2006 and print2007 dates, OA flag and complete abstract read. Full Methods, figures, supplements, quantitative assay conditions and sequence accessions were unavailable. This source supports bounded genetic necessity and complementation, not a directly measured molecular electron-transfer chain or experimentally resolved localization. |
| source-7 | doi:10.1128/mbio.02668-19; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6831781/fullTextXML | supports | Read native identity, authors (excluding editor Komeili), both abstracts, Introduction, all Results/Discussion s2.1-s2.9, all main Methods s3, main figure captions, inline supplementary captions and bibliography entries33/34/52/60. Figure pixels, supplementary file bodies/tables/Methods and raw data were not inspected. |
| source-8 | DOI:10.1128/JB.00843-13; https://journals.asm.org/doi/pdf/10.1128/jb.00843-13 | supports | Reviewed publisher HTML identity/complete abstract/introduction/initial Methods and web-tool PDF text excerpts covering main article through Discussion and Figure7 caption (p850-857), plus selected bibliography. The tool labels PDF output rewritten summary/extraction and contains encoding defects; it is not a locally acquired original PDF or exact numeric-table transcription. Both screenshot requests supplied no inspectable pixels, so figure pixels, SI and raw data are unreviewed. Quote anchors will be limited to independently read publisher HTML; mechanistic qualifications use bounded extracted main-text context. |
| source-9 | doi:10.1111/febs.15615; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Ffebs.15615 | supports | Read original PDF identity/abstract/database statement (p3010), PioC introduction and initial results(p3012), complete results continuation/figures1-4(p3013-3017), all main Methods(p3017-3018), and selected bibliography77. Visually inspected PDF pages1,4,5,6,7,8,9; page3 via extracted text. General methodological introduction onp3011, full bibliography, supporting files and raw NMR data were not fully reviewed. Native UniProt independently links NMR6XYV to this DOI and chain41-94. |
| source-10 | source:uniprot:A1EBT4-json; https://rest.uniprot.org/uniprotkb/A1EBT4.json | context_only | Read native protein/taxon identity, versions, existence level,94aa sequence, PDB methods/chains, citation DOI/PMID and directPDB evidence links, comments, signal/chain/domain/binding features. Functional rule-derived annotations are distinguished from primary experimental evidence. |
| source-11 | source:uniprot:photoferro-rpal0817-search-json; https://rest.uniprot.org/uniprotkb/search?query=Rpal_0817&amp;format=json&amp;size=500 | context_only | Read complete returned entry identity, taxonomy, entry/sequence versions, protein name, sequence, cross-reference database list and selected exact KEGG/EMBL/InterPro mappings and features. Search-result identity is supported; no global protein-absence claim. |
| source-12 | source:ols:GO0015977-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms | context_only | Native cached identity, definition and active state re-read; original retrieval timestamp preserved, object/record/receipt hashes reverified. General carbon-fixation process identity, without asserting a specific cycle or measured flux in TIE-1. |
| source-13 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native cached identity, definition and active state re-read; original retrieval timestamp preserved, object/record/receipt hashes reverified. CO2 formula and neutral charge distinguish carbon dioxide from bicarbonate; this is not a measured intracellular speciation claim. |
| source-14 | source:obo:pato-2025-05-14-obo; https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo | context_only | Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717 stanza was read for identifier, label, definition, parent and obsolete flag; no manual review of all terms is claimed. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off, paid research, delegation, PR, merge or mapping-status promotion.
- The broad definition, its historical review citation, identifier, hierarchy, related synonym and REVIEWED disposition remain. The old definition review is not newly authenticated. Carbon fixation in the represented TIE-1 realization is not imposed on all photolithotrophs. Oxygenic and other inorganic-donor mechanisms are outside these representative graphs; removal of the prior cyanobacterial canonical example does not imply incapability.
- The sulfur graph combines explicitly separate WT2321 growth, native/recombinant membrane SQR assays, purified reaction-center/ferredoxin reconstitution with spinach FNR, and abstract-level FMO-RC architecture. No complete experimentally reconstituted sulfide-to-native-NADPH chain or matched ATP/carbon budget is claimed.
- Chan 2009 was inspected through preserved publisher HTML extraction covering the complete main text, Methods, five figure captions and two tables. Original files, figure pixels, supplementary primer table and external media protocols were not acquired. Native XML returned HTTP500 with metadata but no body retained; native PMC supplied an unexecuted browser challenge, and publisher HTTP403 body was retained. Web PDF text was an access lead, not selected evidence; its date and comparison-symbol extraction conflicts are not silently resolved.
- SQR assays use surrogate decyl-ubiquinone and membrane fractions, not purified enzymes or measured native quinone specificity. Transposon phenotypes lack complementation; growth yield and rate remain distinct. Low-sulfide residual growth has unresolved enzyme/acceptor and thiosulfate explanations. Expression does not identify a regulator, and fractionation does not prove exact membrane orientation. No universal sulfur product or complete balanced reaction is assigned.
- Q8KG51/CT0117 and Q8KDG3/CT1087 are unreviewed TLS references, both entry112/sequence1, with 485 and 390 residues respectively and proteome UP000001007. Their native annotation confidence is separate from primary functional evidence. Q8KE17/CT0876 is not a positive enzyme example. Locus/taxon correspondence is verified without claiming historical NP-to-current-WP sequence equivalence or authenticated WT2321/transposon/His-tagged constructs.
- The Xie 2023 complete native abstract supports reported FMO-RC architecture and PscA context. Full Methods, figure pixels, maps, coordinates, supplements and detailed transfer kinetics were not inspected. Q8KAY0 entry101/sequence1 is an unreviewed TLS PscA component with a verified proteome, not the complete complex or proof of identical historical preparations.
- All 23 pages of the Seo official repository author manuscript, figures and tables were previously visually inspected; the exact original and rendered text were reverified for reuse. Its coupled NADP-reduction assay uses spinach FNR, ascorbate and DCPIP under anaerobic illumination. It does not identify the native FNR, native NADPH/ATP flux or growth. FdA/B gene assignments conflict between Summary and Results, and the FdC/D relationship remains unresolved. The publisher version and raw data were not inspected.
- The iron graph reuses the source-verified TIE-1 mechanism. Native PioA processing/growth, recombinant alkaline PioAC redox capacity and reconstituted PioC/cytochrome c2 membrane assays are distinct. No complete PioA-to-PioC handoff, identified processing protease, atomic conduit geometry, native assembly chronology or measured native PioC cleavage site is claimed.
- The 2007/2019 PioB activity difference is retained without inventing its cause. CycA loss on FeII did not give a conclusive growth result in Bird 2014. PioC 450 mV is a pH9 measurement, and its relaxation describes equilibration rather than an intrinsic transfer rate. Assayed FeII preparations are not measured free-ion activities, ferric mineral phases or complete product balances; electrode uptake is not FeII flux.
- Jiao 2007 was inspected as a complete native abstract; Bird 2014 as publisher HTML and web-extracted PDF text with encoding and original-file limits. Gupta 2019 native main text/captions were inspected without figure pixels or SI. The original licensed Trindade 2021 PDF had selected scientific pages/figures and all main Methods inspected, without SI or raw NMR data. Reuse preserves those original limits.
- PioC A1EBT4 entry111/sequence1 is a 94-residue precursor reference with experimentally linked NMR 6XYV, whose 54-residue recombinant fragment maps to residues41-94. PioA remains a reference-sequence mapping without a qualifying example route. Protein accessions identify component examples; they do not confer the trait or establish universal gene sufficiency.
- Functional enzyme and complex classes remain reviewed label-only where native families are broader or instance-specific. Incident light is reviewed locally without the emission-quality PATO identity. Shared mapping owners and the locked ontology snapshot are preserved. Reference carbon-fixation and CO2 identities do not establish a specific cycle or measured cellular flux.
- 14 selected source objects and immutable local library records verified; 14 publication receipts pending. Pending is not shared. Empty local catalogs and generic retrieval failures do not establish remote absence. Original extraction responses, native registry bodies, lookup snapshots and available failed responses are retained privately.
- The initial candidate exposed one reused-quotation warning. A distinct exact excerpt corrected it in a second private candidate; the first draft and audit remain, and neither validator nor baseline changed. Prior CBORG Tavily/Valency/Context7 budget failures and Elsevier429 were respected without retries, and no library limits, timeouts or pinned implementation changed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T212703Z-photolithotrophic-sulfur-iron-donors
kind: record
repository: culturebotai/TraitMech
title: 'Photolithotrophic: sulfur and iron donor mechanisms'
started_at: '2026-12-12T20:47:28Z'
finished_at: '2026-12-12T21:27:03Z'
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
summary: Assess two representative inorganic-donor mechanisms, distinguishing native
  growth and processing from recombinant, membrane-fraction and reconstituted electron-transfer
  assays. Unmeasured native handoffs and energy/carbon budgets remain explicit.
source:
  git_revision: 41fe48cb766a7f4c2481a7948f4d9d1262ec32c4
  state: git_commit
  inputs:
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 9d27b52376a6b983fa02a4f38aeba5f59ed1a74fed5d4dbe51c9f161c5e1baa6
    role: context
  - path: app/dashboard/priority.json
    sha256: 82fdc01961ba6eede055088284a76865f91922e3e6b13037d56aeb84e9e76dd8
    role: context
  - path: app/discussions/data.js
    sha256: 709741fe66f0f8c95ff046b3df05d4d8bda62d67ace54cae29592297ac3351d0
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/anoxygenic_photosynthesis.yaml
    sha256: 58dec8d6dcd9ed469638caa3c298ead876ecd06745e13079b253566c27601625
    role: context
  - path: data/traits/metabolism/oxygenic_photosynthesis.yaml
    sha256: 4ea59c7a2af2df539a95435bf533f42ee424715d8c5da6048cc9cd3de2d2f54a
    role: context
  - path: data/traits/metabolism/photoferrotrophy.yaml
    sha256: 7935bf34f56322feac99bb152aa1db0d80d1645e9575ae893027b72ecadcd49e
    role: context
  - path: data/traits/physiology/photolithoautotrophic.yaml
    sha256: 7037bfe157af8fe3f8a2117199ee239adc89ecd81fb109fd792b9f83c06ad4f8
    role: context
  - path: data/traits/physiology/photolithotrophic.yaml
    sha256: 0072e65e926039b1310cc37c1424ae705f5ab580c4e8024c9a9cc6d3b1e93daa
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
  - path: history/records/photolithotrophic/2026-12-12T210706Z-codex-585d9a.yaml
    sha256: 80d30f75cfbef287db34c6d5a6fa9f5fdfc26ee280e3a88c90eccd281e45666a
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: mappings/trait_exact_match_review.tsv
    sha256: 448450df495cc65e8dcbe419ba6d761d0beb0fe01a9ae3130316102290324f2d
    role: context
  - path: pages/browse.html
    sha256: 3632d388cc8038bc518c23582f245c78728fe10aef2b1cfc535f0d9a727f5cb6
    role: context
  - path: pages/category/physiology.html
    sha256: 9e8297e2fcfa54c49788405ef5672da76d3011cba0011180a775116cb90d7c30
    role: context
  - path: pages/data/traits.json
    sha256: fb2f5d8665e32e676d623ff57a0837a0bfa3abb228f5dc76f26f720384d980aa
    role: context
  - path: pages/traits/physiology/photolithotrophic.html
    sha256: f3851447fa7088985b978460f3fc7666ef3cfc847a41270b463d45ccec50bcba
    role: context
  - path: proposals/metpo_traitmech_v3/metpo_proposal_classes_robot.tsv
    sha256: 1a1cc789782cfae195c1fc81ddaf848d06d162c7434d94cceb66838de98ab6fa
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 323039d54028bddc3145d49f9a6d1210d959407f0f60890c96108a6fb89cdbd3
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8d35de6beafb615e032505bf2ced888b60ca9e72f9f08159532556858444f1d4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f675997655bdbaa3d0391ee313b47d3b0ea2a8aa60ed2a1c10fd23c0acb5c9bc
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 182e5210497ca9415479a245480fb4db0421717157128b526903a625a56f2e9c
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 0eab6617fae590b2593676a8c79de8a8e47a4bc14dfb648ef1e12ef7e7de1e0b
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: fbe2bd412de7ef5893253a70a36828ddc1b7215eddb54a6d06a001c2597c1afb
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: db1bae23fdf15e2e7c494ef3455a51a0695af144e83bb5c7a8463059bf7883f9
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 44b6f6c9deda0c0ddea6d6fe5bda06e695e3295a6cb21f0b020d291ca20679f4
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cc5a797608145c8483fdcaf19fd7b1561e6456dc8e4b72c36d00866dce41b88c
    role: context
  - path: research/anoxygenic-photosynthesis-causal-sources-2026-12-12.json
    sha256: e6e27648dde8361661ee48f785b9dbfdabcb1df51e5d287b8402ed92bc22a3b5
    role: context
  - path: research/oxygenic-photosynthesis-causal-sources-2026-12-12.json
    sha256: a8988fe8693a967eceb5769ecdbf9b8d779fa0f2a1226a8c6414264869af082f
    role: context
  - path: research/photoferrotrophy-causal-research-2026-12-12.md
    sha256: 09013f158fcfba5a84f08e491a2db32e013c3b85a7c01edd27d089e90d692b14
    role: context
  - path: research/photoferrotrophy-causal-sources-2026-12-12.json
    sha256: 678cae8adf07e91d93060f52ee2519d3913d0398a4743381bfef1203ba604176
    role: context
  - path: research/photolithotrophic-causal-research-2026-12-12.md
    sha256: f824cbc5d5f12e5901b236b0b2d1551e918a93de0d64c95101df4f326bf7a9bd
    role: context
  - path: research/photolithotrophic-causal-sources-2026-12-12.json
    sha256: 2f0a38bac495b36a03199bd69b5f7326cd6e1e3f56ffe1774f040f5ed81d0dcc
    role: context
  - path: research/traits/physiology/photolithoautotrophic-deep-research-falcon.md
    sha256: c3dfe6a061f379f8e8060949511458de304359d47a136bfda1174e59b55a9d4d
    role: context
  - path: research/traits/physiology/photolithotrophic-deep-research-falcon.md
    sha256: f719d4f4264e011ed3555dbaf7ad8459c00690289ab9daba37b942294262738a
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
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: METPO:1000658
  path: data/traits/physiology/photolithotrophic.yaml
  label: photolithotrophic
  kind: maintained
  ownership_note: Authorized guarded curation of one physiology record; broad definition,
    historical definition citation, identifier, hierarchy and REVIEWED disposition
    retained.
scope:
  description: Complete representative sulfur and iron graphs, identity, canonical
    examples, protein references, evidence, discussion, history and affected generated
    products.
  selection: One complete physiology record, not sampled edges or a bulk cohort.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000658
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other photolithotrophic implementations
    reason: Oxygenic and other inorganic-donor routes are outside these representative
      graphs; CO2 assimilation is not imposed on all photolithotrophs.
  - target: Uninspected source material
    reason: Access limits differ by source, including abstract-only papers, figure
      pixels, supplementary materials and raw data. The historical definition review
      was not newly authenticated.
  - target: Global mapping owners
    reason: Local grounding decisions preserve shared owners and the locked ontology
      snapshot.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000658
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - METPO:1000658
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public inputs match the exact committed regular-file blobs.
  target_ids:
  - METPO:1000658
  command: uv run --offline python .temp/causal-20261210/inspect_plith_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Both graph/search representations agree with the record; definition indexes,
    unrelated protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - METPO:1000658
  command: uv run --offline python .temp/causal-20261210/verify_plith_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fourteen selected source objects and immutable local library records verified;
    publication pending is not shared.
  target_ids:
  - METPO:1000658
  command: uv run --offline python .temp/causal-20261210/verify_plith_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Forty-four exact evidence occurrences and complete graph, predicate, snippet,
    anchor and grounding audits passed. The prior reused-snippet finding is retained
    with its corrected candidate.
  target_ids:
  - METPO:1000658
  command: uv run --offline python .temp/causal-20261210/check_plith_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Q8KAY0, Q8KG51, Q8KDG3 and A1EBT4 passed the maintained live audit; component
    references do not authenticate historical experimental stocks.
  target_ids:
  - METPO:1000658
  command: uv run --offline python .temp/causal-20261210/run_plith_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1128/JB.01154-08
  locator: https://journals.asm.org/doi/full/10.1128/jb.01154-08
  accessed_at: '2026-12-12T20:56:27.237606Z'
  support: supports
  summary: 'Publisher HTML text extracted through the OpenAI web tool: all lines73-280
    covering identity, complete abstract, Introduction, Methods, Results, Discussion,
    five figure captions and Tables1-2 were read. No original HTML/PDF, figure pixels,
    supplementary primer table, external media protocols or raw data were acquired
    or reanalysed. The extraction is a provider artifact, not a native original. PDF
    text was seen as an access lead only and is not selected evidence; its comparison-symbol
    encoding differs from the HTML.'
  snapshot_sha256: 2eb1b5df082957a6387b3da37053c9db224accf74789cacf48ab2b577b724b09
- evidence_id: source-2
  kind: database
  reference: source:uniprot:taxon194439-sqr-search-json-20261212
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A194439%29+AND+%28%28gene%3ACT0117%29+OR+%28gene%3ACT1087%29+OR+%28gene%3ACT0876%29%29&format=json&size=25
  accessed_at: '2026-12-12T20:56:27.238504Z'
  support: context_only
  summary: All three native query results inspected for accession/status, organism/locus,
    entry/sequence version, complete sequence/checksum, protein-existence level, domain
    features, references and cross-references. The exact-locus query is bounded and
    does not establish an exhaustive inventory of sulfur enzymes. No external RefSeq
    sequence, structure or genome paper was acquired through this registry.
  snapshot_sha256: 446595f66199e13c64eff3471e39d6ea1819257645443155399dbd1330852042
- evidence_id: source-3
  kind: primary_source
  reference: DOI:10.1073/pnas.2216734120
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A36693097+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T20:56:27.238986Z'
  support: supports
  summary: Native MED identity, DOI/PMID/PMCID, authors, date, journal, open-access
    flag, full-text link metadata and complete abstract inspected. No full Methods,
    figure pixels, supplements, map quality, model coordinates or transfer kinetics
    were inspected. Structural claims are author reports at abstract level; energy-transfer
    and donor-function statements are background context rather than newly inspected
    functional measurements.
  snapshot_sha256: 0c15b6ecf429fdf0fbd264d8b55c5cff4907b2633316147f017f73a08cc3d119
- evidence_id: source-4
  kind: primary_source
  reference: DOI:10.1016/S0005-2728(00)00245-0
  locator: https://kanazawa-u.repo.nii.ac.jp/record/10206/files/SC-PR-SEO-T-BBA%202001.pdf
  accessed_at: '2026-12-12T20:56:27.240717Z'
  support: supports
  summary: 'All 23 pages of the official university repository manuscript were visually
    inspected: repository cover, title, summary, introduction, complete Methods/Results/Discussion,
    references, all four figures with captions, and both tables. Layout text extraction
    was cross-checked against page pixels. This is an author manuscript, not an inspected
    publisher version of record. Original raw data and referenced papers were not
    inspected through this source; no independent reanalysis was performed.'
  snapshot_sha256: baa03e9f9d1aa20a409afd2b52dd5355c864d25c2511d5a7769dfec938ea3066
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q8KAY0-json
  locator: https://rest.uniprot.org/uniprotkb/Q8KAY0.json
  accessed_at: '2026-12-12T20:56:27.241638Z'
  support: context_only
  summary: Inspected native accession/status, protein name, taxon/strain, CT2020 locus,
    versions, sequence length, protein-existence level, Proteomes/InterPro/KEGG/PDB
    cross-references and the Xie 2023 DOI/PMID-to-7Z6Q citation link. No raw structure,
    residue-level construct comparison or independent whole-sequence experimental
    validation was performed.
  snapshot_sha256: be720459fdce66e99e8a6e3950dcf729aec67db9bc5a04d51ea99dc24ef0cdae
- evidence_id: source-6
  kind: primary_source
  reference: DOI:10.1128/JB.00776-06
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:17189359%20AND%20SRC:MED&resultType=core&format=json
  accessed_at: '2026-12-12T20:56:27.242289Z'
  support: supports
  summary: Native MED identity, DOI/PMID/PMCID, authors, online2006 and print2007
    dates, OA flag and complete abstract read. Full Methods, figures, supplements,
    quantitative assay conditions and sequence accessions were unavailable. This source
    supports bounded genetic necessity and complementation, not a directly measured
    molecular electron-transfer chain or experimentally resolved localization.
  snapshot_sha256: 55ac2fea6c4ae0e6f0bcb672a97e3523152dc9ff42e6ad50b60bd59a2d8f9384
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/mbio.02668-19
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6831781/fullTextXML
  accessed_at: '2026-12-12T20:56:27.244029Z'
  support: supports
  summary: Read native identity, authors (excluding editor Komeili), both abstracts,
    Introduction, all Results/Discussion s2.1-s2.9, all main Methods s3, main figure
    captions, inline supplementary captions and bibliography entries33/34/52/60. Figure
    pixels, supplementary file bodies/tables/Methods and raw data were not inspected.
  snapshot_sha256: 668aebfba65266e256e58a4a7a62d4a618d3dab4362607ec8b01f10be6dae850
- evidence_id: source-8
  kind: primary_source
  reference: DOI:10.1128/JB.00843-13
  locator: https://journals.asm.org/doi/pdf/10.1128/jb.00843-13
  accessed_at: '2026-12-12T20:56:27.245042Z'
  support: supports
  summary: Reviewed publisher HTML identity/complete abstract/introduction/initial
    Methods and web-tool PDF text excerpts covering main article through Discussion
    and Figure7 caption (p850-857), plus selected bibliography. The tool labels PDF
    output rewritten summary/extraction and contains encoding defects; it is not a
    locally acquired original PDF or exact numeric-table transcription. Both screenshot
    requests supplied no inspectable pixels, so figure pixels, SI and raw data are
    unreviewed. Quote anchors will be limited to independently read publisher HTML;
    mechanistic qualifications use bounded extracted main-text context.
  snapshot_sha256: 5d306ca01a99e4c0753df391989151ec73ebf86f73cd10289182351effa0649b
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1111/febs.15615
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Ffebs.15615
  accessed_at: '2026-12-12T20:56:27.254632Z'
  support: supports
  summary: Read original PDF identity/abstract/database statement (p3010), PioC introduction
    and initial results(p3012), complete results continuation/figures1-4(p3013-3017),
    all main Methods(p3017-3018), and selected bibliography77. Visually inspected
    PDF pages1,4,5,6,7,8,9; page3 via extracted text. General methodological introduction
    onp3011, full bibliography, supporting files and raw NMR data were not fully reviewed.
    Native UniProt independently links NMR6XYV to this DOI and chain41-94.
  snapshot_sha256: f15eb87f06195490f755efb29fedbf59ddaabe0e63e366f95571511553e64c14
- evidence_id: source-10
  kind: database
  reference: source:uniprot:A1EBT4-json
  locator: https://rest.uniprot.org/uniprotkb/A1EBT4.json
  accessed_at: '2026-12-12T20:56:27.255206Z'
  support: context_only
  summary: Read native protein/taxon identity, versions, existence level,94aa sequence,
    PDB methods/chains, citation DOI/PMID and directPDB evidence links, comments,
    signal/chain/domain/binding features. Functional rule-derived annotations are
    distinguished from primary experimental evidence.
  snapshot_sha256: ddebb332237fd1d7dd469882b1b1891737b853750b8a9678f39b018d58cee108
- evidence_id: source-11
  kind: database
  reference: source:uniprot:photoferro-rpal0817-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=Rpal_0817&format=json&size=500
  accessed_at: '2026-12-12T20:56:27.255711Z'
  support: context_only
  summary: Read complete returned entry identity, taxonomy, entry/sequence versions,
    protein name, sequence, cross-reference database list and selected exact KEGG/EMBL/InterPro
    mappings and features. Search-result identity is supported; no global protein-absence
    claim.
  snapshot_sha256: d9bfdbfbe904fb3b4cd38412e500cd22f980491cd499c1abdda85e1a0f9537a7
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0015977-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms
  accessed_at: '2026-12-12T20:56:27.256208Z'
  support: context_only
  summary: Native cached identity, definition and active state re-read; original retrieval
    timestamp preserved, object/record/receipt hashes reverified. General carbon-fixation
    process identity, without asserting a specific cycle or measured flux in TIE-1.
  snapshot_sha256: 9f901a7b0863089d148d9c39392f1e8eb7465d07887077199b88d5f00f5b861a
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T20:56:27.256846Z'
  support: context_only
  summary: Native cached identity, definition and active state re-read; original retrieval
    timestamp preserved, object/record/receipt hashes reverified. CO2 formula and
    neutral charge distinguish carbon dioxide from bicarbonate; this is not a measured
    intracellular speciation claim.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-14
  kind: database
  reference: source:obo:pato-2025-05-14-obo
  locator: https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo
  accessed_at: '2026-12-12T20:56:27.261347Z'
  support: context_only
  summary: Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717
    stanza was read for identifier, label, definition, parent and obsolete flag; no
    manual review of all terms is claimed.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
assessments:
- assessment_id: identity-and-scope
  area: identity
  topic: Light energy and inorganic donors
  outcome: supported
  summary: The unchanged broad identity separates light energy from inorganic electron
    donors. Chlorobaculum sulfide growth and TIE-1 iron phototrophy support representative
    canonical examples. CO2 assimilation in TIE-1 does not make autotrophy a universal
    requirement. Removing the prior cyanobacterial example does not establish incapability;
    the historical definition citation is retained without a new full-source review.
  target_ids:
  - METPO:1000658
  evidence_ids:
  - source-1
  - source-6
- assessment_id: sulfide-enzyme-assay
  area: graph
  topic: SQR activity with a surrogate quinone
  outcome: supported
  summary: CT0117 and CT1087 support the functional SQR node as distinct component
    examples. Anaerobic native and recombinant membrane-fraction assays measure sulfide-dependent
    decyl-ubiquinone reduction; they are neither purified-enzyme turnover nor native
    quinone-specificity measurements. CT0876 is assay-negative and is excluded as
    a positive example. No universal sulfur product, exact balanced reaction, SQR-to-PscC
    handoff or native sulfide-to-NADPH chain is inferred.
  target_ids:
  - METPO:1000658
  evidence_ids:
  - source-1
  - source-2
- assessment_id: sulfide-growth-genetics
  area: evidence
  topic: Dose-dependent yield and separate growth-rate endpoints
  outcome: supported
  summary: CT1087 and double CT0117/CT1087 transposon mutants lose growth at different
    sulfide thresholds, while thiosulfate growth remains. Yield is distinct from doubling
    time measured where growth occurs. No complementation was performed, so polar
    or secondary effects are not fully excluded. Residual low-sulfide growth may involve
    other enzymes/acceptors or thiosulfate formed in the medium; expression alone
    does not establish a positive alternative route or regulatory pathway. Fractionation
    supports membrane association without proving exact orientation.
  target_ids:
  - METPO:1000658
  evidence_ids:
  - source-1
- assessment_id: type-i-reconstitution
  area: graph
  topic: Ferredoxin transfer and the heterologous FNR endpoint
  outcome: supported
  summary: The purified Chlorobaculum reaction-center/ferredoxin system uses spinach
    FNR, NADP, ascorbate and DCPIP under illumination. Its coupled reduction endpoint
    does not identify native FNR or measure native NADPH, ATP, carbon fixation or
    growth. PscA is a component, not the complete reaction center. Abstract-level
    FMO-RC architecture is distinguished from inspected functional assays. FdA/B gene
    assignments conflict within the manuscript, and the FdC/D relationship remains
    unresolved.
  target_ids:
  - METPO:1000658
  evidence_ids:
  - source-4
  - source-3
  - source-5
- assessment_id: iron-donor-mechanism
  area: graph
  topic: Native PioAB processing and separate redox assays
  outcome: supported
  summary: The retained TIE-1 realization distinguishes native PioA processing and
    PioAB-dependent iron oxidation from purified alkaline PioAC redox capacity and
    reconstituted PioC/cytochrome-c2 reaction-center donation. The mature PioA region
    is 298 residues, 243-540, after cleavage at Val242/Ala243; processing protease
    and chronology remain unresolved. PioC potential at pH9 and relaxation describe
    their assay conditions, not a universal intrinsic rate. Direct PioA-to-PioC transfer
    is unmeasured. The 2007/2019 PioB discrepancy and inconclusive CycA FeII-growth
    result remain explicit. Electrode uptake is not FeII flux, and operational FeII
    pools do not identify ferric mineral products.
  target_ids:
  - METPO:1000658
  evidence_ids:
  - source-6
  - source-7
  - source-8
  - source-9
- assessment_id: protein-identities
  area: grounding
  topic: Reference components and experimental construct limits
  outcome: supported
  summary: Q8KG51/CT0117 and Q8KDG3/CT1087 are unreviewed TLS entry112/sequence1 references
    of 485 and 390 residues. Primary functional evidence is separate from registry
    prediction status. Locus/taxon correspondence does not prove old NP-to-current-WP
    sequence equivalence or authenticate WT2321 and recombinant stocks. Q8KAY0 is
    a PscA component reference. A1EBT4 is a 94-residue PioC precursor with NMR6XYV
    linked to the recombinant 54-residue fragment41-94. PioA remains a sequence reference
    without a qualifying example route; accessions do not confer the trait.
  target_ids:
  - METPO:1000658
  evidence_ids:
  - source-2
  - source-5
  - source-10
  - source-11
  - source-9
- assessment_id: grounding-and-completeness
  area: completeness
  topic: Representative graph coverage without unsupported bridges
  outcome: supported
  summary: All 35 edges are assessed. Functional protein classes and incident light
    retain reviewed local identities where available ontology terms are broader or
    describe emission quality. Shared mapping owners and the ontology lock are preserved.
    Carbon-fixation and CO2 terms provide identities without a specific measured cycle.
    Separate native and reconstituted studies do not form one matched donor-to-ATP/carbon
    budget. Direct photosynthesis-to-biomass and universal sulfide-to-elemental-sulfur
    shortcuts were removed.
  target_ids:
  - METPO:1000658
  evidence_ids:
  - source-12
  - source-13
  - source-14
  - source-1
  - source-4
  - source-7
- assessment_id: provenance-and-validation
  area: provenance
  topic: Retained sources, guarded write and validated products
  outcome: supported
  summary: Fourteen selected source objects and immutable local library records plus
    forty-four exact evidence occurrences are retained with source-specific access
    limits. The initial candidate reused one quotation; a distinct exact excerpt fixed
    the second candidate without changing validators or baselines. A preparation-helper
    import error occurred before commands and was resolved with an external wrapper
    preserving the frozen helper. Maintained preparation, focused protein checks,
    product checks and full source-commit QC passed. Publication remains pending.
    CBORG budget and Elsevier failures were respected without policy changes or retries;
    no paid research, independent review or status promotion is claimed.
  target_ids:
  - METPO:1000658
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-7
findings: []
actions: []
links:
- research/photolithotrophic-causal-research-2026-12-12.md
- research/photolithotrophic-causal-sources-2026-12-12.json
- history/records/photolithotrophic/2026-12-12T210706Z-codex-585d9a.yaml
limitations:
- Author self-review; no independent or human scientific sign-off, paid research,
  delegation, PR, merge or mapping-status promotion.
- The broad definition, its historical review citation, identifier, hierarchy, related
  synonym and REVIEWED disposition remain. The old definition review is not newly
  authenticated. Carbon fixation in the represented TIE-1 realization is not imposed
  on all photolithotrophs. Oxygenic and other inorganic-donor mechanisms are outside
  these representative graphs; removal of the prior cyanobacterial canonical example
  does not imply incapability.
- The sulfur graph combines explicitly separate WT2321 growth, native/recombinant
  membrane SQR assays, purified reaction-center/ferredoxin reconstitution with spinach
  FNR, and abstract-level FMO-RC architecture. No complete experimentally reconstituted
  sulfide-to-native-NADPH chain or matched ATP/carbon budget is claimed.
- Chan 2009 was inspected through preserved publisher HTML extraction covering the
  complete main text, Methods, five figure captions and two tables. Original files,
  figure pixels, supplementary primer table and external media protocols were not
  acquired. Native XML returned HTTP500 with metadata but no body retained; native
  PMC supplied an unexecuted browser challenge, and publisher HTTP403 body was retained.
  Web PDF text was an access lead, not selected evidence; its date and comparison-symbol
  extraction conflicts are not silently resolved.
- SQR assays use surrogate decyl-ubiquinone and membrane fractions, not purified enzymes
  or measured native quinone specificity. Transposon phenotypes lack complementation;
  growth yield and rate remain distinct. Low-sulfide residual growth has unresolved
  enzyme/acceptor and thiosulfate explanations. Expression does not identify a regulator,
  and fractionation does not prove exact membrane orientation. No universal sulfur
  product or complete balanced reaction is assigned.
- Q8KG51/CT0117 and Q8KDG3/CT1087 are unreviewed TLS references, both entry112/sequence1,
  with 485 and 390 residues respectively and proteome UP000001007. Their native annotation
  confidence is separate from primary functional evidence. Q8KE17/CT0876 is not a
  positive enzyme example. Locus/taxon correspondence is verified without claiming
  historical NP-to-current-WP sequence equivalence or authenticated WT2321/transposon/His-tagged
  constructs.
- The Xie 2023 complete native abstract supports reported FMO-RC architecture and
  PscA context. Full Methods, figure pixels, maps, coordinates, supplements and detailed
  transfer kinetics were not inspected. Q8KAY0 entry101/sequence1 is an unreviewed
  TLS PscA component with a verified proteome, not the complete complex or proof of
  identical historical preparations.
- All 23 pages of the Seo official repository author manuscript, figures and tables
  were previously visually inspected; the exact original and rendered text were reverified
  for reuse. Its coupled NADP-reduction assay uses spinach FNR, ascorbate and DCPIP
  under anaerobic illumination. It does not identify the native FNR, native NADPH/ATP
  flux or growth. FdA/B gene assignments conflict between Summary and Results, and
  the FdC/D relationship remains unresolved. The publisher version and raw data were
  not inspected.
- The iron graph reuses the source-verified TIE-1 mechanism. Native PioA processing/growth,
  recombinant alkaline PioAC redox capacity and reconstituted PioC/cytochrome c2 membrane
  assays are distinct. No complete PioA-to-PioC handoff, identified processing protease,
  atomic conduit geometry, native assembly chronology or measured native PioC cleavage
  site is claimed.
- The 2007/2019 PioB activity difference is retained without inventing its cause.
  CycA loss on FeII did not give a conclusive growth result in Bird 2014. PioC 450
  mV is a pH9 measurement, and its relaxation describes equilibration rather than
  an intrinsic transfer rate. Assayed FeII preparations are not measured free-ion
  activities, ferric mineral phases or complete product balances; electrode uptake
  is not FeII flux.
- Jiao 2007 was inspected as a complete native abstract; Bird 2014 as publisher HTML
  and web-extracted PDF text with encoding and original-file limits. Gupta 2019 native
  main text/captions were inspected without figure pixels or SI. The original licensed
  Trindade 2021 PDF had selected scientific pages/figures and all main Methods inspected,
  without SI or raw NMR data. Reuse preserves those original limits.
- PioC A1EBT4 entry111/sequence1 is a 94-residue precursor reference with experimentally
  linked NMR 6XYV, whose 54-residue recombinant fragment maps to residues41-94. PioA
  remains a reference-sequence mapping without a qualifying example route. Protein
  accessions identify component examples; they do not confer the trait or establish
  universal gene sufficiency.
- Functional enzyme and complex classes remain reviewed label-only where native families
  are broader or instance-specific. Incident light is reviewed locally without the
  emission-quality PATO identity. Shared mapping owners and the locked ontology snapshot
  are preserved. Reference carbon-fixation and CO2 identities do not establish a specific
  cycle or measured cellular flux.
- 14 selected source objects and immutable local library records verified; 14 publication
  receipts pending. Pending is not shared. Empty local catalogs and generic retrieval
  failures do not establish remote absence. Original extraction responses, native
  registry bodies, lookup snapshots and available failed responses are retained privately.
- The initial candidate exposed one reused-quotation warning. A distinct exact excerpt
  corrected it in a second private candidate; the first draft and audit remain, and
  neither validator nor baseline changed. Prior CBORG Tavily/Valency/Context7 budget
  failures and Elsevier429 were respected without retries, and no library limits,
  timeouts or pinned implementation changed.
tags:
- microbiology
- photolithotrophic
- sulfide
- iron-oxidation
- reaction-center
- ferredoxin
- electron-transfer
```
