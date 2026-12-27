# How Atg8 and Atg11 recognize the mitochondrial receptor in budding yeast

Atg32 can associate with an Atg8-bearing membrane in two ways. A short region of the receptor binds Atg8. The scaffold Atg11 can also recruit a receptor fragment whose Atg8-binding motif has been disrupted. The second observation explains why finding Atg32 on a membrane does not, by itself, establish direct binding to Atg8.

The [mitophagy record](../data/traits/physiology/mitophagy.yaml) now represents three interactions in the *Saccharomyces cerevisiae* graph. Each rests on a different comparison.

| Interaction | Observation | What remains open |
| --- | --- | --- |
| Atg8 and Atg32 | A receptor peptide binds Atg8. Changes at the interface impair both association with free Atg8 and mitophagy. | How often this contact occurs on a native membrane |
| Atg8 and Atg11 | Purified Atg11 associated with vesicles carrying Atg8 and failed to accumulate on control vesicles lacking it. | When this contact forms in a cell |
| Atg11 and Atg32 | In yeast, changing Atg32 at position 114 reduced recovery of Atg11 with the receptor. In a separate experiment Atg11 recruited a receptor fragment to vesicles. | The number of molecules in the native complex |

## How much of the receptor did the structure cover?

[Kondo-Okamoto et al.](https://doi.org/10.1074/jbc.M111.299917) describe the peptide contact in their abstract. The curated records for [Atg8](https://www.uniprot.org/uniprotkb/P38182/entry) and [Atg32](https://www.uniprot.org/uniprotkb/P40458/entry) both cite the study. Their cross-references for 3VXW map chain A to residues 1–116 of Atg8 and chain B to residues 85–90 of Atg32. Those six receptor residues exclude position 114. The mappings describe structural coverage and leave the configuration of the whole receptor open.

## Which interaction changed in cells?

[Aoki et al.](https://doi.org/10.1091/mbc.E11-02-0145) found that Atg32 S114A still localized to mitochondria. It also gave a two-hybrid signal with Atg8. Yet little Atg11 came down with the altered receptor in Figure 3C, and the mitochondrial reporter showed no detectable processing in Figure 2D.

Their account of Supplemental Figure S4 reports puncta on the vacuolar rim in 36.6% of cells with wild-type Atg32, 4.5% with S114A and 2.0% with S114A/S119A. These percentages describe cells expressing tagged receptor constructs in a background lacking Atg1 and endogenous Atg32. They cannot measure the fraction of mitochondria degraded. One occurrence of “vascular rim” in the text conflicts with the adjacent descriptions of the vacuolar rim.

## What the model membranes add

[Matscheko et al.](https://doi.org/10.1371/journal.pbio.3000377) used a soluble Atg32 fragment spanning residues 1–376. In Figure 5A the fragment with the altered binding motif associated with Atg8-bearing vesicles when Atg11 was present. Figure S4C reports a related control with a second change that mimics phosphorylation. The authors could not confirm direct Atg11–Atg32 binding in solution. Recruitment to a surface and complex formation in solution have different requirements.

The [source inventory](mitophagy-contacts-sources-2026-12-27.json) records the eight excerpt checks and the reference proteins. This review used the published text and captions without re-examining the original images or structure coordinates. S288c supplies the protein identity. The experiments do not establish that each laboratory stock carried an identical sequence. The [earlier comparison](mitophagy-causal-research-2026-12-19.md) explains why late reporter activity may include nonselective turnover.
