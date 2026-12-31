# Protein contributions to flagellar autotomy in Chlamydomonas

- Review: 20261216T074452Z-eukaryotic-flagellar-autotomy-contributions
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-15T18:14:20Z
- Finished UTC: 2026-12-16T07:44:52Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The genetic comparisons support parallel contributions from Fa2, TRP15 and FAP16 to induced flagellar shedding. Their molecular order and the enzyme that severs the axoneme remain unresolved.

## Scope And Provenance

Whole record, five nodes and four edges, one qualified Fa2 reference, one laboratory phenotype example, both root excerpts, retained p60 limitation, discussions, history and affected products.

Selection: The assessment covers the entire record and every node and edge.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 74f9ab461ac6b3595b0c9e097c012814e52bdbf7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000731 | data/traits/physiology/eukaryotic_flagellar_autotomy.yaml | maintained | eukaryotic flagellar autotomy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000731 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000731 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000731 | The committed files for this record and the shared product checks match the reviewed revision. |
| derived-products | passed | True | traitmech:000731 | Search entries and rendered graphs match the two records. Other protein uses, mapping ownership and ontology versions are preserved. |
| source-integrity | passed | True | traitmech:000731 | Verified the hashes of 23 original files and 8 excerpt occurrences for this record. The source manifest distinguishes verified receipts from queued items. |
| candidate-science | passed | True | traitmech:000731 | The paired check covered both drafts and the corpus. Schema, predicate, graph, quotation, grounding and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000731 | The accession audit passed for the qualified Fa2 reference. |
| Bounded live abstract comparison | passed | True | traitmech:000731 | Two excerpts matched abstracts and six were inconclusive outside abstracts. All eight independently match retained native source text. |

## Scientific And Domain Assessments

### Basal axonemal release and the organismal phenotype

identity: supported. Targets: traitmech:000731.

The unchanged definition identifies regulated near-base shedding, distinct from retained-organelle resorption, premitotic basal-body release, failed assembly and generic nonmotility. The process-to-trait edge realizes this definition, with free-flagellum counts distinguished from fixed length measurements. The Parker temperature response belongs to the specified fla mutants and is not transferred to B214 or every wild-type stock.

### Fa2 contribution to release

graph: supported. Targets: traitmech:000731.

Wild-type tagged FA2 rescues induced release in the fa2 background, while K46R fails despite expression and proximal localization controls. The differential cell-size and mitotic-progression rescue separates assayed functions. K46R is presumptively kinase-dead by analogy, not a direct activity measurement. Fixed proximal localization is not force production or molecular tracking. Transformant counts, cell counts and independent culture replication remain distinct.

### TRP15 contribution

graph: supported. Targets: traitmech:000731.

Mapping, seven total assigned alleles and multigene BAC rescue support an acid-response contribution. The total is six protein changes plus one deletion. The initial private interpretation implying an eighth allele is superseded. The eleven-gene rescuing fragment does not establish isolated TRP15 sufficiency or native channel conductance. Source gene-model, residue-numbering, primer-position and variant-caller discrepancies remain explicit. Figure-specific SD/SEM and experiment counts are not pooled.

### FAP16 contribution

graph: supported. Targets: traitmech:000731.

Two FAP16 alleles with acid-response defects and substantial dibucaine responses, together with ten-gene BAC complementation, support a bounded contribution. Shared gene lesions constrain assignment without proving single-protein sufficiency. Splice-site/exon and predicted-length discrepancies remain unresolved. Docking to a severing complex, native protein binding, localization and calcium sensing are hypotheses, not additional edges. ADF2/ADF4 single-allele candidates remain excluded.

### Induced-response measurements and qualified example

evidence: supported. Targets: traitmech:000731.

The canonical example is source-designated 137c/CC-125 under the documented Hilton conditions. Its normalized decrease in biflagellate cells is distinct from the Parker free-flagellum count and does not independently prove both flagella are lost by every responding cell. Reagent concentrations, temperature exposure, sample nesting and screen selection remain source-specific. The new supplemental-table reading does not equate all WGS sample rows with independent phenotyping replicates or resolve every main-table discrepancy.

### Generic families, qualified Fa2 reference and bounded process identity

grounding: supported. Targets: traitmech:000731.

The complete current Fa2 sequence A0A2K3DLA6 equals Q8S3U7 and qualifies through the CC-503 reference proteome, but does not authenticate every mutant or assay stock. Q8S3U7 itself remains ineligible under the grounding policy. NIMA and EML-like family identities do not imply every family member shares the phenotype. Unreviewed LLM prose is excluded. Narrow canonical TRPC is not accepted as exact algal TRP15 identity. Current TRP15/FAP16 loci and selected residue matches remain qualified context. Locked GO cilium disassembly/resorption, microtubule severing and ATPase candidates do not exactly capture the represented release process.

### Retained p60 limitation and distinct assay endpoints

evidence: supported. Targets: traitmech:000731.

The Dymek biochemical microtubule-loss assay, acute pH-induced release and fixed premitotic remnants are separate measurements. Figure 5A displays six groups including A5. G3/H6 shedding is described in text, not additional bars. The n=100 label does not establish independent cultures. Non-null mutants and transcript knockdown do not rule out every katanin function, and potential alternate severases remain hypotheses. No universal p60 requirement or dispensability edge is added.

### Native originals, explicit access limits and guarded delivery

provenance: supported. Targets: traitmech:000731.

