# Two enzymes catalyze the same reversible reaction

In *Zymomonas mobilis*, zinc-dependent AdhA and iron-dependent AdhB can each oxidize ethanol and reduce acetaldehyde. [Neale and colleagues](https://doi.org/10.1111/j.1432-1033.1986.tb09366.x) report both measurements for each purified enzyme in Table 2. Figure 2 shows the two directions separately.

| Direction | Substrates | Products | Reaction |
| --- | --- | --- | --- |
| Ethanol oxidation | Ethanol and NAD⁺ | Acetaldehyde, NADH and a proton | [RHEA:25291](https://www.rhea-db.org/rhea/25291) |
| Acetaldehyde reduction | Acetaldehyde, NADH and a proton | Ethanol and NAD⁺ | [RHEA:25292](https://www.rhea-db.org/rhea/25292) |

The [record](../data/traits/physiology/nad_dependent_alcohol_dehydrogenase_activity.yaml) uses the ionic forms NAD(1−) and NADH(2−). Both equations conserve atoms and carry net charge −1 on each side. The proton accounts for the reaction balance. These observations do not address proton transport.

## Which evidence identifies each enzyme?

[The adhA study](https://pubmed.ncbi.nlm.nih.gov/2185223/) assigns enzyme I to a zinc-dependent family. [P20368](https://www.uniprot.org/uniprotkb/P20368/entry) lists general alcohol reactions. Its zinc site IPR002328 identifies only part of the protein. The evidence for ethanol as a substrate comes from the purified enzyme measurements.

[The adhB study](https://pubmed.ncbi.nlm.nih.gov/3584063/) identifies enzyme II. [P0DJA2](https://www.uniprot.org/uniprotkb/P0DJA2/entry) lists the ethanol reaction in both directions and belongs to IPR039697. Only AdhB carries the IPR001670 domain that the earlier graph assigned to both proteins.

The [ZM4 study](https://pubmed.ncbi.nlm.nih.gov/21295587/) identifies both enzymes and reports structures for enzyme II. The [CP4 genome report](https://pubmed.ncbi.nlm.nih.gov/24407627/) distinguishes the two strains. The protein records group both names. The purification study included ZM4 and ZM6, so each accession serves as a reference example without identifying every historical preparation.

## What the measurements leave open

Extract measurements and estimates of relative activity cannot establish how much ethanol each enzyme produces in a living cell. A [proposed redox cycle](https://pubmed.ncbi.nlm.nih.gov/12095609/) assigns opposite roles to the enzymes. Neither direction in the graph requires that cycle. The broader [EC activity](https://iubmb.qmul.ac.uk/enzyme/EC1/1/1/1.html) includes secondary alcohols, whose oxidation produces ketones. The [source inventory](nad_dependent_alcohol_dehydrogenase_activity-causal-sources-2026-12-26.json) records the evidence for the ethanol example and the limits of each comparison.
