# Which stalk experiment identifies a protein?

The [stalk contraction record](../data/traits/physiology/stalk_contraction.yaml) concerns active shortening of the distance between the two ends of a stalk. The [earlier assessment](stalk_contraction-mechanism-followup-2026-12-18.md) examined an antibody that recognized more than one band in *Vorticella*. An [original project report](https://yamadazaidan.jp/wordpress/wp-content/uploads/2021/09/2001_asai.pdf) brings together two other lines of evidence. They concern different ciliates.

## A sequence in *Zoothamnium*

Pages 1–2 of the report describe two spasmins from *Zoothamnium arbuscula* strain Kawagoe. Page 7 lists the [gene paper](https://doi.org/10.1016/S0923-2508%2803%2900050-0) as in press. The abstract on page 8 and the published abstract describe the same gene results.

The [UniProt search](https://rest.uniprot.org/uniprotkb/search?query=spasmin&format=json&size=500) links both entries to that paper. [Q8IAC5](https://www.uniprot.org/uniprotkb/Q8IAC5/entry) corresponds to the predicted 177-residue product of the complete spasmin 1 gene. [Q8IAC4](https://www.uniprot.org/uniprotkb/Q8IAC4/entry) represents a fragment of spasmin 2. The authors inferred calcium binding at one site from its sequence. The abstract gives no measurement of how either protein individually affects stalk length.

## A binding partner in *Carchesium*

Page 3 of the project report describes a calcium-dependent association between spasmin and a component of about 200 kDa discovered in *Carchesium*. The authors also detected other potential partners. They report that sequence analysis of the large protein was still in progress. Their observation that the whole apparatus and spasmin in solution changed helical content in opposite directions does not identify which other protein changed structure.

[Fang and colleagues](https://protistology.jp/journal/jjp38/007-108.pdf#page=95) compared coiling in young *Carchesium polypinum* stalks (printed pages 101–102). They distinguished reduced contraction in their comparison from the deterioration of older stalks. A fluorescent label marked both the contractile thread and a band near 200 kDa. The comparison involved the whole apparatus, so the effect cannot be assigned uniquely to the labeled band. The authors proposed a relationship to a protein near 50 kDa in *Vorticella*. Molecular mass alone cannot establish that relationship.

## Graph decision

The [five-genus UniProt search](https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3AVorticella%20OR%20organism_name%3AZoothamnium%20OR%20organism_name%3ACarchesium%20OR%20organism_name%3APseudovorticella%20OR%20organism_name%3AEpistylis%29&format=json&size=500) returned 27 *Carchesium* entries. They describe an alpha-tubulin and cytochrome oxidase subunit 1 sequences. The search leaves the 200 kDa component unidentified. Assigning either Kawagoe sequence to the *Carchesium* experiment would conflate the organisms and the binding partners. The direct evidence for stalk coiling stands, and the protein responsible for shortening remains an open question.

The [source record](stalk_contraction-mechanism-followup-2026-12-19.json) separates the reported interactions, sequence assignments, whole-stalk measurements and proposed interpretations.