The review checked 23 original files and 8 passages for this record. The frozen library inventory lists 13 local imports awaiting publication, 10 queued files awaiting registration verification. Both records share three sources. Their separate histories, individual evidence checks and shared regeneration and QC results are tied to the same source revision.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1534/g3.116.034264; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | supports | CC-125 137c mt+ and mapping strain S1D2 CC-2290 are distinct stocks. TAP plates at 21 degrees C and constant light, low-N media for gametogenesis, and 33 degrees C for six hours condition the assays. The UV screen recovered 36 strains from 46500 colonies, 30 adf and six fa; 27500 colonies used a phototaxis/absorbance screen followed by direct microscopy. Selection and screen sensitivity prevent population-frequency extrapolation. Acid buffer contains 40 mM sodium acetate pH 4.5 and 1 mM CaCl2 and is added at 1.25 volumes. Dibucaine solution is 150 micromolar added at one volume. These reagent concentrations are not silently called final assay concentrations. Cells are fixed after 45 seconds. Percentage deflagellation is the relative decrease in biflagellate cells per 100 counted cells, not a direct count of released flagella. The retained root excerpt is bounded to the tested 21/33 degree comparison, not arbitrary temperature. Mapping, multiple TRP15 coding alleles, a 1.9 kb adf1-3 deletion and BAC complementation support an ADF1/TRP15 contribution to acid-induced deflagellation. The successful EcoRI-digested BAC 24I14/PTQ8981 contains 11 intact genes. One rescued transformant, backcrosses and restored sequence coverage do not become isolated-protein sufficiency. Seven assigned alleles comprise six protein changes plus one deletion. Table 3 includes additional unidentified alleles. The reference uses genome v5/v5.5, distinct from the CC-125 stock. The native Table 3 ID is Cre09.g396142. The subsequently inspected Figure 1 and supplementary Table S2 label Cre09.g397142. The relationship to the Table 3 label remains unresolved. Preserve the paper internal discrepancies: primer location is downstream in Methods but upstream in Results/caption. Methods assigns structural variant calling to Manta while Results refers to Strelka for the deletion. FAP16 adf3-1 is c.2731-1G&gt;A/exon20 in Table 3 but C&gt;G/before exon19 in prose. These are reported differences, not inferred corrections, allele authentication or a demonstrated analysis-code defect. Two adf3/FAP16 alleles show deficient acid-induced shedding with near-wild-type dibucaine responses. Each has one BAC 24K24/PTQ9022-complemented strain among 200 screened. The 73 kb BAC has ten predicted genes. FAP16 is the only gene with called variants in both strains within the BAC, with different 14.5/35.1-fold coverages and Q-score threshold. This supports a contribution to the stimulus response, not isolated sufficiency, direct binding, calcium conductance or native severing activity. FAP16 docking/localization remains explicitly speculative. ADF2 and ADF4 remain unassigned. ITPK1 W71* and glycosyltransferase D780N are single-allele candidates lacking tight linkage, not demonstrated causal genes. ADF4 phenotype strengthens after 48 hours low nitrogen or older cultures, but a gametogenesis-specific cause is not established. Neither candidate is eligible for a causal node solely from this paper. TRP15 as acid-activated calcium-entry route and FAP16 as connector to severing are proposed, not direct conductance or interaction measurements here. The screen is not saturated and the severing protein/calcium sensor remain unresolved. Figures report separate replicate counts and SD/SEM: 1C three/SD, 2B at least two/SEM, 3A two/SD, 3B four/SD, 4A three/SD and 4B four/SD. No universal mechanism across eukaryotic taxa, compulsory premitotic role, exact molecular order or p60 dispensability follows. Fresh visual reading of all ten original PDF pages, all four main figures and all three main tables. The main scientific text also read in native JATS. Bibliographic entries are not individually source-verified, and raw WGS data are not reanalyzed. PDF page 2 shows TRP15 as Cre09.g397142 in a diagram labeled Phytozome v10 transcripts/genes. Table 3 on page 5 labels TRP15 Cre09.g396142 and explicitly says gene ID v5.5. Preserve both labels and annotation contexts. Current authority matching must resolve their relation rather than silently correcting either. Figure 1B depicts the 47.3 kb EcoRI region and multiple genes. The rescue is a BAC-fragment complementation, not an isolated TRP15-only transgene. Figure 1C reports three independent experiments with SD. PDF page 6 shows 2340 aa TRP15, adf1-15 L138FS and adf1-3 delta1-173. Table 3 instead labels adf1-15 L139fsX221 and provides a genomic deletion. Keep numbering differences explicit. Mutants retain varying nonzero responses. Their phenotype is not universally complete loss. PCR has IFT20 internal control and restoration in adf1-3R. It is not a native channel conductance assay. Figure 2B reports at least two independent experiments with SEM. Phylogenetic placement alone does not prove calcium selectivity or acid gating. PDF page 7 depicts full FAP16 as 1749 aa/192 kDa and predicted adf3-1/adf3-2 products as 656/700 aa and 73/78 kDa. Table 3 and Results name adf3-2 Y841*, whose relation to the plotted 700-aa product is unresolved here. Preserve the Table 3 splice-acceptor G&gt;A/exon20 versus Results C&gt;G/before-exon19 discrepancy. The plot shows partial, condition-dependent acid responses and substantially retained dibucaine responses. BAC complementation approaches control values, but the BAC contains ten genes. No isolated FAP16 sufficiency, direct docking, localization or severing activity is demonstrated. Figure 3A reports two independent experiments/SD and 3B four/SD. PDF page 8 confirms the retained WT root excerpt in its 21/33-degree, six-hour assay context. The adf2-1 response is temperature-conditioned rather than a binary universal defect. Nutrient-conditioned adf4-1 shedding does not authenticate the proposed glycosyltransferase candidate. Figure 4A reports three independent experiments/SD and 4B four/SD. All three native tables were read row by row and visually checked. The scoring denominator is the control-normalized change in biflagellate cells per 100 cells. Released flagella were not directly counted in this assay. Buffer and dibucaine concentrations denote added solutions, not silently recalculated final concentrations. Multigene BAC boundaries, mutation-screen selection, distinct sequencing platforms, reference annotation versions and the source primer/caller discrepancies remain explicit. Read all 25 rows, including two adf1-3R sequencing runs, representing 24 unique displayed sample names. The main text reports WGS on 29 strains. This table does not by itself authenticate every reported strain/run. MiSeq adf2-1 and adf3-1 display 26.3% and 37.6% unique variants, whereas main prose says 60-70% for MiSeq. Retain the difference without recomputing or inferring a pipeline defect. Whole-genome coverage in this table is distinct from local BAC-region coverage in the main text. Read lengths 101/126/151, quality scores and per-sample variant counts are source-specific, not pooled replicate precision. The original rotated table was visually read. Its main grid is not represented in the pdftotext output. CrTRP15 is linked to Cre09.g397142, matching Figure 1 and differing from Table 3 v5.5 Cre09.g396142. This is a gene-model label, not an authenticated current protein accession. CrPKD2 Cre17.g715300 and CrShaker Cre10.g432550 are separate phylogenetic context entries. Neither is substituted as the TRP15 example. All other columns provide cross-taxon comparison sequences, not additional microbial autotomy evidence. Read all 19 displayed gene/protein rows. Cr_FAP16 is linked to Cre06.g303400, matching the main Table 3. Cr_MOT51 Cre03.g178050 and Cre12.g538850 are distinct entries. The table mixes gene-model labels and protein accessions across taxa. It does not establish an exact present-day FAP16 protein sequence, experimental stock identity or an EML-wide autotomy requirement. The observed, untruncated PMC5068960.1 listing has 12 keys. The selected main PDF and three supplemental PDF tables match their listed lengths and MD5 ETags. The main PDF also matches the historical recorded SHA. This new reading is separately dated and hashed. The old supplementary-index mismatch is not silently corrected or treated as a scientific validity judgment. The unselected index, separate original image JPEGs, text/XML duplicates and metadata JSON were not newly acquired in this step. The table gives seven characterized adf1 alleles in total: six named protein changes and the adf1-3 deletion. These correspond to three older and four new alleles, agreeing with the Results count of seven. The initial private canary wording Seven coding alleles plus the deletion is superseded by this explicit count. The deletion is not an eighth independently characterized allele. Unidentified alleles remain distinct and are not assigned an invented variant. |
| source-2 | source:pmc:PMC5068960:cloud-listing:xml; https://pmc-oa-opendata.s3.amazonaws.com/ | context_only | The observed, untruncated PMC5068960.1 listing has 12 keys. The selected main PDF and three supplemental PDF tables match their listed lengths and MD5 ETags. The main PDF also matches the historical recorded SHA. This new reading is separately dated and hashed. The old supplementary-index mismatch is not silently corrected or treated as a scientific validity judgment. The unselected index, separate original image JPEGs, text/XML duplicates and metadata JSON were not newly acquired in this step. |
| source-3 | doi:10.1534/g3.116.034264; https://pmc-oa-opendata.s3.amazonaws.com/PMC5068960.1/PMC5068960.1.pdf | supports | Fresh visual reading of all ten original PDF pages, all four main figures and all three main tables. The main scientific text also read in native JATS. Bibliographic entries are not individually source-verified, and raw WGS data are not reanalyzed. PDF page 2 shows TRP15 as Cre09.g397142 in a diagram labeled Phytozome v10 transcripts/genes. Table 3 on page 5 labels TRP15 Cre09.g396142 and explicitly says gene ID v5.5. Preserve both labels and annotation contexts. Current authority matching must resolve their relation rather than silently correcting either. Figure 1B depicts the 47.3 kb EcoRI region and multiple genes. The rescue is a BAC-fragment complementation, not an isolated TRP15-only transgene. Figure 1C reports three independent experiments with SD. PDF page 6 shows 2340 aa TRP15, adf1-15 L138FS and adf1-3 delta1-173. Table 3 instead labels adf1-15 L139fsX221 and provides a genomic deletion. Keep numbering differences explicit. Mutants retain varying nonzero responses. Their phenotype is not universally complete loss. PCR has IFT20 internal control and restoration in adf1-3R. It is not a native channel conductance assay. Figure 2B reports at least two independent experiments with SEM. Phylogenetic placement alone does not prove calcium selectivity or acid gating. PDF page 7 depicts full FAP16 as 1749 aa/192 kDa and predicted adf3-1/adf3-2 products as 656/700 aa and 73/78 kDa. Table 3 and Results name adf3-2 Y841*, whose relation to the plotted 700-aa product is unresolved here. Preserve the Table 3 splice-acceptor G&gt;A/exon20 versus Results C&gt;G/before-exon19 discrepancy. The plot shows partial, condition-dependent acid responses and substantially retained dibucaine responses. BAC complementation approaches control values, but the BAC contains ten genes. No isolated FAP16 sufficiency, direct docking, localization or severing activity is demonstrated. Figure 3A reports two independent experiments/SD and 3B four/SD. PDF page 8 confirms the retained WT root excerpt in its 21/33-degree, six-hour assay context. The adf2-1 response is temperature-conditioned rather than a binary universal defect. Nutrient-conditioned adf4-1 shedding does not authenticate the proposed glycosyltransferase candidate. Figure 4A reports three independent experiments/SD and 4B four/SD. All three native tables were read row by row and visually checked. The scoring denominator is the control-normalized change in biflagellate cells per 100 cells. Released flagella were not directly counted in this assay. Buffer and dibucaine concentrations denote added solutions, not silently recalculated final concentrations. Multigene BAC boundaries, mutation-screen selection, distinct sequencing platforms, reference annotation versions and the source primer/caller discrepancies remain explicit. |
| source-4 | source:pmc:PMC5068960:TableS1.pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC5068960.1/supp_g3.116.034264_TableS1.pdf | supports | Read all 25 rows, including two adf1-3R sequencing runs, representing 24 unique displayed sample names. The main text reports WGS on 29 strains. This table does not by itself authenticate every reported strain/run. MiSeq adf2-1 and adf3-1 display 26.3% and 37.6% unique variants, whereas main prose says 60-70% for MiSeq. Retain the difference without recomputing or inferring a pipeline defect. Whole-genome coverage in this table is distinct from local BAC-region coverage in the main text. Read lengths 101/126/151, quality scores and per-sample variant counts are source-specific, not pooled replicate precision. |
| source-5 | source:pmc:PMC5068960:TableS2.pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC5068960.1/supp_g3.116.034264_TableS2.pdf | supports | The original rotated table was visually read. Its main grid is not represented in the pdftotext output. CrTRP15 is linked to Cre09.g397142, matching Figure 1 and differing from Table 3 v5.5 Cre09.g396142. This is a gene-model label, not an authenticated current protein accession. CrPKD2 Cre17.g715300 and CrShaker Cre10.g432550 are separate phylogenetic context entries. Neither is substituted as the TRP15 example. All other columns provide cross-taxon comparison sequences, not additional microbial autotomy evidence. |
| source-6 | source:pmc:PMC5068960:TableS3.pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC5068960.1/supp_g3.116.034264_TableS3.pdf | supports | Read all 19 displayed gene/protein rows. Cr_FAP16 is linked to Cre06.g303400, matching the main Table 3. Cr_MOT51 Cre03.g178050 and Cre12.g538850 are distinct entries. The table mixes gene-model labels and protein accessions across taxa. It does not establish an exact present-day FAP16 protein sequence, experimental stock identity or an EML-wide autotomy requirement. |
| source-7 | doi:10.1091/mbc.e04-07-0571; https://pmc.ncbi.nlm.nih.gov/articles/PMC524795/ | supports | The paper lists B214, G1, cc620 and cc621 as wild-type sources and fa2-1 through fa2-4 as laboratory mutants. It does not authenticate these as one reference strain. TAP at 22 degrees C, constant illumination and 1.5% agar are culture conditions. The genomic construct spans 4.6 kb. The three HA repeats follow residue 536, with ble upstream of the 5-prime UTR. About 30% of 65 transformants express the tagged protein and expressers rescue pH-induced deflagellation. This is locus complementation in the mutant background, not purified-protein sufficiency or every NEK family member. The displayed blot distinguishes wild type, four mutant alleles, untagged genomic rescue and HA-tagged rescue, with tubulin loading controls. Endogenous anti-Fa2p detects the expected band in wild type and rescue but not the four displayed mutants. The HA antibody detects the tagged construct. Endogenous immunofluorescence was unsuccessful, so localization relies on the rescued tagged protein. The reported second antibody peptide sequence YQAPQYGRRRNPE has 13 residues despite the stated inclusive positions 562-575. That numbering mismatch is retained and does not authenticate a current protein sequence. Fractionation uses 5 mM dibucaine and cell-equivalent lanes, whereas coverslip experiments add a drop of 25 mM dibucaine then fix in methanol. Different concentrations and protocols are not pooled. The fixed images show green tubulin and red Fa2p-HA near proximal detached flagella. The text reports approximately 800 cells and signal on released flagella, including partially deflagellated cells, after less than two seconds exposure. These are fixed-cell localization observations, not a continuous live trajectory, a force measurement or proof that Fa2p catalyzes microtubule severing. The sequence-checked construct has an A-to-G substitution at coding base 137, yielding K46R in the ATP-binding loop. About 18% of 33 transformants express the expected protein. The original Figure 7A shows comparable expressed tagged proteins with tubulin control and positive rescue for the wild-type tagged construct but negative rescue for K46R. Figure 7B shows the mutant protein at the proximal axoneme. Gross localization is retained. K46R is presumptively catalytically inactive by analogy to other NEKs. This study does not directly assay Fa2p kinase activity. The experiment supports a Fa2 contribution and the importance of this residue for induced shedding, not an identified phosphorylation substrate or isolated biochemical severing step. Cell-volume distributions use 100 cells per culture and mitotic-index time points use 300 fixed cells per strain. These counts are not independent culture-replicate counts. Cleavage furrows mark entry into M phase. K46R restores the volume profile and earlier mitotic progression despite failure to restore deflagellation, separating the assayed functions. Source claims about an approximately four-hour delay are not a quantified causal model of every cell-cycle process. The original 320 by 440 pixel figure supports panel structure and qualitative comparisons. Fine plot values are not newly digitized. The fixed-cell regeneration time points in Methods include 5, 30, 60 and 90 minutes while Figure 5 caption selects 5, 30 and 90. Mating/resorption assays use nitrogen-starved gametes and separate quadriflagellate cells. Changes in tagged-protein localization across different fixed cells do not establish direct molecule tracking, new-protein transport, or equivalence between slow resorption and induced axoneme release. These figure captions were read, but their original pixels were not newly inspected. Assembly or priming of a severing complex is the authors model, not an observed native binding or phosphorylation reaction. The cited older in-vitro calcium/ATP experiment requires its own source assessment before it can support an edge. The sensor, direct Fa2 substrate, physical severing catalyst, and detailed order among Fa2, calcium and other components remain unresolved by this study. No universal FA2 or kinase requirement across microbial eukaryotes follows. Mouse IMCD-3 cells express introduced Chlamydomonas EGFP-Fa2p. Localization in mammalian cilia, centrioles and dividing cells does not authenticate an endogenous mammalian ortholog or demonstrate mammalian autotomy rescue. The paper explicitly cannot identify a mammalian ortholog from sequence alone. These observations are outside the selected microbial graph scope. Their figure pixels were not newly inspected. |
| source-8 | source:pmc:PMC524795:figure1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3738/524795/f1764c64cf43/zmk0110428990001.jpg | supports | The paper lists B214, G1, cc620 and cc621 as wild-type sources and fa2-1 through fa2-4 as laboratory mutants. It does not authenticate these as one reference strain. TAP at 22 degrees C, constant illumination and 1.5% agar are culture conditions. The genomic construct spans 4.6 kb. The three HA repeats follow residue 536, with ble upstream of the 5-prime UTR. About 30% of 65 transformants express the tagged protein and expressers rescue pH-induced deflagellation. This is locus complementation in the mutant background, not purified-protein sufficiency or every NEK family member. The displayed blot distinguishes wild type, four mutant alleles, untagged genomic rescue and HA-tagged rescue, with tubulin loading controls. Endogenous anti-Fa2p detects the expected band in wild type and rescue but not the four displayed mutants. The HA antibody detects the tagged construct. Endogenous immunofluorescence was unsuccessful, so localization relies on the rescued tagged protein. The reported second antibody peptide sequence YQAPQYGRRRNPE has 13 residues despite the stated inclusive positions 562-575. That numbering mismatch is retained and does not authenticate a current protein sequence. |
| source-9 | source:pmc:PMC524795:figure4; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3738/524795/7704d7520ea4/zmk0110428990004.jpg | supports | Fractionation uses 5 mM dibucaine and cell-equivalent lanes, whereas coverslip experiments add a drop of 25 mM dibucaine then fix in methanol. Different concentrations and protocols are not pooled. The fixed images show green tubulin and red Fa2p-HA near proximal detached flagella. The text reports approximately 800 cells and signal on released flagella, including partially deflagellated cells, after less than two seconds exposure. These are fixed-cell localization observations, not a continuous live trajectory, a force measurement or proof that Fa2p catalyzes microtubule severing. |
| source-10 | source:pmc:PMC524795:figure7; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3738/524795/51bdcff4396a/zmk0110428990007.jpg | supports | The sequence-checked construct has an A-to-G substitution at coding base 137, yielding K46R in the ATP-binding loop. About 18% of 33 transformants express the expected protein. The original Figure 7A shows comparable expressed tagged proteins with tubulin control and positive rescue for the wild-type tagged construct but negative rescue for K46R. Figure 7B shows the mutant protein at the proximal axoneme. Gross localization is retained. K46R is presumptively catalytically inactive by analogy to other NEKs. This study does not directly assay Fa2p kinase activity. The experiment supports a Fa2 contribution and the importance of this residue for induced shedding, not an identified phosphorylation substrate or isolated biochemical severing step. Cell-volume distributions use 100 cells per culture and mitotic-index time points use 300 fixed cells per strain. These counts are not independent culture-replicate counts. Cleavage furrows mark entry into M phase. K46R restores the volume profile and earlier mitotic progression despite failure to restore deflagellation, separating the assayed functions. Source claims about an approximately four-hour delay are not a quantified causal model of every cell-cycle process. The original 320 by 440 pixel figure supports panel structure and qualitative comparisons. Fine plot values are not newly digitized. |
| source-11 | source:uniprot:Q8S3U7:json; https://rest.uniprot.org/uniprotkb/Q8S3U7.json | context_only | The unreviewed entry is version 130, sequence version 1, 618 residues, with taxon 3055 and gene FA2. The standalone entry and initial query agree on sequence and versions. The entry links the nucleotide-sequence publication PMID11950892 and EMBL AF479588/AAL86904.1. RefSeq XP_001692604.1 and Gramene/KEGG CHLRE_07g351150v5 are cross-references, not independent experimental replications or stock authentication. Native residue 46 is lysine, and the first antibody peptide occurs at residues 364-380, matching the Methods. The second 13-residue peptide is at 563-575. The paper states 562-575. Retain this one-residue start discrepancy rather than rewriting the experiment. Sequence concordance supports the candidate identification but does not prove every transformed stock, genomic construct, tag or mutant allele has this exact complete sequence. This native unreviewed entry reports transcript-level evidence and has neither a Proteomes nor a PDB cross-reference. Its AlphaFold reference is predicted. It therefore does not satisfy the current unreviewed-protein example requirements through either proteome membership or the experimentally linked PDB route. The candidate is not accepted as a ProteinExample, and no missing membership is inferred from a homolog or a database-wide species count. The later full-locus query resolved A0A2K3DLA6 as a reference-proteome Fa2 entry with a complete sequence identical to Q8S3U7. This supersedes the earlier unresolved-alternative statement, while Q8S3U7 itself remains ineligible under the proteome/structure rule. Family descriptions marked as unreviewed LLM text remain excluded from functional evidence. |
| source-12 | source:interpro:IPR051131:json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR051131/ | context_only | The observed accession is a family named NEK Ser/Thr protein kinase family, NIMA subfamily. Q8S3U7 explicitly cross-references it. This broad family identity can contextualize Fa2 but does not assert every member has an autotomy role. The API explicitly marks its descriptive paragraph as LLM-generated and not reviewed. That paragraph is excluded as functional or causal evidence. Its representative human Nek2 structure is not a structure of Chlamydomonas Fa2. The later full-locus query resolved A0A2K3DLA6 as a reference-proteome Fa2 entry with a complete sequence identical to Q8S3U7. This supersedes the earlier unresolved-alternative statement, while Q8S3U7 itself remains ineligible under the proteome/structure rule. Family descriptions marked as unreviewed LLM text remain excluded from functional evidence. |
| source-13 | source:uniprot:taxonomy:3055:json; https://rest.uniprot.org/taxonomy/3055.json | context_only | The native taxonomy record is active at species rank for Chlamydomonas reinhardtii and lists Chlamydomonas smithii as a synonym. It lists several laboratory strains separately, including 137c/CC-125 and CC-620/621. This does not establish identity among experimental stocks. The second all-annotation query returns zero results and spelling suggestions for other names. Those suggestions are not accepted as FAP16/TRP15 replacements. A further bounded full-locus/alias query remains separate work. The later full-locus query resolved A0A2K3DLA6 as a reference-proteome Fa2 entry with a complete sequence identical to Q8S3U7. This supersedes the earlier unresolved-alternative statement, while Q8S3U7 itself remains ineligible under the proteome/structure rule. Family descriptions marked as unreviewed LLM text remain excluded from functional evidence. |
| source-14 | pmid:11950892; https://www.ebi.ac.uk/europepmc/webservices/rest/search | supports | The original sequence-paper identity is confirmed as Mahjoub et al.2002, DOI10.1242/jcs.115.8.1759, Journal of Cell Science115:1759-1768. The abstract reports FA2 as a NIMA-family kinase with deflagellation and cell-cycle roles. This response supplies identity and abstract context only. Its full Methods, original figures and sequence experiments were not freshly inspected. UniProt supplies the explicit accession-to-sequence-publication link. A separate public PubMed web open yielded no usable paper text. The later full-locus query resolved A0A2K3DLA6 as a reference-proteome Fa2 entry with a complete sequence identical to Q8S3U7. This supersedes the earlier unresolved-alternative statement, while Q8S3U7 itself remains ineligible under the proteome/structure rule. Family descriptions marked as unreviewed LLM text remain excluded from functional evidence. |
| source-15 | doi:10.1186/1471-2121-4-11; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC194436/fullTextXML | supports | The freshly retrieved primary XML contains the full article and identifies basal axonemal severing as deflagellation, distinct from resorption. All native Methods, Results/Discussion subsections, Conclusions and eight figure captions were read. Original image pixels and the main PDF were not newly acquired in this refresh. The record previous twelve-page PDF assessment remains historical. Source stocks are fla2 CC-1390, fla10-1 CC-1919, wild-type B214 from Pazour, fa1-1 from Lewin, and laboratory fa2-1/adf1-5, plus described crosses. Cells were maintained in TAP at 20 degrees C under constant illumination. HEPES experiments used overnight adaptation because buffer exchange itself transiently induces resorption. No chelator was used. The nominal low-calcium condition retained traces required for viability and is not calcium-free. Release was scored as free flagella per 100 cells at six hours minus the time-zero count, averaged across at least three independent cultures. The source notes adhesion and small-size counting difficulty. At 33 degrees C, fla10 and fla2 release flagella in TAP or HEPES with 340 micromolar added calcium, with reduced release in nominal low-calcium HEPES and in tested fa double-mutant backgrounds. B214 does not show the same temperature-induced shedding. This is an experimentally conditioned mutant endpoint, not a positive observation for every wild-type stock at 33 degrees C. Both flagella were measured in at least 70 cells per time point after fixation. Experiments were repeated on at least three independent cultures. Individual flagella/cells are nested within cultures. The same culture supplied calcium comparisons at each temperature because a one-degree change affected kinetics. Mean-length plots include or exclude zero-length flagella in separate panels. They cannot identify shedding without the released-flagellum count. Fixed-cell scatterplots are not trajectories, and the regenerating fla2 phenotype differs from fla10. The double mutants show slower loss/shortening and no detected free flagella under the reported assay. Acid shock can induce resorption in fa1, fa2 and adf1 backgrounds that fail to shed, with coiling complicating length interpretation. The 30-second acid treatment and subsequent hour-long observation do not establish the same endpoint as immediate shedding. Several extensions to other stimuli or strains are explicitly data not shown and are not promoted to independently inspected observations. Shared regulation of IFT and disassembly, a hypothetical signal X, basal ratcheting, differential cis/trans sensitivity, and calcium-mediated hyperactivation of a severing complex are proposed models. These experiments do not directly measure a native IFT-to-severing signal, substrate phosphorylation, universal calcium threshold, or conserved severing mechanism across eukaryotes. The historical katanin proposal must be read with the later p60 study, not accepted as an established universal step. |
| source-16 | pmid:12930563; https://www.ebi.ac.uk/europepmc/webservices/rest/search | supports | The retained ten-word phenotype excerpt matches the native MED abstract exactly, including degrees C. The primary XML uses degree-symbol typography, so that representation is not falsely labeled an exact match to the retained wording. The PMID/DOI identities agree and the surrounding abstract gives the calcium-containing-medium context. |
| source-17 | doi:10.1242/jcs.096941; https://pmc.ncbi.nlm.nih.gov/articles/PMC3516377/ | supports | The source control A54-e18 carries nit1-1, ac17 and sr1 and is described as wild type for motility. It is not an unqualified ancestral genotype. pf19 and pf15 came from the collection, and the double mutant combines pf19 with an insertional pf15 allele. The pf19 T-to-C change gives L277S in KAT1/p60 and was confirmed in separate genomic/cDNA preparations. BAC and a roughly 6 kb single-coding-sequence subclone rescue motility and central-apparatus assembly. Those are distinct endpoints from induced flagellar release. N-terminal GST fusions were expressed in Rosetta-gami bacteria under controlled induction and purified under non-denaturing conditions. Slide-bound polymerized microtubules received protein and 1 mM ATP, with buffer-only controls. The readout is a paired 0/20-minute decrease in image mean grey value after matched thresholding, interpreted as severed pieces washing out. It is not a direct count of individual break events or a catalytic rate. At least 10 image sets were analyzed per group, without an explicit independent protein-preparation count. Original Figure 2 shows two representative WT image pairs plus mutant and buffer pairs. Reported losses are about 40% for WT versus 16% for mutant/control, with Student t-test P 0.0005 and 0.98 respectively. Error-bar type and test pairing are not specified here and are not inferred. The screen began with 2112 transformants from three transformations for each of two constructs, then selected 90 motility-defective strains and three PF20-deficient isolates A5/G3/H6. All three use the nt 79-98 target. Southern RFLPs distinguish integration sites. Checks of KAT1/PF15/PF20 constrain selected alternatives without proving absence of every off-target effect. Northern analysis reports residual transcript levels before and 45 minutes after deflagellation. Protein depletion could not be measured because a suitable antibody was unavailable. Selected central-apparatus defects and transcript reduction are not null alleles or unbiased phenotype-frequency estimates. The original Figure 5A plots 100% flagellar loss after pH 4.5 shock for WT, p60-GFP, pf19, pf15, pf15pf19 and the displayed A5 amiRNA strain. Its axis says n=100. The text reports the response for all three amiRNA strains, but G3/H6 are not separate bars in this panel. No culture-replicate count or uncertainty is supplied by those 100 scored cells. This supports retained shedding under the tested perturbations, not a universal independence of all katanin functions or every stimulus. The fixed images show anti-acetylated-tubulin-positive remnants next to divided cells still inside the mother wall, with three WT/pf19/pf15 images and one each for A5/G3/H6. These premitotic basal-body-release remnants are a different endpoint from acute flagellar autotomy. The authors rely on an earlier EM study for remnant identity. These fluorescence images are not a new ultrastructural demonstration of the cut site or proof of native force generation. Equal inocula were counted at 24/48/72 hours in TAP under constant light. The paper reports no discernible growth differences and no clumpy phenotype. Culture density is not a direct cell-cycle-phase assay. Double-mutant cell-cycle behavior is data not shown. Figure 6 caption was read but its pixels were not freshly inspected, and equivalence of every division process is not established. The retained exact excerpt concerns p60 microtubule-severing activity in these experiments. The authors explicitly state the mutations are not null and cannot exclude another essential p60 function. Potential Kat2/spastin compensation and antibody cross-reactivity are hypotheses, not demonstrated rescue mechanisms. Comparisons with older antibody/RNAi studies do not prove those results erroneous. The source offers a bounded challenge to a universal p60-severing model, not a positive causal edge assigning another severase. All main text, Methods and six figure captions were read, with fresh original pixels for Figures 2 and 5. The supplementary figures/table and original pixels for Figures 1/3/4/6 were not freshly acquired. Europe PMC fullTextXML returned HTTP 500. Efetch returned valid identity and abstract metadata with no article body. Ordinary public PMC HTML subsequently supplied the full article. A follow-up web read returned a browser check. These are representation-specific access results, not evidence that the article or its supporting data are absent. |
| source-18 | source:pmc:PMC3516377:figure2; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/eb70/3516377/f59a79a2d228/jcs-125-14-3357-f02.jpg | supports | N-terminal GST fusions were expressed in Rosetta-gami bacteria under controlled induction and purified under non-denaturing conditions. Slide-bound polymerized microtubules received protein and 1 mM ATP, with buffer-only controls. The readout is a paired 0/20-minute decrease in image mean grey value after matched thresholding, interpreted as severed pieces washing out. It is not a direct count of individual break events or a catalytic rate. At least 10 image sets were analyzed per group, without an explicit independent protein-preparation count. Original Figure 2 shows two representative WT image pairs plus mutant and buffer pairs. Reported losses are about 40% for WT versus 16% for mutant/control, with Student t-test P 0.0005 and 0.98 respectively. Error-bar type and test pairing are not specified here and are not inferred. |
| source-19 | source:pmc:PMC3516377:figure5; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/eb70/3516377/25637ebea07a/jcs-125-14-3357-f05.jpg | supports | The original Figure 5A plots 100% flagellar loss after pH 4.5 shock for WT, p60-GFP, pf19, pf15, pf15pf19 and the displayed A5 amiRNA strain. Its axis says n=100. The text reports the response for all three amiRNA strains, but G3/H6 are not separate bars in this panel. No culture-replicate count or uncertainty is supplied by those 100 scored cells. This supports retained shedding under the tested perturbations, not a universal independence of all katanin functions or every stimulus. The fixed images show anti-acetylated-tubulin-positive remnants next to divided cells still inside the mother wall, with three WT/pf19/pf15 images and one each for A5/G3/H6. These premitotic basal-body-release remnants are a different endpoint from acute flagellar autotomy. The authors rely on an earlier EM study for remnant identity. These fluorescence images are not a new ultrastructural demonstration of the cut site or proof of native force generation. |
| source-20 | source:uniprot:chlamydomonas-autotomy-full-locus-and-alias-candidates:json; https://rest.uniprot.org/uniprotkb/search | context_only | The bounded query returns five entries: three full-length reference-proteome candidates for the study loci plus two FA1 entries. Q6SYB0 is a 43-residue fragment and Q9M4X9 is an 1787-residue FA1 sequence without the selected proteome link. Neither is substituted as a Fa2/TRP15/FAP16 example. The earlier zero-hit gene/annotation queries were not evidence of protein absence. The current genome-associated Fa2 reference A0A2K3DLA6 has entry version 3, sequence version 1 and 618 residues, exactly identical at every position to experimentally linked Q8S3U7. Both cross-reference XP_001692604.1 and the CHLRE_07g351150v5 locus context. This resolves a qualifying reference-proteome example for the represented Fa2 role. It does not make the older Q8S3U7 entry satisfy the proteome rule or authenticate every experimental strain, tag or mutant construct. A0A2K3DEN8 is 2340 residues, entry 29/sequence 1, at CHLRE_09g397142v5, agreeing with the source Figure 1 and supplementary Table S2 gene label and Figure 2 protein length. All six source Table 3 protein-variant starting residues match the current sequence: L139,W560,G692,P1133,P1155,A1724. The current residue 138 is Q, so the source Figure 2 L138FS versus Table 3 L139fsX221 difference is not silently reconciled. Native Table 3 instead labels Cre09.g396142. Its relationship to the figure/SI label remains unresolved. This is a locus-qualified candidate, not proof of an identical complete historical experimental sequence or measured calcium-channel conductance. A0A2K3DR49 is 1749 residues, entry 33/sequence 1, at CHLRE_06g303400v5, consistent with source Table 3/Table S3 and the Figure 3 full-length model. Current residue 841 is Y, matching the Y841* allele label. This does not explain the figure 700-aa truncation model or splice-site/exon discrepancy. Current Fa2 also has Q129, G163, G592 as reported for the later screened variants, in addition to K46 from the 2004 construct. These coordinate checks are identity context and do not sequence the original mutants anew. The table gives seven characterized adf1 alleles in total: six named protein changes and the adf1-3 deletion. These correspond to three older and four new alleles, agreeing with the Results count of seven. The initial private canary wording Seven coding alleles plus the deletion is superseded by this explicit count. The deletion is not an eighth independently characterized allele. Unidentified alleles remain distinct and are not assigned an invented variant. |
| source-21 | source:uniprot:proteomes:UP000006906:json; https://rest.uniprot.org/proteomes/UP000006906.json | context_only | The authority identifies the reference proteome as Chlamydomonas reinhardtii taxon 3055, strain CC-503, assembly GCA_000002595.3. The three selected entries explicitly link this proteome on chromosomes 9, 7 and 6 respectively. CC-503/cw92 mt+ is the reference genome context. It is not identified with Hilton 137c/CC-125, mapping S1D2/CC-2290, B214/G1, the 2004 fa2-1 background, or all other laboratory stocks. Descriptive gene-count prose and numeric fields are not used as causal evidence. |
| source-22 | source:interpro:IPR002153:json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002153/ | context_only | IPR002153 denotes canonical TRPC, whereas the Hilton phylogeny places algal TRP15 outside the established metazoan TRP subfamilies. Its native UniProt cross-reference is retained as an annotation, but this narrow canonical-family term is not accepted as an exact whole-role grounding for TRP15. A reviewed label-only decision is appropriate. IPR050630 is an EML-like WD-repeat family, compatible with the source FAP16 family context and current entry cross-reference. The family description is explicitly unreviewed LLM text and is excluded from functional evidence. Neither family annotation supplies stimulus gating, docking, severing activity or universal autotomy dependence. |
| source-23 | source:interpro:IPR050630:json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050630/ | context_only | IPR002153 denotes canonical TRPC, whereas the Hilton phylogeny places algal TRP15 outside the established metazoan TRP subfamilies. Its native UniProt cross-reference is retained as an annotation, but this narrow canonical-family term is not accepted as an exact whole-role grounding for TRP15. A reviewed label-only decision is appropriate. IPR050630 is an EML-like WD-repeat family, compatible with the source FAP16 family context and current entry cross-reference. The family description is explicitly unreviewed LLM text and is excluded from functional evidence. Neither family annotation supplies stimulus gating, docking, severing activity or universal autotomy dependence. |

