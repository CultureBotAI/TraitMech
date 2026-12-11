# Lactococcal lactate fermentation: source assessment, 2026-12-11

Target: `traitmech:000026`, `data/traits/metabolism/lactic_acid_fermentation.yaml`.
The companion `lactate-causal-sources-2026-12-11.json` records selected source hashes, acquisition and inspection scope, library registration and excerpt checks. This is author self-review of a lactococcal L-lactate branch, with additional trait mechanisms explicitly unresolved.

## Reaction and culture evidence

The graph separates the L-lactate dehydrogenase protein family from its NAD-dependent molecular function. The selected forward reaction consumes pyruvate, NADH and a hydron and produces L-lactate and oxidized NAD. Formal chemical balance does not measure intracellular pools, membrane transport or acidification. LDH itself is not assigned ATP production. A separate culture branch represents glucose consumption and lactate accumulation, without claiming complete glycolytic stoichiometry.

[Zhao et al. (2013)](https://doi.org/10.1016/j.fob.2013.08.005) cloned MG1363 ldh and assayed a recombinant C-terminal His-tagged enzyme made in E. coli. NADH absorbance measurements support both pyruvate reduction and NAD-dependent L-lactate oxidation under their respective assay conditions. Added fructose 1,6-bisphosphate stimulates activity; it is a tested regulator rather than a consumed reaction substrate. These measurements do not establish a fixed cellular direction or quantify isoform-resolved flux.

The same study's culture HPLC shows lactate accumulation while glucose remains available and subsequent lactate use under respiratory conditions. Main text and the Figure1 caption differ in aerobic/anaerobic wording for the fermentation comparator; this remains unresolved. Intracellular measurements used two extracts from the same batch, with unquantified leakage, and pyruvate was not detected rather than proven absent. The unsuccessful knockout attempt does not demonstrate necessity or exclusivity. Proposed respiratory transport, ATP formation and FNI side activity are outside the selected graph.

The complete author abstract of [Even et al. (2001)](https://doi.org/10.1128/JB.183.13.3817-3824.2001) supports the separate IL1403 homolactic culture example on glucose and galactose in two media. Full Methods, tables and isoform-specific assays were unavailable. The inherited protein quotation was not verified in the accessible abstract and was replaced; its absence there does not establish absence from the inaccessible article.

The complete author abstract of [Swindell et al. (1994)](https://doi.org/10.1099/00221287-140-6-1301) identifies IL1403 ldh sequencing and comparison with other lactococci. This supports sequence-reference context, without supplying an independently inspected purified IL1403 enzyme assay, raw alignment or exact full-construct comparison. Historical taxonomic proposals are not adopted.

## Protein and ontology decisions

Native InterPro IPR011304 identifies the L-LDH family and is narrower than its LDH/MDH parent. GO:0004459 identifies the reversible L-lactate-specific molecular function; generic GO:0004457 does not identify a protein. Six checked chemical terms include stereospecific (S)-lactate, glucose, pyruvate and the formal redox/proton participants. Culture HPLC is not independently claimed to resolve all lactate stereoisomers.

Current reviewed Q01462 is the IL1403 reference, entry183/sequence3, taxon272623, proteomeUP000002196. Its linked Swindell publication supplies the bounded sequence context. Current unreviewed A2RKA4 is the separate MG1363 ldh/llmg_1120 reference, entry124/sequence1, taxon416870, proteomeUP000000364, with AM406671/CAL97714.1 links. Both translated primer termini from Zhao agree with the latter reference; this does not establish equality of the complete tagged construct. Automated virulence suggestions and unrelated propagated annotations are not adopted as experiments.

## Validation and limitations

The private candidate contains 11 nodes, 11 edges, three new record-evidence entries, two current protein examples and one OPEN discussion. Sixteen new excerpt occurrences match the selected native text after Unicode/whitespace normalization, with no more than 25 quoted words from each source. Closed-schema, graph, predicate, snippet, grounding and focused UniProt checks passed; one inherited missing-snippet finding remains within the unchanged baseline. Four previously acquired chemical originals retain their provenance. All fourteen selected source objects, metadata and pending receipts were verified locally; Drive publication remains pending.

Zhao's full main text, Tables1-5 and captions1-6 were assessed; figure pixels, raw measurements, complete expression constructs and cited prior experiments remain unassessed. Even and Swindell are author-abstract evidence only, with full-text failures retained separately. Generic remote-get failures do not establish remote absence. CBORG budget failures remain recorded without paid calls or configuration changes.

The guarded writer and append-only history preserve provenance, followed by maintained regeneration, validation, source-commit QC and structured self-review. The broader trait definition, hierarchy, graph ID, taxon identifiers/references, REVIEWED status and earlier history are preserved. D-lactate and heterolactic routes, upstream ATP coupling, full physiological flux control and general pathogen-inhibition mechanisms remain explicit limits. No independent scientific sign-off is claimed.
