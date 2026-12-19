# Which yeast enzyme cleaved the cystinyl reporter?

[Tisljar and Wolf](https://doi.org/10.1016/0014-5793(93)81566-i) purified an aminopeptidase from *Saccharomyces cerevisiae* and called it yscXVI. The preparation cleaved cystinyl-4-nitroanilide. The authors reported the highest rates with the lysine and leucine reporters. Their enzyme name identifies an activity with several substrates.

The yeast result adds an independent observation to the [earlier assessment of cystine arylamidase](cystine_arylamidase_activity-causal-research-2026-12-13.md). It supports turnover of the named reporter. The abstract does not establish that the diagnostic naphthylamide reagent was chemically equivalent or that both arms of a disulfide-linked reporter were cleaved.

## Why the Roman numeral matters

The [UniProtKB search for the study or the enzyme name](https://rest.uniprot.org/uniprotkb/search?query=%28lit_pubmed%3A8482390%29%20OR%20%28protein_name%3A%22yscXVI%22%29&format=json&size=500) returned no entries. The service suggested other searches, including one for yscIV. That changes the name.

A [separate search in the yeast lineage](https://rest.uniprot.org/uniprotkb/search?query=%28taxonomy_id%3A4932%29%20AND%20%28ec%3A3.4.11.3%20OR%20ec%3A3.4.11.22%20OR%20protein_name%3A%22cystinyl%20aminopeptidase%22%29&format=json&size=500) for cystinyl aminopeptidase and the two enzyme classes returned [P14904](https://www.uniprot.org/uniprotkb/P14904/entry), the S288c vacuolar aminopeptidase encoded by *APE1*. The [structural gene study](https://pubmed.ncbi.nlm.nih.gov/2689224/) cited in that entry names **yscI**. The purification paper names **yscXVI**.

The retrieved entry provides no link between those designations. The apparent mass of the purified material and the species name cannot establish a sequence identity. The [trait](../data/traits/physiology/cystine_arylamidase_activity.yaml) therefore retains its open protein assignment. The [source assessment](cystine_arylamidase_activity-mechanism-followup-2026-12-19.json) records the substrate observation and the limits of both searches.