## Limits And Additional Notes

- The graph is a representative Chlamydomonas contribution model, not a complete biochemical pathway or a universal requirement across microbial eukaryotes. Its three protein-to-release edges are parallel. Basal axonemal shedding, slow resorption, premitotic basal-body release, failed assembly and generic nonmotility remain distinct endpoints. Molecular order, the native calcium sensor, direct Fa2 substrate and physical severing catalyst remain unresolved.
- Hilton 2016 was assessed in complete native article text, all ten original PDF pages, four main figures, three main tables and all three original supplemental tables. Source 137c mt+ CC-125 and mapping S1D2 CC-2290 are distinct stocks. TAP at 21 C and the six-hour 33 C comparison condition the assays. The control-normalized decrease in biflagellate cells per 100 cells is not a direct count of detached flagella or proof that every responding cell loses both. Added buffer and dibucaine solution concentrations are not silently called final concentrations.
- The screen recovered 36 mutants from 46,500 colonies, with a 27,500-colony plate-screen component. Selection and screening sensitivity prevent prevalence inference. Seven assigned adf1 alleles comprise six protein variants and one deletion. The confirmed count is seven. TRP15 mapping, lesions and a single BAC-fragment rescue support contribution, but the rescuing region contains eleven genes. Regional sequence recovery and backcrosses do not establish isolated-protein sufficiency, direct calcium conductance or acid gating.
- Source Figure 1 and supplemental Table S2 identify Cre09.g397142 whereas Table 3 labels Cre09.g396142 with a different annotation-version context. The Figure 2 L138FS label differs from Table 3 L139fsX221. Current reference residue 138 is Q and residue 139 is L. The relation is not silently repaired. Source primer-position and variant-caller differences also remain. Variant-coordinate matches do not authenticate every historical allele or complete experimental sequence.
- Two FAP16 alleles show condition-dependent acid-response defects with substantial dibucaine responsiveness. Each yielded one rescued line among 200 screened with a ten-gene BAC. The source splice-site/exon statements and Y841* versus a plotted 700-aa product remain inconsistent. No direct FAP16 docking, native localization, calcium sensing or severing activity is established. ADF2/ITPK1 and ADF4/glycosyltransferase single-allele candidates are not added as causal nodes.
- Hilton figure panels report distinct replicate counts and SD/SEM, not one pooled precision estimate. Supplemental Table S1 has 25 rows and 24 unique displayed sample names because adf1-3R appears in two runs. It does not by itself authenticate all 29 WGS strains described in the main text. Whole-genome and local BAC-region coverage differ. MiSeq unique-variant percentages differ between table and prose. Supplemental phylogenetic comparison sequences are not additional phenotype demonstrations.
- Mahjoub 2004 native full text and all nine captions were read, with original pixels specifically for Figures 1, 4 and 7. Tagged genomic FA2 complementation supports the induced-release role. The K46R substitution fails to rescue shedding while expression and gross localization are retained and other assayed cell-cycle features are restored. The presumed catalytic defect is based on kinase analogy. Fa2 enzyme activity and its phosphorylation substrate were not measured. The 320 by 440 pixel Figure 7 supports qualitative panel interpretation, not newly digitized fine values.
- Fa2 localization uses a functional tagged rescue because endogenous immunofluorescence failed. Different dibucaine concentrations/protocols underlie fractionation and fixed coverslip experiments. Fixed proximal signal on detached flagella does not track force production or identify a severase. Cell-volume and mitotic-index cell counts are not independent-culture counts. Other original figure pixels and mouse heterologous observations are outside the selected mechanistic claim. Mouse localization does not establish a microbial autotomy dependency.
- The unreviewed Fa2 reference A0A2K3DLA6 has 618 residues, entry 3/sequence 1, and is identical over the complete sequence to Q8S3U7, whose native record links the Fa2 sequence-characterization publication. A0A2K3DLA6 qualifies through UP000006906. Q8S3U7 itself has no qualifying proteome or experimental PDB link and remains excluded as an example. CC-503/cw92 mt+ assembly GCA_000002595.3 is not authenticated as 137c/CC-125, B214/G1 or all experimental mutant/tagged stocks. The 2002 sequence publication is native abstract/identity context, not freshly inspected full Methods or figures.
- Current TRP15 and FAP16 references match source loci, protein lengths and selected mutation-start residues, but remain qualified context rather than exact historical experimental-sequence examples. IPR051131 and IPR050630 identify generic NIMA and EML-like families. Their unreviewed LLM descriptions are excluded from functional evidence. IPR002153 canonical TRPC is not accepted as exact algal TRP15 identity. The inspected locked GO terms for cilium disassembly/resorption, generic microtubule severing and ATPase activity do not exactly identify the selected release process. This is a bounded candidate review, not global term absence.
- Parker 2003 was freshly read as complete native article text, all eight captions and a native abstract. Earlier PDF and pixel inspection remains historical. Free flagella at six hours minus time zero and fixed flagellar lengths are distinct measurements. Low-calcium HEPES was not calcium-free. Buffer exchange induced a confound and required adaptation. Temperature and culture matching matter. Regulatory signal X, IFT-to-severing and ratcheting models remain hypotheses. The phenotype example uses the independent Hilton control, not an inferred temperature-induced response of Parker B214.
- Dymek 2012 native full text and all six captions were read, with fresh original Figures 2 and 5. The purified microtubule-loss assay and the intact-cell pH-shock assay have different endpoints. Image-set counts are not independent protein preparations. Figure 5A displays WT, p60-GFP, pf19, pf15, pf15pf19 and A5, whereas all three amiRNA strains are described in text. Its n=100 axis does not establish culture replication. Transcript knockdown is not measured protein depletion. Tested mutants are not nulls. Premitotic remnants in Figure 5B are not the acute autotomy endpoint. The p60 result does not exclude every katanin function or demonstrate compensatory severases.
- Twenty-three selected native objects cover five publications and authority/inventory records. Eight exact excerpts include two root items, one retained mechanistic limitation and five new graph/protein occurrences. Failed Europe PMC responses, metadata-only PMC efetch representations and a download-preparation HTML page are retained privately and excluded as full text. The new Hilton archive inventory and four selected PDF digests are verified. The historical supplementary-index mismatch is not rewritten. Remaining figure pixels, Dymek supplements, raw sequences and movies were not comprehensively reanalyzed.
- Actual library receipts distinguish durable pending publication from successful sharing. Generic failed get commands do not establish remote absence. Unknown redistribution rights remain unknown. Fresh CBORG probes returned budget errors and supplied no evidence. Public web, legal LBNL/native routes and retained originals supplied the scientific checks. No paid provider, outbound message, independent-agent review, human sign-off or exhaustive notice clearance is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T074452Z-eukaryotic-flagellar-autotomy-contributions
kind: record
repository: culturebotai/TraitMech
title: Protein contributions to flagellar autotomy in Chlamydomonas
started_at: '2026-12-15T18:14:20Z'
finished_at: '2026-12-16T07:44:52Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author conducted this assessment. Independent and human
    review remain outstanding.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The genetic comparisons support parallel contributions from Fa2, TRP15 and
  FAP16 to induced flagellar shedding. Their molecular order and the enzyme that severs
  the axoneme remain unresolved.
