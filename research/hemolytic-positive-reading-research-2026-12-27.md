# What a beta reading establishes

The [hemolytic record](../data/traits/other/hemolytic.yaml) describes the ability to lyse red blood cells. Its graph interprets one reported category. It leaves the biological explanation open.

## Two steps in the interpretation

[Lee et al.](https://doi.org/10.3390/microorganisms12040776) list three observations and three categories in the same order in section 2.9. The second pair links a clear halo with beta hemolysis. Section 3.5 assigns the beta reading to the positive control. The two strains under study had gamma readings. Neither strain is a positive example here.

[Algammal et al.](https://doi.org/10.2147/IDR.S365254) explicitly call the beta category a positive result in the section on hemolytic activity. This supplies the second relationship. Both edges use **defines** because they describe how the authors read an observation. Neither edge asserts that a label causes a biological change.

The [negative record](../data/traits/other/non_hemolytic.yaml) uses the third pair from the same sentence in Lee et al. That reuse supplies no independent replication. The graph leaves the first category outside its scope. A positive reading alone does not identify a molecular cause or establish pathogenicity.

## Which class receives the result?

[METPO:1005026](https://w3id.org/metpo/1005026) supplies the exact definition and names [METPO:1005025](https://w3id.org/metpo/1005025) as its parent. The wording of the two definitions is close. The parent cites [OMP:0005117](http://purl.obolibrary.org/obo/OMP_0005117), the presence of hemolysis. OMP places both presence and absence under the broader [test](http://purl.obolibrary.org/obo/OMP_0000099). Treating the parent as the name of the test would lose that distinction.

This change retains the positive child and its parent. It makes no equivalence assertion and leaves the negative record unchanged. The existing example retains its earlier citation. The [source inventory](hemolytic-positive-reading-sources-2026-12-27.json) lists the two papers, both ontology sources and the scope of the taxonomic check.
