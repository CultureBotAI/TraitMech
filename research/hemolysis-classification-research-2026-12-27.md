# Is hemolysis a general test or a positive phenotype?

The [TraitMech record](../data/traits/other/hemolysis.yaml) follows the positive meaning of [METPO:1005025](https://w3id.org/metpo/1005025). Its definition describes an ability. Its related synonym, “presence of hemolysis”, agrees with that reading.

## Which relationships are supported?

In the METPO release of 12 June 2026, the [hemolytic class](../data/traits/other/hemolytic.yaml) is a subclass of hemolysis. Hemolysis is a subclass of [phenotype](../data/traits/upper/phenotype.yaml). The new graph records these two explicit subclass assertions. The definitions of the positive child and its parent supply no clear distinguishing criterion. The graph makes no equivalence claim and leaves the biological cause open.

The source also places [non-hemolytic](../data/traits/other/non_hemolytic.yaml) under hemolysis. That would give the absence class a parent defined by the corresponding ability. The curated negative record already points directly to phenotype. Its open discussion, `non-hemolytic-parent-gap`, explains that choice. This review preserves it.

## Where does the ambiguity come from?

METPO attributes its definition to [presence of hemolysis](http://purl.obolibrary.org/obo/OMP_0005117). A separate annotation attributes the related synonym to MetaTraits. Neither annotation asserts equivalent classes. The obsolete term METPO:1000155 points to METPO:1005025 as its replacement and supplies no alternative parent.

The OMP release of 25 March 2024 assigns three direct children to the [general test](http://purl.obolibrary.org/obo/OMP_0000099). They describe presence, [absence](http://purl.obolibrary.org/obo/OMP_0000208) and an [altered result](http://purl.obolibrary.org/obo/OMP_0000206). A result relative to a control answers a different question from simple presence. The neutral test would accommodate these distinctions. A change to the METPO hierarchy remains open.

The [source inventory](hemolysis-classification-sources-2026-12-27.json) records both ontology versions, exact class relationships and six excerpt locations. The existing example retains its prior citation. The independent taxonomy check covers its identifier and label only.