source:
  git_revision: 74f9ab461ac6b3595b0c9e097c012814e52bdbf7
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 14d6e91868383324281b0e2fdbdf5de243777a4a59a0e4097b8fc4c0e6c64ab9
    role: context
  - path: app/dashboard/priority.json
    sha256: ed8aaef6a744a567611c1ec8dbf8d603217e777c936d0d6a40eeb06b75e52419
    role: context
  - path: app/discussions/data.js
    sha256: 87a13387e1124c99878170ffd1874a232bf472bbe0b86e8fd3dd6abf94b220fe
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/eukaryotic_flagellar_autotomy.yaml
    sha256: 96dcc00dc0970cafe5a106167cfbb136d144469d5d0602265af9d6cb06d421f5
    role: target
  - path: data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml
    sha256: e16e6a6d660b7d51ab966d9f4e76039d6dbf44e04715f240296e380142bd0158
    role: context
  - path: data/traits/physiology/eukaryotic_flagellar_resorption.yaml
    sha256: 65957644e830b10ed89319357145f7d113920bd2a61d642bc3e8f27927c6b8b2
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
  - path: history/records/eukaryotic_flagellar_autotomy/2026-10-15T080109Z-codex-566021.yaml
    sha256: 0424adcc0f610f47cad9a38d4c5fab405aff579128cdefcaaade57251c547fa5
    role: context
  - path: history/records/eukaryotic_flagellar_autotomy/2026-12-16T064334Z-codex-eb1bb9.yaml
    sha256: 7d6fa8c7342d416af2bb971f838c49550f2742587f149af5fd77e577d3a27727
    role: context
  - path: history/records/eukaryotic_flagellar_resorption/2026-10-15T160819Z-codex-d37ea9.yaml
    sha256: e2a6148a09bf6d1d58faca085cbc57460d7e2cd19c8ff8dcb30699b6441f0015
    role: context
  - path: history/records/eukaryotic_flagellar_resorption/2026-10-15T170635Z-codex-b0d688.yaml
    sha256: 43af184133cc8068e86cd4c1eb48260645c935af518609ef5738f6db4c909ce8
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 675a9ec9411f488ba7ed232139b740e3aeeeb7f69c9cad09b37b82ea9b726032
    role: context
  - path: pages/category/physiology.html
    sha256: f894ea1c58aba3fbd60c2615d972b4d8ea51cb7d3ed288edd610b07fbea424f9
    role: context
  - path: pages/data/traits.json
    sha256: 7194962f6830c31c320825eb9674d504cf734455434eba7f1b94ebfde94f49f3
    role: context
  - path: pages/traits/physiology/eukaryotic_flagellar_autotomy.html
    sha256: a79ada899b392b0e296e7da644325d967e9386d8dabcb37f12ad9a48dd3dd4d7
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8f13011be953da94c4d70f3d0c48f1503eb6653fdf53ac3ddf4101659ad27ace
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 365cf012e57b9823056af24bf1f2f81c4d28c30b2cd1be2ae71ce3accc68cfbf
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0c7b1ec2509907c8dd1e31f84f92861907c1609f98b8f838d671564af856cd9a
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: d2e53a87f93639eca2ab4f55ae79381641d1cc3c8ba3032aa47a25b7abc51c74
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9846beb33468eeeb226e8db3630787191023385cb0f34740fccc8e983813996e
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f3b80892318c1f3ffee6fcdbebadfaca9110edfd2ee8141da18725be961becfc
    role: context
  - path: research/eukaryotic_flagellar_autotomy-causal-research-2026-12-15.md
    sha256: eab3bb876587a96866dd3d2b4dab00920c3faf0b18520d1c3f7177ed839e4451
    role: context
  - path: research/eukaryotic_flagellar_autotomy-causal-sources-2026-12-15.json
    sha256: bccf8669c479ed79a554fd8c8be1b45766922fac57ac1642afabbef114123e5e
    role: context
  - path: research/traits/physiology/eukaryotic_flagellar_autotomy-source-verification.json
    sha256: fa3ac61aee0bf9afcb56ea34ed685eb0f5d79b5e90ddec82c36a9dc8b4cb22a5
    role: context
  - path: research/traits/physiology/eukaryotic_flagellar_resorption-source-verification.json
    sha256: 546ed21f2c6b3abed59883db4a357a64e31641d97c319cca08c11cf1fa1995bd
    role: context
  - path: reviews/structured/20261015T081900Z-flagellar-autotomy-receipt/review.yaml
    sha256: f769ea9e2620484a2015ff69723c768e13e9c3983d8ab0c15860fe0af40656c4
    role: context
  - path: reviews/structured/20261015T090714Z-eukaryotic-flagellar-autotomy/review.yaml
    sha256: 3f62397b82f204d0137b1d34083d4a3cb2982158471546336dccbee8e8d7c8bc
    role: context
  - path: reviews/structured/20261015T170517Z-eukaryotic-resorption-replication-finding/review.yaml
    sha256: 65a4177bcaf10417d1f503ff032233fcfb16a0f746d05593adf90bb21e231ccd
    role: context
  - path: reviews/structured/20261015T173248Z-eukaryotic-flagellar-resorption/review.yaml
    sha256: 1c19432e55a8e9cd72618a6e4d852642b5e72c443ad86a685f118ecbf2ff0f03
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_eukaryotic_flagellar_resorption_trait.py
    sha256: e38fe2b7d91dd7a4d7e2e190b51cb3317094a8c69b2534ed098fb8417b2ae4ba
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
- target_id: traitmech:000731
  path: data/traits/physiology/eukaryotic_flagellar_autotomy.yaml
  label: eukaryotic flagellar autotomy
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, five nodes and four edges, one qualified Fa2 reference,
    one laboratory phenotype example, both root excerpts, retained p60 limitation,
    discussions, history and affected products.
  selection: The assessment covers the entire record and every node and edge.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000731
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Fa2 original Figures 2, 3, 5, 6, 8 and 9, Dymek original Figures 1, 3,
      4 and 6 and Dymek supplements were not freshly inspected. Parker earlier image
      assessments remain historical. Mahjoub 2002 supplies abstract/sequence-identity
      context. Raw WGS, movies and all historical stocks were not independently reanalyzed.
  - target: Unestablished molecular intermediates
    reason: No direct TRP15 conductance, Fa2 substrate, FAP16 docking, physical severing
      catalyst, protein order, isolated-protein sufficiency or universal katanin dispensability
      is asserted.
  - target: Independent review and exhaustive surveillance
    reason: Author self-review. CBORG budget failures supplied no scientific evidence
      and do not establish a continuing outage. No human sign-off or exhaustive correction/retraction
      clearance is claimed.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000731
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000731
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The committed files for this record and the shared product checks match
    the reviewed revision.
  target_ids:
  - traitmech:000731
  command: uv run --offline python .temp/causal-20261210/inspect_paired_final_v1.py
    flagella v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Search entries and rendered graphs match the two records. Other protein
    uses, mapping ownership and ontology versions are preserved.
  target_ids:
  - traitmech:000731
  command: uv run --offline python .temp/causal-20261210/verify_paired_products_v2.py
    flagella v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Verified the hashes of 23 original files and 8 excerpt occurrences for
    this record. The source manifest distinguishes verified receipts from queued items.
  target_ids:
  - traitmech:000731
  command: uv run --offline python .temp/causal-20261210/verify_flagellar_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: The paired check covered both drafts and the corpus. Schema, predicate,
    graph, quotation, grounding and discussion checks passed.
  target_ids:
  - traitmech:000731
  command: uv run --offline python .temp/causal-20261210/check_paired_mechanisms_v2.py
    flagella check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The accession audit passed for the qualified Fa2 reference.
  target_ids:
  - traitmech:000731
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/eukauto-canary --out .temp/causal-20261210/eukauto-canary-uniprot.tsv
    --accession A0A2K3DLA6
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: Bounded live abstract comparison
  status: passed
  required: true
  summary: Two excerpts matched abstracts and six were inconclusive outside abstracts.
    All eight independently match retained native source text.
  target_ids:
  - traitmech:000731
  command: just verify-snippets --record .temp/causal-20261210/eukauto-record-draft.yaml
    --out .temp/causal-20261210/eukauto-live-snippets.tsv --delay 3
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1534/g3.116.034264
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: 'CC-125 137c mt+ and mapping strain S1D2 CC-2290 are distinct stocks. TAP
    plates at 21 degrees C and constant light, low-N media for gametogenesis, and
    33 degrees C for six hours condition the assays. The UV screen recovered 36 strains
    from 46500 colonies, 30 adf and six fa; 27500 colonies used a phototaxis/absorbance
    screen followed by direct microscopy. Selection and screen sensitivity prevent
    population-frequency extrapolation. Acid buffer contains 40 mM sodium acetate
    pH 4.5 and 1 mM CaCl2 and is added at 1.25 volumes. Dibucaine solution is 150
    micromolar added at one volume. These reagent concentrations are not silently
    called final assay concentrations. Cells are fixed after 45 seconds. Percentage
    deflagellation is the relative decrease in biflagellate cells per 100 counted
    cells, not a direct count of released flagella. The retained root excerpt is bounded
    to the tested 21/33 degree comparison, not arbitrary temperature. Mapping, multiple
    TRP15 coding alleles, a 1.9 kb adf1-3 deletion and BAC complementation support
    an ADF1/TRP15 contribution to acid-induced deflagellation. The successful EcoRI-digested
    BAC 24I14/PTQ8981 contains 11 intact genes. One rescued transformant, backcrosses
    and restored sequence coverage do not become isolated-protein sufficiency. Seven
    assigned alleles comprise six protein changes plus one deletion. Table 3 includes
    additional unidentified alleles. The reference uses genome v5/v5.5, distinct from
    the CC-125 stock. The native Table 3 ID is Cre09.g396142. The subsequently inspected
    Figure 1 and supplementary Table S2 label Cre09.g397142. The relationship to the
    Table 3 label remains unresolved. Preserve the paper internal discrepancies: primer
    location is downstream in Methods but upstream in Results/caption. Methods assigns
    structural variant calling to Manta while Results refers to Strelka for the deletion.
    FAP16 adf3-1 is c.2731-1G>A/exon20 in Table 3 but C>G/before exon19 in prose.
    These are reported differences, not inferred corrections, allele authentication
    or a demonstrated analysis-code defect. Two adf3/FAP16 alleles show deficient
    acid-induced shedding with near-wild-type dibucaine responses. Each has one BAC
    24K24/PTQ9022-complemented strain among 200 screened. The 73 kb BAC has ten predicted
    genes. FAP16 is the only gene with called variants in both strains within the
    BAC, with different 14.5/35.1-fold coverages and Q-score threshold. This supports
    a contribution to the stimulus response, not isolated sufficiency, direct binding,
    calcium conductance or native severing activity. FAP16 docking/localization remains
    explicitly speculative. ADF2 and ADF4 remain unassigned. ITPK1 W71* and glycosyltransferase
    D780N are single-allele candidates lacking tight linkage, not demonstrated causal
    genes. ADF4 phenotype strengthens after 48 hours low nitrogen or older cultures,
    but a gametogenesis-specific cause is not established. Neither candidate is eligible
    for a causal node solely from this paper. TRP15 as acid-activated calcium-entry
    route and FAP16 as connector to severing are proposed, not direct conductance
    or interaction measurements here. The screen is not saturated and the severing
    protein/calcium sensor remain unresolved. Figures report separate replicate counts
    and SD/SEM: 1C three/SD, 2B at least two/SEM, 3A two/SD, 3B four/SD, 4A three/SD
    and 4B four/SD. No universal mechanism across eukaryotic taxa, compulsory premitotic
    role, exact molecular order or p60 dispensability follows. Fresh visual reading
    of all ten original PDF pages, all four main figures and all three main tables.
    The main scientific text also read in native JATS. Bibliographic entries are not
    individually source-verified, and raw WGS data are not reanalyzed. PDF page 2
    shows TRP15 as Cre09.g397142 in a diagram labeled Phytozome v10 transcripts/genes.
    Table 3 on page 5 labels TRP15 Cre09.g396142 and explicitly says gene ID v5.5.
    Preserve both labels and annotation contexts. Current authority matching must
    resolve their relation rather than silently correcting either. Figure 1B depicts
    the 47.3 kb EcoRI region and multiple genes. The rescue is a BAC-fragment complementation,
    not an isolated TRP15-only transgene. Figure 1C reports three independent experiments
    with SD. PDF page 6 shows 2340 aa TRP15, adf1-15 L138FS and adf1-3 delta1-173.
    Table 3 instead labels adf1-15 L139fsX221 and provides a genomic deletion. Keep
    numbering differences explicit. Mutants retain varying nonzero responses. Their
    phenotype is not universally complete loss. PCR has IFT20 internal control and
    restoration in adf1-3R. It is not a native channel conductance assay. Figure 2B
    reports at least two independent experiments with SEM. Phylogenetic placement
    alone does not prove calcium selectivity or acid gating. PDF page 7 depicts full
    FAP16 as 1749 aa/192 kDa and predicted adf3-1/adf3-2 products as 656/700 aa and
    73/78 kDa. Table 3 and Results name adf3-2 Y841*, whose relation to the plotted
    700-aa product is unresolved here. Preserve the Table 3 splice-acceptor G>A/exon20
    versus Results C>G/before-exon19 discrepancy. The plot shows partial, condition-dependent
    acid responses and substantially retained dibucaine responses. BAC complementation
    approaches control values, but the BAC contains ten genes. No isolated FAP16 sufficiency,
    direct docking, localization or severing activity is demonstrated. Figure 3A reports
    two independent experiments/SD and 3B four/SD. PDF page 8 confirms the retained
    WT root excerpt in its 21/33-degree, six-hour assay context. The adf2-1 response
    is temperature-conditioned rather than a binary universal defect. Nutrient-conditioned
    adf4-1 shedding does not authenticate the proposed glycosyltransferase candidate.
    Figure 4A reports three independent experiments/SD and 4B four/SD. All three native
    tables were read row by row and visually checked. The scoring denominator is the
    control-normalized change in biflagellate cells per 100 cells. Released flagella
    were not directly counted in this assay. Buffer and dibucaine concentrations denote
    added solutions, not silently recalculated final concentrations. Multigene BAC
    boundaries, mutation-screen selection, distinct sequencing platforms, reference
    annotation versions and the source primer/caller discrepancies remain explicit.
    Read all 25 rows, including two adf1-3R sequencing runs, representing 24 unique
    displayed sample names. The main text reports WGS on 29 strains. This table does
    not by itself authenticate every reported strain/run. MiSeq adf2-1 and adf3-1
    display 26.3% and 37.6% unique variants, whereas main prose says 60-70% for MiSeq.
    Retain the difference without recomputing or inferring a pipeline defect. Whole-genome
    coverage in this table is distinct from local BAC-region coverage in the main
    text. Read lengths 101/126/151, quality scores and per-sample variant counts are
    source-specific, not pooled replicate precision. The original rotated table was
    visually read. Its main grid is not represented in the pdftotext output. CrTRP15
    is linked to Cre09.g397142, matching Figure 1 and differing from Table 3 v5.5
    Cre09.g396142. This is a gene-model label, not an authenticated current protein
    accession. CrPKD2 Cre17.g715300 and CrShaker Cre10.g432550 are separate phylogenetic
    context entries. Neither is substituted as the TRP15 example. All other columns
    provide cross-taxon comparison sequences, not additional microbial autotomy evidence.
    Read all 19 displayed gene/protein rows. Cr_FAP16 is linked to Cre06.g303400,
    matching the main Table 3. Cr_MOT51 Cre03.g178050 and Cre12.g538850 are distinct
    entries. The table mixes gene-model labels and protein accessions across taxa.
    It does not establish an exact present-day FAP16 protein sequence, experimental
    stock identity or an EML-wide autotomy requirement. The observed, untruncated
    PMC5068960.1 listing has 12 keys. The selected main PDF and three supplemental
    PDF tables match their listed lengths and MD5 ETags. The main PDF also matches
    the historical recorded SHA. This new reading is separately dated and hashed.
    The old supplementary-index mismatch is not silently corrected or treated as a
    scientific validity judgment. The unselected index, separate original image JPEGs,
    text/XML duplicates and metadata JSON were not newly acquired in this step. The
    table gives seven characterized adf1 alleles in total: six named protein changes
    and the adf1-3 deletion. These correspond to three older and four new alleles,
    agreeing with the Results count of seven. The initial private canary wording Seven
    coding alleles plus the deletion is superseded by this explicit count. The deletion
    is not an eighth independently characterized allele. Unidentified alleles remain
    distinct and are not assigned an invented variant.'
  snapshot_sha256: 8d171de3c1547281bf42cf99ddc0b737487504ffca3ae152db297d1bdd990590
