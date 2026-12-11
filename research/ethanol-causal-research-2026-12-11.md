# Bacterial ethanol fermentation: source assessment, 2026-12-11

Target: `traitmech:000028`, `data/traits/metabolism/ethanol_fermentation.yaml`.
The companion `ethanol-causal-sources-2026-12-11.json` records selected source hashes, acquisition/inspection scope, library registration state and excerpt checks. This is author self-review of the bacterial Pdc/ADH branch; it is not independent scientific sign-off or a review of every microbial ethanologen.

## Reaction and experimental scope

The graph separates Pdc protein from pyruvate-decarboxylase activity and native NAD-dependent alcohol dehydrogenases from their activity. The selected reactions are pyruvate plus a hydron to acetaldehyde plus CO2, followed by acetaldehyde, NADH and a hydron to ethanol and oxidized NAD. ChEBI forms make the assigned chemistry explicit; they do not establish measured intracellular proton or nicotinamide pools. Neither reaction is assigned ATP production.

[Frohwitter et al. (2024)](https://doi.org/10.1186/s12934-024-02419-9) replaced the native pdc promoter in Z. mobilis ZM4/ATCC 31821. Its Pdc assay follows NADH oxidation through **added yeast ADH**, so NADH consumption is an indirect acetaldehyde readout rather than a Pdc requirement or native Zymomonas ADH assay. Culture glucose and ethanol measurements support the pathway role. Residual Pdc and ethanol remain under reduced induction; rate and yield responses differ. The graph does not interpret this perturbation as a complete deletion or universal essentiality. Heterologous lactate/alanine production and inferred redox depletion remain outside the selected mechanism.

[Neale et al. (1986)](https://doi.org/10.1111/j.1432-1033.1986.tb09366.x) purified two native Zymomonas ADH preparations using differential chromatography. Methods and kinetic results distinguish NAD-dependent ethanol oxidation from NADH-dependent acetaldehyde reduction. Different activities in the two directions do not quantify isoform-resolved intracellular flux. Metal association, cobalt substitution and preparation-dependent ethanol activation are not universal physiological requirements. Short N-terminal sequences and mixed historical strain reporting do not identify exact modern full-length accessions for both preparations.

[Rutkis et al. (2021)](https://doi.org/10.1186/s13104-021-05625-5) compared Zm6/ATCC 29191 with a partial pdc insertion mutant in three aerobic batches per strain. Outlet-gas measurements and liquid-product assays provide complementary culture evidence for CO2, acetaldehyde and ethanol formation. Recovered ethanol/acetaldehyde-to-CO2 ratios concern pyruvate degradation products, not complete glucose-carbon recovery. Forward ADH capacities are estimated from oxidative assays and earlier kinetic parameters. Respiratory and ATP terms in the model are distinct from direct measurements. The proposed physical Pdc/ADH channel explicitly needs further experimental evidence and is not a graph edge.

## Identity decisions

GO:0004737 and GO:0004022 denote molecular functions, not proteins. Their broader substrate/reversible definitions are constrained by the selected primary experiments. Both protein nodes retain reviewed label-only identities. Broad thiamine-enzyme domains are not imposed as an exact Pdc family, and the native ADH preparations are not collapsed into one unchecked family or accession.

Current reviewed UniProtKB:P06672 is a 568-residue ZM4 reference at entry version 175/sequence version 1, taxon 264203 and proteome UP000001173. Its pdc/ZMO1360 and AAV89984.1 links agree with the 2024 study. This establishes a reference mapping, not exact historical-stock or engineered-construct sequence equality. Zm6 experiments remain distinct from that ZM4 protein example.

Seven chemical identities and two GO activities were checked from native OLS responses. Six previously acquired chemical objects were reused with their original provenance. The current P06672 response and three primary articles bring the selected registered source set to thirteen. All objects, metadata hashes and pending receipts were verified locally. Drive publication remains pending; successful remote sharing is not claimed.

## Validation and remaining limits

The private candidate contains 12 nodes, 13 edges, three new record-evidence entries, one refreshed protein example and one OPEN discussion. Seventeen selected excerpt occurrences match native source text case-sensitively after Unicode/whitespace normalization. Private canary attempts exposed repeated-excerpt warnings; the drafts and findings were preserved, claim-specific excerpts were selected, and the subsequent graph, predicate, snippet, grounding and protein checks passed. The existing missing-snippet warning on one inherited overview citation remains within the unchanged maintained baseline.

The native main text, tables and captions were assessed to the scopes in the manifest; all six Neale PDF pages were also visually inspected. Frohwitter/Rutkis figure pixels, supplements, raw data and full engineered sequences were not independently assessed. The attempted Neale 1987 acquisition failed and is retained only as access provenance. Empty local catalogs and generic remote-get failures do not establish remote absence. CBORG budget failures remain recorded; no paid provider, delegation or budget change was used.

The guarded record write receives its own curation event and append-only repository history. Maintained regeneration and validation, source-commit QC and a separate structured scientific self-review follow. Definition, hierarchy, graph ID, canonical taxon identifiers/references, REVIEWED status and earlier history remain unchanged. Exact ADH identities and flux shares, complete energy coupling and broader microbial coverage remain explicit limits rather than unsupported graph assertions.