- evidence_id: source-2
  kind: database
  reference: source:pmc:PMC5068960:cloud-listing:xml
  locator: https://pmc-oa-opendata.s3.amazonaws.com/
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: The observed, untruncated PMC5068960.1 listing has 12 keys. The selected
    main PDF and three supplemental PDF tables match their listed lengths and MD5
    ETags. The main PDF also matches the historical recorded SHA. This new reading
    is separately dated and hashed. The old supplementary-index mismatch is not silently
    corrected or treated as a scientific validity judgment. The unselected index,
    separate original image JPEGs, text/XML duplicates and metadata JSON were not
    newly acquired in this step.
  snapshot_sha256: 91c74809af69aeb262bc11dd16dc29f8e18f0ae62727c7137e00f7814485f3b3
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1534/g3.116.034264
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5068960.1/PMC5068960.1.pdf
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: Fresh visual reading of all ten original PDF pages, all four main figures
    and all three main tables. The main scientific text also read in native JATS.
    Bibliographic entries are not individually source-verified, and raw WGS data are
    not reanalyzed. PDF page 2 shows TRP15 as Cre09.g397142 in a diagram labeled Phytozome
    v10 transcripts/genes. Table 3 on page 5 labels TRP15 Cre09.g396142 and explicitly
    says gene ID v5.5. Preserve both labels and annotation contexts. Current authority
    matching must resolve their relation rather than silently correcting either. Figure
    1B depicts the 47.3 kb EcoRI region and multiple genes. The rescue is a BAC-fragment
    complementation, not an isolated TRP15-only transgene. Figure 1C reports three
    independent experiments with SD. PDF page 6 shows 2340 aa TRP15, adf1-15 L138FS
    and adf1-3 delta1-173. Table 3 instead labels adf1-15 L139fsX221 and provides
    a genomic deletion. Keep numbering differences explicit. Mutants retain varying
    nonzero responses. Their phenotype is not universally complete loss. PCR has IFT20
    internal control and restoration in adf1-3R. It is not a native channel conductance
    assay. Figure 2B reports at least two independent experiments with SEM. Phylogenetic
    placement alone does not prove calcium selectivity or acid gating. PDF page 7
    depicts full FAP16 as 1749 aa/192 kDa and predicted adf3-1/adf3-2 products as
    656/700 aa and 73/78 kDa. Table 3 and Results name adf3-2 Y841*, whose relation
    to the plotted 700-aa product is unresolved here. Preserve the Table 3 splice-acceptor
    G>A/exon20 versus Results C>G/before-exon19 discrepancy. The plot shows partial,
    condition-dependent acid responses and substantially retained dibucaine responses.
    BAC complementation approaches control values, but the BAC contains ten genes.
    No isolated FAP16 sufficiency, direct docking, localization or severing activity
    is demonstrated. Figure 3A reports two independent experiments/SD and 3B four/SD.
    PDF page 8 confirms the retained WT root excerpt in its 21/33-degree, six-hour
    assay context. The adf2-1 response is temperature-conditioned rather than a binary
    universal defect. Nutrient-conditioned adf4-1 shedding does not authenticate the
    proposed glycosyltransferase candidate. Figure 4A reports three independent experiments/SD
    and 4B four/SD. All three native tables were read row by row and visually checked.
    The scoring denominator is the control-normalized change in biflagellate cells
    per 100 cells. Released flagella were not directly counted in this assay. Buffer
    and dibucaine concentrations denote added solutions, not silently recalculated
    final concentrations. Multigene BAC boundaries, mutation-screen selection, distinct
    sequencing platforms, reference annotation versions and the source primer/caller
    discrepancies remain explicit.
  snapshot_sha256: 82ffecba6256551e65400492d97cea7d954b7cd31cbfb97f94104928966dbaf7
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:PMC5068960:TableS1.pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5068960.1/supp_g3.116.034264_TableS1.pdf
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: Read all 25 rows, including two adf1-3R sequencing runs, representing 24
    unique displayed sample names. The main text reports WGS on 29 strains. This table
    does not by itself authenticate every reported strain/run. MiSeq adf2-1 and adf3-1
    display 26.3% and 37.6% unique variants, whereas main prose says 60-70% for MiSeq.
    Retain the difference without recomputing or inferring a pipeline defect. Whole-genome
    coverage in this table is distinct from local BAC-region coverage in the main
    text. Read lengths 101/126/151, quality scores and per-sample variant counts are
    source-specific, not pooled replicate precision.
  snapshot_sha256: 85207b75ebcacf736183cab02891b3c34ba7757c5dfc12425450a04642d64467
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:PMC5068960:TableS2.pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5068960.1/supp_g3.116.034264_TableS2.pdf
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The original rotated table was visually read. Its main grid is not represented
    in the pdftotext output. CrTRP15 is linked to Cre09.g397142, matching Figure 1
    and differing from Table 3 v5.5 Cre09.g396142. This is a gene-model label, not
    an authenticated current protein accession. CrPKD2 Cre17.g715300 and CrShaker
    Cre10.g432550 are separate phylogenetic context entries. Neither is substituted
    as the TRP15 example. All other columns provide cross-taxon comparison sequences,
    not additional microbial autotomy evidence.
  snapshot_sha256: 9aa08952c967fece770de56f536010fe65316b9c76d03d2ca3bbd15fac75e408
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:PMC5068960:TableS3.pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5068960.1/supp_g3.116.034264_TableS3.pdf
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: Read all 19 displayed gene/protein rows. Cr_FAP16 is linked to Cre06.g303400,
    matching the main Table 3. Cr_MOT51 Cre03.g178050 and Cre12.g538850 are distinct
    entries. The table mixes gene-model labels and protein accessions across taxa.
    It does not establish an exact present-day FAP16 protein sequence, experimental
    stock identity or an EML-wide autotomy requirement.
  snapshot_sha256: 81c78442b533cbd4068f9d8b19a9f2ff97ecc4c45f064b5b1b01ed675c25512b
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1091/mbc.e04-07-0571
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC524795/
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The paper lists B214, G1, cc620 and cc621 as wild-type sources and fa2-1
    through fa2-4 as laboratory mutants. It does not authenticate these as one reference
    strain. TAP at 22 degrees C, constant illumination and 1.5% agar are culture conditions.
    The genomic construct spans 4.6 kb. The three HA repeats follow residue 536, with
    ble upstream of the 5-prime UTR. About 30% of 65 transformants express the tagged
    protein and expressers rescue pH-induced deflagellation. This is locus complementation
    in the mutant background, not purified-protein sufficiency or every NEK family
    member. The displayed blot distinguishes wild type, four mutant alleles, untagged
    genomic rescue and HA-tagged rescue, with tubulin loading controls. Endogenous
    anti-Fa2p detects the expected band in wild type and rescue but not the four displayed
    mutants. The HA antibody detects the tagged construct. Endogenous immunofluorescence
    was unsuccessful, so localization relies on the rescued tagged protein. The reported
    second antibody peptide sequence YQAPQYGRRRNPE has 13 residues despite the stated
    inclusive positions 562-575. That numbering mismatch is retained and does not
    authenticate a current protein sequence. Fractionation uses 5 mM dibucaine and
    cell-equivalent lanes, whereas coverslip experiments add a drop of 25 mM dibucaine
    then fix in methanol. Different concentrations and protocols are not pooled. The
    fixed images show green tubulin and red Fa2p-HA near proximal detached flagella.
    The text reports approximately 800 cells and signal on released flagella, including
    partially deflagellated cells, after less than two seconds exposure. These are
    fixed-cell localization observations, not a continuous live trajectory, a force
    measurement or proof that Fa2p catalyzes microtubule severing. The sequence-checked
    construct has an A-to-G substitution at coding base 137, yielding K46R in the
    ATP-binding loop. About 18% of 33 transformants express the expected protein.
    The original Figure 7A shows comparable expressed tagged proteins with tubulin
    control and positive rescue for the wild-type tagged construct but negative rescue
    for K46R. Figure 7B shows the mutant protein at the proximal axoneme. Gross localization
    is retained. K46R is presumptively catalytically inactive by analogy to other
    NEKs. This study does not directly assay Fa2p kinase activity. The experiment
    supports a Fa2 contribution and the importance of this residue for induced shedding,
    not an identified phosphorylation substrate or isolated biochemical severing step.
    Cell-volume distributions use 100 cells per culture and mitotic-index time points
    use 300 fixed cells per strain. These counts are not independent culture-replicate
    counts. Cleavage furrows mark entry into M phase. K46R restores the volume profile
    and earlier mitotic progression despite failure to restore deflagellation, separating
    the assayed functions. Source claims about an approximately four-hour delay are
    not a quantified causal model of every cell-cycle process. The original 320 by
    440 pixel figure supports panel structure and qualitative comparisons. Fine plot
    values are not newly digitized. The fixed-cell regeneration time points in Methods
    include 5, 30, 60 and 90 minutes while Figure 5 caption selects 5, 30 and 90.
    Mating/resorption assays use nitrogen-starved gametes and separate quadriflagellate
    cells. Changes in tagged-protein localization across different fixed cells do
    not establish direct molecule tracking, new-protein transport, or equivalence
    between slow resorption and induced axoneme release. These figure captions were
    read, but their original pixels were not newly inspected. Assembly or priming
    of a severing complex is the authors model, not an observed native binding or
    phosphorylation reaction. The cited older in-vitro calcium/ATP experiment requires
    its own source assessment before it can support an edge. The sensor, direct Fa2
    substrate, physical severing catalyst, and detailed order among Fa2, calcium and
    other components remain unresolved by this study. No universal FA2 or kinase requirement
    across microbial eukaryotes follows. Mouse IMCD-3 cells express introduced Chlamydomonas
    EGFP-Fa2p. Localization in mammalian cilia, centrioles and dividing cells does
    not authenticate an endogenous mammalian ortholog or demonstrate mammalian autotomy
    rescue. The paper explicitly cannot identify a mammalian ortholog from sequence
    alone. These observations are outside the selected microbial graph scope. Their
    figure pixels were not newly inspected.
  snapshot_sha256: f817590d5ad26aad882736d42d7064e030d8b57af5cee4b7835c1aafe086249a
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:PMC524795:figure1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3738/524795/f1764c64cf43/zmk0110428990001.jpg
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The paper lists B214, G1, cc620 and cc621 as wild-type sources and fa2-1
    through fa2-4 as laboratory mutants. It does not authenticate these as one reference
    strain. TAP at 22 degrees C, constant illumination and 1.5% agar are culture conditions.
    The genomic construct spans 4.6 kb. The three HA repeats follow residue 536, with
    ble upstream of the 5-prime UTR. About 30% of 65 transformants express the tagged
    protein and expressers rescue pH-induced deflagellation. This is locus complementation
    in the mutant background, not purified-protein sufficiency or every NEK family
    member. The displayed blot distinguishes wild type, four mutant alleles, untagged
    genomic rescue and HA-tagged rescue, with tubulin loading controls. Endogenous
    anti-Fa2p detects the expected band in wild type and rescue but not the four displayed
    mutants. The HA antibody detects the tagged construct. Endogenous immunofluorescence
    was unsuccessful, so localization relies on the rescued tagged protein. The reported
    second antibody peptide sequence YQAPQYGRRRNPE has 13 residues despite the stated
    inclusive positions 562-575. That numbering mismatch is retained and does not
    authenticate a current protein sequence.
  snapshot_sha256: ccda1669f4a1c4d11340af2ba9d01414cc3d83cf36e35b0aa0abb9f169407915
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:PMC524795:figure4
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3738/524795/7704d7520ea4/zmk0110428990004.jpg
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: Fractionation uses 5 mM dibucaine and cell-equivalent lanes, whereas coverslip
    experiments add a drop of 25 mM dibucaine then fix in methanol. Different concentrations
    and protocols are not pooled. The fixed images show green tubulin and red Fa2p-HA
    near proximal detached flagella. The text reports approximately 800 cells and
    signal on released flagella, including partially deflagellated cells, after less
    than two seconds exposure. These are fixed-cell localization observations, not
    a continuous live trajectory, a force measurement or proof that Fa2p catalyzes
    microtubule severing.
  snapshot_sha256: 9ede312eb49c5003dbbff2beef119377f97b9a3bab14931de9376d2cb0d802e9
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:PMC524795:figure7
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3738/524795/51bdcff4396a/zmk0110428990007.jpg
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The sequence-checked construct has an A-to-G substitution at coding base
    137, yielding K46R in the ATP-binding loop. About 18% of 33 transformants express
    the expected protein. The original Figure 7A shows comparable expressed tagged
    proteins with tubulin control and positive rescue for the wild-type tagged construct
    but negative rescue for K46R. Figure 7B shows the mutant protein at the proximal
    axoneme. Gross localization is retained. K46R is presumptively catalytically inactive
    by analogy to other NEKs. This study does not directly assay Fa2p kinase activity.
    The experiment supports a Fa2 contribution and the importance of this residue
    for induced shedding, not an identified phosphorylation substrate or isolated
    biochemical severing step. Cell-volume distributions use 100 cells per culture
    and mitotic-index time points use 300 fixed cells per strain. These counts are
    not independent culture-replicate counts. Cleavage furrows mark entry into M phase.
    K46R restores the volume profile and earlier mitotic progression despite failure
    to restore deflagellation, separating the assayed functions. Source claims about
    an approximately four-hour delay are not a quantified causal model of every cell-cycle
    process. The original 320 by 440 pixel figure supports panel structure and qualitative
    comparisons. Fine plot values are not newly digitized.
  snapshot_sha256: e484631d60e27f7b81ccac528af3abd924925bc0289b14870b2cb3b5ee905200
- evidence_id: source-11
  kind: database
  reference: source:uniprot:Q8S3U7:json
  locator: https://rest.uniprot.org/uniprotkb/Q8S3U7.json
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: The unreviewed entry is version 130, sequence version 1, 618 residues,
    with taxon 3055 and gene FA2. The standalone entry and initial query agree on
    sequence and versions. The entry links the nucleotide-sequence publication PMID11950892
    and EMBL AF479588/AAL86904.1. RefSeq XP_001692604.1 and Gramene/KEGG CHLRE_07g351150v5
    are cross-references, not independent experimental replications or stock authentication.
    Native residue 46 is lysine, and the first antibody peptide occurs at residues
    364-380, matching the Methods. The second 13-residue peptide is at 563-575. The
    paper states 562-575. Retain this one-residue start discrepancy rather than rewriting
    the experiment. Sequence concordance supports the candidate identification but
    does not prove every transformed stock, genomic construct, tag or mutant allele
    has this exact complete sequence. This native unreviewed entry reports transcript-level
    evidence and has neither a Proteomes nor a PDB cross-reference. Its AlphaFold
    reference is predicted. It therefore does not satisfy the current unreviewed-protein
    example requirements through either proteome membership or the experimentally
    linked PDB route. The candidate is not accepted as a ProteinExample, and no missing
    membership is inferred from a homolog or a database-wide species count. The later
    full-locus query resolved A0A2K3DLA6 as a reference-proteome Fa2 entry with a
    complete sequence identical to Q8S3U7. This supersedes the earlier unresolved-alternative
    statement, while Q8S3U7 itself remains ineligible under the proteome/structure
    rule. Family descriptions marked as unreviewed LLM text remain excluded from functional
    evidence.
  snapshot_sha256: 2285bb0762882706ba88e04b0860f49d5fca7712a0e3b459d2a6250109abf21c
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR051131:json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR051131/
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: The observed accession is a family named NEK Ser/Thr protein kinase family,
    NIMA subfamily. Q8S3U7 explicitly cross-references it. This broad family identity
    can contextualize Fa2 but does not assert every member has an autotomy role. The
    API explicitly marks its descriptive paragraph as LLM-generated and not reviewed.
    That paragraph is excluded as functional or causal evidence. Its representative
    human Nek2 structure is not a structure of Chlamydomonas Fa2. The later full-locus
    query resolved A0A2K3DLA6 as a reference-proteome Fa2 entry with a complete sequence
    identical to Q8S3U7. This supersedes the earlier unresolved-alternative statement,
    while Q8S3U7 itself remains ineligible under the proteome/structure rule. Family
    descriptions marked as unreviewed LLM text remain excluded from functional evidence.
  snapshot_sha256: 507a7d8e64990413e3b4901164bec1fc2bf77752e072670071f2de63c29f60c9
- evidence_id: source-13
  kind: database
  reference: source:uniprot:taxonomy:3055:json
  locator: https://rest.uniprot.org/taxonomy/3055.json
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: The native taxonomy record is active at species rank for Chlamydomonas
    reinhardtii and lists Chlamydomonas smithii as a synonym. It lists several laboratory
    strains separately, including 137c/CC-125 and CC-620/621. This does not establish
    identity among experimental stocks. The second all-annotation query returns zero
    results and spelling suggestions for other names. Those suggestions are not accepted
    as FAP16/TRP15 replacements. A further bounded full-locus/alias query remains
    separate work. The later full-locus query resolved A0A2K3DLA6 as a reference-proteome
    Fa2 entry with a complete sequence identical to Q8S3U7. This supersedes the earlier
    unresolved-alternative statement, while Q8S3U7 itself remains ineligible under
    the proteome/structure rule. Family descriptions marked as unreviewed LLM text
    remain excluded from functional evidence.
  snapshot_sha256: 0be9844bd6667ea384bc979e24930541ec08ccd3595f0ef83d92ebd7bebac38b
- evidence_id: source-14
  kind: primary_source
  reference: pmid:11950892
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The original sequence-paper identity is confirmed as Mahjoub et al.2002,
    DOI10.1242/jcs.115.8.1759, Journal of Cell Science115:1759-1768. The abstract
    reports FA2 as a NIMA-family kinase with deflagellation and cell-cycle roles.
    This response supplies identity and abstract context only. Its full Methods, original
    figures and sequence experiments were not freshly inspected. UniProt supplies
    the explicit accession-to-sequence-publication link. A separate public PubMed
    web open yielded no usable paper text. The later full-locus query resolved A0A2K3DLA6
    as a reference-proteome Fa2 entry with a complete sequence identical to Q8S3U7.
    This supersedes the earlier unresolved-alternative statement, while Q8S3U7 itself
    remains ineligible under the proteome/structure rule. Family descriptions marked
    as unreviewed LLM text remain excluded from functional evidence.
  snapshot_sha256: 0293c0c98ac02a8a3136225cd95eeefb53ab88cc6b97149460290aea5e769d45
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1186/1471-2121-4-11
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC194436/fullTextXML
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The freshly retrieved primary XML contains the full article and identifies
    basal axonemal severing as deflagellation, distinct from resorption. All native
    Methods, Results/Discussion subsections, Conclusions and eight figure captions
    were read. Original image pixels and the main PDF were not newly acquired in this
    refresh. The record previous twelve-page PDF assessment remains historical. Source
    stocks are fla2 CC-1390, fla10-1 CC-1919, wild-type B214 from Pazour, fa1-1 from
    Lewin, and laboratory fa2-1/adf1-5, plus described crosses. Cells were maintained
    in TAP at 20 degrees C under constant illumination. HEPES experiments used overnight
    adaptation because buffer exchange itself transiently induces resorption. No chelator
    was used. The nominal low-calcium condition retained traces required for viability
    and is not calcium-free. Release was scored as free flagella per 100 cells at
    six hours minus the time-zero count, averaged across at least three independent
    cultures. The source notes adhesion and small-size counting difficulty. At 33
    degrees C, fla10 and fla2 release flagella in TAP or HEPES with 340 micromolar
    added calcium, with reduced release in nominal low-calcium HEPES and in tested
    fa double-mutant backgrounds. B214 does not show the same temperature-induced
    shedding. This is an experimentally conditioned mutant endpoint, not a positive
    observation for every wild-type stock at 33 degrees C. Both flagella were measured
    in at least 70 cells per time point after fixation. Experiments were repeated
    on at least three independent cultures. Individual flagella/cells are nested within
    cultures. The same culture supplied calcium comparisons at each temperature because
    a one-degree change affected kinetics. Mean-length plots include or exclude zero-length
    flagella in separate panels. They cannot identify shedding without the released-flagellum
    count. Fixed-cell scatterplots are not trajectories, and the regenerating fla2
    phenotype differs from fla10. The double mutants show slower loss/shortening and
    no detected free flagella under the reported assay. Acid shock can induce resorption
    in fa1, fa2 and adf1 backgrounds that fail to shed, with coiling complicating
    length interpretation. The 30-second acid treatment and subsequent hour-long observation
    do not establish the same endpoint as immediate shedding. Several extensions to
    other stimuli or strains are explicitly data not shown and are not promoted to
    independently inspected observations. Shared regulation of IFT and disassembly,
    a hypothetical signal X, basal ratcheting, differential cis/trans sensitivity,
    and calcium-mediated hyperactivation of a severing complex are proposed models.
    These experiments do not directly measure a native IFT-to-severing signal, substrate
    phosphorylation, universal calcium threshold, or conserved severing mechanism
    across eukaryotes. The historical katanin proposal must be read with the later
    p60 study, not accepted as an established universal step.
  snapshot_sha256: 0b91015e94682c644e8164bebc8961ce0651fa339179aedfaccb09ebe4fa5566
- evidence_id: source-16
  kind: primary_source
  reference: pmid:12930563
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The retained ten-word phenotype excerpt matches the native MED abstract
    exactly, including degrees C. The primary XML uses degree-symbol typography, so
    that representation is not falsely labeled an exact match to the retained wording.
    The PMID/DOI identities agree and the surrounding abstract gives the calcium-containing-medium
    context.
  snapshot_sha256: 19a44e9880ec0a9df76dbf8dd44c7001fd8ce4a8ae8f9aedb09a2f4ed1880c93
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.1242/jcs.096941
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3516377/
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The source control A54-e18 carries nit1-1, ac17 and sr1 and is described
    as wild type for motility. It is not an unqualified ancestral genotype. pf19 and
    pf15 came from the collection, and the double mutant combines pf19 with an insertional
    pf15 allele. The pf19 T-to-C change gives L277S in KAT1/p60 and was confirmed
    in separate genomic/cDNA preparations. BAC and a roughly 6 kb single-coding-sequence
    subclone rescue motility and central-apparatus assembly. Those are distinct endpoints
    from induced flagellar release. N-terminal GST fusions were expressed in Rosetta-gami
    bacteria under controlled induction and purified under non-denaturing conditions.
    Slide-bound polymerized microtubules received protein and 1 mM ATP, with buffer-only
    controls. The readout is a paired 0/20-minute decrease in image mean grey value
    after matched thresholding, interpreted as severed pieces washing out. It is not
    a direct count of individual break events or a catalytic rate. At least 10 image
    sets were analyzed per group, without an explicit independent protein-preparation
    count. Original Figure 2 shows two representative WT image pairs plus mutant and
    buffer pairs. Reported losses are about 40% for WT versus 16% for mutant/control,
    with Student t-test P 0.0005 and 0.98 respectively. Error-bar type and test pairing
    are not specified here and are not inferred. The screen began with 2112 transformants
    from three transformations for each of two constructs, then selected 90 motility-defective
    strains and three PF20-deficient isolates A5/G3/H6. All three use the nt 79-98
    target. Southern RFLPs distinguish integration sites. Checks of KAT1/PF15/PF20
    constrain selected alternatives without proving absence of every off-target effect.
    Northern analysis reports residual transcript levels before and 45 minutes after
    deflagellation. Protein depletion could not be measured because a suitable antibody
    was unavailable. Selected central-apparatus defects and transcript reduction are
    not null alleles or unbiased phenotype-frequency estimates. The original Figure
    5A plots 100% flagellar loss after pH 4.5 shock for WT, p60-GFP, pf19, pf15, pf15pf19
    and the displayed A5 amiRNA strain. Its axis says n=100. The text reports the
    response for all three amiRNA strains, but G3/H6 are not separate bars in this
    panel. No culture-replicate count or uncertainty is supplied by those 100 scored
    cells. This supports retained shedding under the tested perturbations, not a universal
    independence of all katanin functions or every stimulus. The fixed images show
    anti-acetylated-tubulin-positive remnants next to divided cells still inside the
    mother wall, with three WT/pf19/pf15 images and one each for A5/G3/H6. These premitotic
    basal-body-release remnants are a different endpoint from acute flagellar autotomy.
    The authors rely on an earlier EM study for remnant identity. These fluorescence
    images are not a new ultrastructural demonstration of the cut site or proof of
    native force generation. Equal inocula were counted at 24/48/72 hours in TAP under
    constant light. The paper reports no discernible growth differences and no clumpy
    phenotype. Culture density is not a direct cell-cycle-phase assay. Double-mutant
    cell-cycle behavior is data not shown. Figure 6 caption was read but its pixels
    were not freshly inspected, and equivalence of every division process is not established.
    The retained exact excerpt concerns p60 microtubule-severing activity in these
    experiments. The authors explicitly state the mutations are not null and cannot
    exclude another essential p60 function. Potential Kat2/spastin compensation and
    antibody cross-reactivity are hypotheses, not demonstrated rescue mechanisms.
    Comparisons with older antibody/RNAi studies do not prove those results erroneous.
    The source offers a bounded challenge to a universal p60-severing model, not a
    positive causal edge assigning another severase. All main text, Methods and six
    figure captions were read, with fresh original pixels for Figures 2 and 5. The
    supplementary figures/table and original pixels for Figures 1/3/4/6 were not freshly
    acquired. Europe PMC fullTextXML returned HTTP 500. Efetch returned valid identity
    and abstract metadata with no article body. Ordinary public PMC HTML subsequently
    supplied the full article. A follow-up web read returned a browser check. These
    are representation-specific access results, not evidence that the article or its
    supporting data are absent.
  snapshot_sha256: 4b851b48e06b71f028330076e93afa9d449df706e6764f490b7341a2ae039d17
- evidence_id: source-18
  kind: primary_source
  reference: source:pmc:PMC3516377:figure2
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/eb70/3516377/f59a79a2d228/jcs-125-14-3357-f02.jpg
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: N-terminal GST fusions were expressed in Rosetta-gami bacteria under controlled
    induction and purified under non-denaturing conditions. Slide-bound polymerized
    microtubules received protein and 1 mM ATP, with buffer-only controls. The readout
    is a paired 0/20-minute decrease in image mean grey value after matched thresholding,
    interpreted as severed pieces washing out. It is not a direct count of individual
    break events or a catalytic rate. At least 10 image sets were analyzed per group,
    without an explicit independent protein-preparation count. Original Figure 2 shows
    two representative WT image pairs plus mutant and buffer pairs. Reported losses
    are about 40% for WT versus 16% for mutant/control, with Student t-test P 0.0005
    and 0.98 respectively. Error-bar type and test pairing are not specified here
    and are not inferred.
  snapshot_sha256: 322f7326ae11131a0ac0d4444898c993f36e61a0bfaf85f3a9343c96d2097d88
- evidence_id: source-19
  kind: primary_source
  reference: source:pmc:PMC3516377:figure5
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/eb70/3516377/25637ebea07a/jcs-125-14-3357-f05.jpg
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: supports
  summary: The original Figure 5A plots 100% flagellar loss after pH 4.5 shock for
    WT, p60-GFP, pf19, pf15, pf15pf19 and the displayed A5 amiRNA strain. Its axis
    says n=100. The text reports the response for all three amiRNA strains, but G3/H6
    are not separate bars in this panel. No culture-replicate count or uncertainty
    is supplied by those 100 scored cells. This supports retained shedding under the
    tested perturbations, not a universal independence of all katanin functions or
    every stimulus. The fixed images show anti-acetylated-tubulin-positive remnants
    next to divided cells still inside the mother wall, with three WT/pf19/pf15 images
    and one each for A5/G3/H6. These premitotic basal-body-release remnants are a
    different endpoint from acute flagellar autotomy. The authors rely on an earlier
    EM study for remnant identity. These fluorescence images are not a new ultrastructural
    demonstration of the cut site or proof of native force generation.
  snapshot_sha256: d5509a1abdfd8aabcd665211e8f093967ac56794defd13b0b1cabff92a6860d8
- evidence_id: source-20
  kind: database
  reference: source:uniprot:chlamydomonas-autotomy-full-locus-and-alias-candidates:json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: 'The bounded query returns five entries: three full-length reference-proteome
    candidates for the study loci plus two FA1 entries. Q6SYB0 is a 43-residue fragment
    and Q9M4X9 is an 1787-residue FA1 sequence without the selected proteome link.
    Neither is substituted as a Fa2/TRP15/FAP16 example. The earlier zero-hit gene/annotation
    queries were not evidence of protein absence. The current genome-associated Fa2
    reference A0A2K3DLA6 has entry version 3, sequence version 1 and 618 residues,
    exactly identical at every position to experimentally linked Q8S3U7. Both cross-reference
    XP_001692604.1 and the CHLRE_07g351150v5 locus context. This resolves a qualifying
    reference-proteome example for the represented Fa2 role. It does not make the
    older Q8S3U7 entry satisfy the proteome rule or authenticate every experimental
    strain, tag or mutant construct. A0A2K3DEN8 is 2340 residues, entry 29/sequence
    1, at CHLRE_09g397142v5, agreeing with the source Figure 1 and supplementary Table
    S2 gene label and Figure 2 protein length. All six source Table 3 protein-variant
    starting residues match the current sequence: L139,W560,G692,P1133,P1155,A1724.
    The current residue 138 is Q, so the source Figure 2 L138FS versus Table 3 L139fsX221
    difference is not silently reconciled. Native Table 3 instead labels Cre09.g396142.
    Its relationship to the figure/SI label remains unresolved. This is a locus-qualified
    candidate, not proof of an identical complete historical experimental sequence
    or measured calcium-channel conductance. A0A2K3DR49 is 1749 residues, entry 33/sequence
    1, at CHLRE_06g303400v5, consistent with source Table 3/Table S3 and the Figure
    3 full-length model. Current residue 841 is Y, matching the Y841* allele label.
    This does not explain the figure 700-aa truncation model or splice-site/exon discrepancy.
    Current Fa2 also has Q129, G163, G592 as reported for the later screened variants,
    in addition to K46 from the 2004 construct. These coordinate checks are identity
    context and do not sequence the original mutants anew. The table gives seven characterized
    adf1 alleles in total: six named protein changes and the adf1-3 deletion. These
    correspond to three older and four new alleles, agreeing with the Results count
    of seven. The initial private canary wording Seven coding alleles plus the deletion
    is superseded by this explicit count. The deletion is not an eighth independently
    characterized allele. Unidentified alleles remain distinct and are not assigned
    an invented variant.'
  snapshot_sha256: a801cab8d3b18d3b938127e79a401b3ae866bca5a13dda4aaecff7dffcb15bd0
- evidence_id: source-21
  kind: database
  reference: source:uniprot:proteomes:UP000006906:json
  locator: https://rest.uniprot.org/proteomes/UP000006906.json
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: The authority identifies the reference proteome as Chlamydomonas reinhardtii
    taxon 3055, strain CC-503, assembly GCA_000002595.3. The three selected entries
    explicitly link this proteome on chromosomes 9, 7 and 6 respectively. CC-503/cw92
    mt+ is the reference genome context. It is not identified with Hilton 137c/CC-125,
    mapping S1D2/CC-2290, B214/G1, the 2004 fa2-1 background, or all other laboratory
    stocks. Descriptive gene-count prose and numeric fields are not used as causal
    evidence.
  snapshot_sha256: c5eb149f2f9b5b842793f0138b88cd8869ce35b25baf53bebef26b205f3af40f
- evidence_id: source-22
  kind: database
  reference: source:interpro:IPR002153:json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002153/
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: IPR002153 denotes canonical TRPC, whereas the Hilton phylogeny places algal
    TRP15 outside the established metazoan TRP subfamilies. Its native UniProt cross-reference
    is retained as an annotation, but this narrow canonical-family term is not accepted
    as an exact whole-role grounding for TRP15. A reviewed label-only decision is
    appropriate. IPR050630 is an EML-like WD-repeat family, compatible with the source
    FAP16 family context and current entry cross-reference. The family description
    is explicitly unreviewed LLM text and is excluded from functional evidence. Neither
    family annotation supplies stimulus gating, docking, severing activity or universal
    autotomy dependence.
  snapshot_sha256: 60154a281abf0906cc72eb4eab5fb0e674fa11bfff3ed40c8ed1b1bfdd4a2f5e
- evidence_id: source-23
  kind: database
  reference: source:interpro:IPR050630:json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050630/
  accessed_at: '2026-12-16T06:42:10.813745Z'
  support: context_only
  summary: IPR002153 denotes canonical TRPC, whereas the Hilton phylogeny places algal
    TRP15 outside the established metazoan TRP subfamilies. Its native UniProt cross-reference
    is retained as an annotation, but this narrow canonical-family term is not accepted
    as an exact whole-role grounding for TRP15. A reviewed label-only decision is
    appropriate. IPR050630 is an EML-like WD-repeat family, compatible with the source
    FAP16 family context and current entry cross-reference. The family description
    is explicitly unreviewed LLM text and is excluded from functional evidence. Neither
    family annotation supplies stimulus gating, docking, severing activity or universal
    autotomy dependence.
  snapshot_sha256: c13d54d26f11a624dfeebd0386a6c67714aded3bb5bce781e493fd52498968c1
assessments:
- assessment_id: identity
  area: identity
  topic: Basal axonemal release and the organismal phenotype
  outcome: supported
  summary: The unchanged definition identifies regulated near-base shedding, distinct
    from retained-organelle resorption, premitotic basal-body release, failed assembly
    and generic nonmotility. The process-to-trait edge realizes this definition, with
    free-flagellum counts distinguished from fixed length measurements. The Parker
    temperature response belongs to the specified fla mutants and is not transferred
    to B214 or every wild-type stock.
  target_ids:
  - traitmech:000731
  evidence_ids:
  - source-15
  - source-16
  - source-1
  - source-17
- assessment_id: fa2-contribution
  area: graph
  topic: Fa2 contribution to release
  outcome: supported
  summary: Wild-type tagged FA2 rescues induced release in the fa2 background, while
    K46R fails despite expression and proximal localization controls. The differential
    cell-size and mitotic-progression rescue separates assayed functions. K46R is
    presumptively kinase-dead by analogy, not a direct activity measurement. Fixed
    proximal localization is not force production or molecular tracking. Transformant
    counts, cell counts and independent culture replication remain distinct.
  target_ids:
  - traitmech:000731
  evidence_ids:
  - source-7
  - source-8
  - source-9
  - source-10
- assessment_id: trp15-contribution
  area: graph
  topic: TRP15 contribution
  outcome: supported
  summary: Mapping, seven total assigned alleles and multigene BAC rescue support
    an acid-response contribution. The total is six protein changes plus one deletion.
    The initial private interpretation implying an eighth allele is superseded. The
    eleven-gene rescuing fragment does not establish isolated TRP15 sufficiency or
    native channel conductance. Source gene-model, residue-numbering, primer-position
    and variant-caller discrepancies remain explicit. Figure-specific SD/SEM and experiment
    counts are not pooled.
  target_ids:
  - traitmech:000731
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-5
  - source-20
  - source-22
- assessment_id: fap16-contribution
  area: graph
  topic: FAP16 contribution
  outcome: supported
  summary: Two FAP16 alleles with acid-response defects and substantial dibucaine
    responses, together with ten-gene BAC complementation, support a bounded contribution.
    Shared gene lesions constrain assignment without proving single-protein sufficiency.
    Splice-site/exon and predicted-length discrepancies remain unresolved. Docking
    to a severing complex, native protein binding, localization and calcium sensing
    are hypotheses, not additional edges. ADF2/ADF4 single-allele candidates remain
    excluded.
  target_ids:
  - traitmech:000731
  evidence_ids:
  - source-1
  - source-3
  - source-6
  - source-20
  - source-23
- assessment_id: phenotype-and-sampling
  area: evidence
  topic: Induced-response measurements and qualified example
  outcome: supported
  summary: The canonical example is source-designated 137c/CC-125 under the documented
    Hilton conditions. Its normalized decrease in biflagellate cells is distinct from
    the Parker free-flagellum count and does not independently prove both flagella
    are lost by every responding cell. Reagent concentrations, temperature exposure,
    sample nesting and screen selection remain source-specific. The new supplemental-table
    reading does not equate all WGS sample rows with independent phenotyping replicates
    or resolve every main-table discrepancy.
  target_ids:
  - traitmech:000731
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-13
  - source-15
- assessment_id: protein-grounding
  area: grounding
  topic: Generic families, qualified Fa2 reference and bounded process identity
  outcome: supported
  summary: The complete current Fa2 sequence A0A2K3DLA6 equals Q8S3U7 and qualifies
    through the CC-503 reference proteome, but does not authenticate every mutant
    or assay stock. Q8S3U7 itself remains ineligible under the grounding policy. NIMA
    and EML-like family identities do not imply every family member shares the phenotype.
    Unreviewed LLM prose is excluded. Narrow canonical TRPC is not accepted as exact
    algal TRP15 identity. Current TRP15/FAP16 loci and selected residue matches remain
    qualified context. Locked GO cilium disassembly/resorption, microtubule severing
    and ATPase candidates do not exactly capture the represented release process.
  target_ids:
  - traitmech:000731
  evidence_ids:
  - source-11
  - source-12
  - source-14
  - source-20
  - source-21
  - source-13
  - source-22
  - source-23
- assessment_id: katanin-boundary
  area: evidence
  topic: Retained p60 limitation and distinct assay endpoints
  outcome: supported
  summary: The Dymek biochemical microtubule-loss assay, acute pH-induced release
    and fixed premitotic remnants are separate measurements. Figure 5A displays six
    groups including A5. G3/H6 shedding is described in text, not additional bars.
    The n=100 label does not establish independent cultures. Non-null mutants and
    transcript knockdown do not rule out every katanin function, and potential alternate
    severases remain hypotheses. No universal p60 requirement or dispensability edge
    is added.
  target_ids:
  - traitmech:000731
  evidence_ids:
  - source-17
  - source-18
  - source-19
  - source-15
- assessment_id: provenance
  area: provenance
  topic: Native originals, explicit access limits and guarded delivery
  outcome: supported
  summary: The review checked 23 original files and 8 passages for this record. The
    frozen library inventory lists 13 local imports awaiting publication, 10 queued
    files awaiting registration verification. Both records share three sources. Their
    separate histories, individual evidence checks and shared regeneration and QC
    results are tied to the same source revision.
  target_ids:
  - traitmech:000731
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
findings: []
actions: []
links:
- research/eukaryotic_flagellar_autotomy-causal-sources-2026-12-15.json
- research/eukaryotic_flagellar_autotomy-causal-research-2026-12-15.md
- history/records/eukaryotic_flagellar_autotomy/2026-12-16T064334Z-codex-eb1bb9.yaml
limitations:
- The graph is a representative Chlamydomonas contribution model, not a complete biochemical
  pathway or a universal requirement across microbial eukaryotes. Its three protein-to-release
  edges are parallel. Basal axonemal shedding, slow resorption, premitotic basal-body
  release, failed assembly and generic nonmotility remain distinct endpoints. Molecular
  order, the native calcium sensor, direct Fa2 substrate and physical severing catalyst
  remain unresolved.
- Hilton 2016 was assessed in complete native article text, all ten original PDF pages,
  four main figures, three main tables and all three original supplemental tables.
  Source 137c mt+ CC-125 and mapping S1D2 CC-2290 are distinct stocks. TAP at 21 C
  and the six-hour 33 C comparison condition the assays. The control-normalized decrease
  in biflagellate cells per 100 cells is not a direct count of detached flagella or
  proof that every responding cell loses both. Added buffer and dibucaine solution
  concentrations are not silently called final concentrations.
- The screen recovered 36 mutants from 46,500 colonies, with a 27,500-colony plate-screen
  component. Selection and screening sensitivity prevent prevalence inference. Seven
  assigned adf1 alleles comprise six protein variants and one deletion. The confirmed
  count is seven. TRP15 mapping, lesions and a single BAC-fragment rescue support
  contribution, but the rescuing region contains eleven genes. Regional sequence recovery
  and backcrosses do not establish isolated-protein sufficiency, direct calcium conductance
  or acid gating.
- Source Figure 1 and supplemental Table S2 identify Cre09.g397142 whereas Table 3
  labels Cre09.g396142 with a different annotation-version context. The Figure 2 L138FS
  label differs from Table 3 L139fsX221. Current reference residue 138 is Q and residue
  139 is L. The relation is not silently repaired. Source primer-position and variant-caller
  differences also remain. Variant-coordinate matches do not authenticate every historical
  allele or complete experimental sequence.
- Two FAP16 alleles show condition-dependent acid-response defects with substantial
  dibucaine responsiveness. Each yielded one rescued line among 200 screened with
  a ten-gene BAC. The source splice-site/exon statements and Y841* versus a plotted
  700-aa product remain inconsistent. No direct FAP16 docking, native localization,
  calcium sensing or severing activity is established. ADF2/ITPK1 and ADF4/glycosyltransferase
  single-allele candidates are not added as causal nodes.
- Hilton figure panels report distinct replicate counts and SD/SEM, not one pooled
  precision estimate. Supplemental Table S1 has 25 rows and 24 unique displayed sample
  names because adf1-3R appears in two runs. It does not by itself authenticate all
  29 WGS strains described in the main text. Whole-genome and local BAC-region coverage
  differ. MiSeq unique-variant percentages differ between table and prose. Supplemental
  phylogenetic comparison sequences are not additional phenotype demonstrations.
- Mahjoub 2004 native full text and all nine captions were read, with original pixels
  specifically for Figures 1, 4 and 7. Tagged genomic FA2 complementation supports
  the induced-release role. The K46R substitution fails to rescue shedding while expression
  and gross localization are retained and other assayed cell-cycle features are restored.
  The presumed catalytic defect is based on kinase analogy. Fa2 enzyme activity and
  its phosphorylation substrate were not measured. The 320 by 440 pixel Figure 7 supports
  qualitative panel interpretation, not newly digitized fine values.
- Fa2 localization uses a functional tagged rescue because endogenous immunofluorescence
  failed. Different dibucaine concentrations/protocols underlie fractionation and
  fixed coverslip experiments. Fixed proximal signal on detached flagella does not
  track force production or identify a severase. Cell-volume and mitotic-index cell
  counts are not independent-culture counts. Other original figure pixels and mouse
  heterologous observations are outside the selected mechanistic claim. Mouse localization
  does not establish a microbial autotomy dependency.
- The unreviewed Fa2 reference A0A2K3DLA6 has 618 residues, entry 3/sequence 1, and
  is identical over the complete sequence to Q8S3U7, whose native record links the
  Fa2 sequence-characterization publication. A0A2K3DLA6 qualifies through UP000006906.
  Q8S3U7 itself has no qualifying proteome or experimental PDB link and remains excluded
  as an example. CC-503/cw92 mt+ assembly GCA_000002595.3 is not authenticated as
  137c/CC-125, B214/G1 or all experimental mutant/tagged stocks. The 2002 sequence
  publication is native abstract/identity context, not freshly inspected full Methods
  or figures.
- Current TRP15 and FAP16 references match source loci, protein lengths and selected
  mutation-start residues, but remain qualified context rather than exact historical
  experimental-sequence examples. IPR051131 and IPR050630 identify generic NIMA and
  EML-like families. Their unreviewed LLM descriptions are excluded from functional
  evidence. IPR002153 canonical TRPC is not accepted as exact algal TRP15 identity.
  The inspected locked GO terms for cilium disassembly/resorption, generic microtubule
  severing and ATPase activity do not exactly identify the selected release process.
  This is a bounded candidate review, not global term absence.
- Parker 2003 was freshly read as complete native article text, all eight captions
  and a native abstract. Earlier PDF and pixel inspection remains historical. Free
  flagella at six hours minus time zero and fixed flagellar lengths are distinct measurements.
  Low-calcium HEPES was not calcium-free. Buffer exchange induced a confound and required
  adaptation. Temperature and culture matching matter. Regulatory signal X, IFT-to-severing
  and ratcheting models remain hypotheses. The phenotype example uses the independent
  Hilton control, not an inferred temperature-induced response of Parker B214.
- Dymek 2012 native full text and all six captions were read, with fresh original
  Figures 2 and 5. The purified microtubule-loss assay and the intact-cell pH-shock
  assay have different endpoints. Image-set counts are not independent protein preparations.
  Figure 5A displays WT, p60-GFP, pf19, pf15, pf15pf19 and A5, whereas all three amiRNA
  strains are described in text. Its n=100 axis does not establish culture replication.
  Transcript knockdown is not measured protein depletion. Tested mutants are not nulls.
  Premitotic remnants in Figure 5B are not the acute autotomy endpoint. The p60 result
  does not exclude every katanin function or demonstrate compensatory severases.
- Twenty-three selected native objects cover five publications and authority/inventory
  records. Eight exact excerpts include two root items, one retained mechanistic limitation
  and five new graph/protein occurrences. Failed Europe PMC responses, metadata-only
  PMC efetch representations and a download-preparation HTML page are retained privately
  and excluded as full text. The new Hilton archive inventory and four selected PDF
  digests are verified. The historical supplementary-index mismatch is not rewritten.
  Remaining figure pixels, Dymek supplements, raw sequences and movies were not comprehensively
  reanalyzed.
- Actual library receipts distinguish durable pending publication from successful
  sharing. Generic failed get commands do not establish remote absence. Unknown redistribution
  rights remain unknown. Fresh CBORG probes returned budget errors and supplied no
  evidence. Public web, legal LBNL/native routes and retained originals supplied the
  scientific checks. No paid provider, outbound message, independent-agent review,
  human sign-off or exhaustive notice clearance is claimed.
tags:
- microbiology
- flagellar-autotomy
- Chlamydomonas
- primary-evidence
```
