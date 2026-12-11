"""Add 32 microbiology traits reconciled from EVADES (DOI:10.1002/pro.70888, #2109).

Creates:
- 6 missing prokaryotic (bacterial/archaeal) defense and genomics traits
  (traitmech:000736-traitmech:000741; METPO:1068900-METPO:1068905), and
- 26 phage/archaeal-virus/MGE anti-defense system traits: umbrella, 8
  mechanistic-strategy/multicomponent classes, and 17 multi-source
  target-family classes (traitmech:000742-traitmech:000767;
  METPO:1068906-METPO:1068931), plus the companion ROBOT-template proposal
  at proposals/metpo_traitmech_v612/metpo_proposal_classes_robot.tsv.

Dry-run by default: validates every TraitRecord in a temporary directory via
`write_validated_trait` without mutating the repository. Pass `--apply` to
write the validated YAML files and ROBOT proposal TSV.
"""

from __future__ import annotations

import argparse
import csv
import io
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from traitmech.curate.curation_event import record_curation_event  # noqa: E402
from traitmech.validation.write_validated import write_validated_trait  # noqa: E402

PROPOSAL_DIR = ROOT / "proposals/metpo_traitmech_v612"
PROPOSAL_TSV = PROPOSAL_DIR / "metpo_proposal_classes_robot.tsv"
SUBSET_TAG = "metpo_traitmech_2026_12"
TIMESTAMP = "2026-12-10T08:16:52Z"
REVIEW_TIMESTAMP = "2026-12-11T01:46:37Z"
CURATOR = "antigravity"
POSED_DATE = "2026-12-10"

EVADES_DOI = "DOI:10.1002/pro.70888"
EVADES_MOA_DOI = "DOI:10.26508/lsa.202603724"
ADF_DOI = "DOI:10.1093/nar/gkae1171"
DBAPIS_DOI = "DOI:10.1093/nar/gkad932"
REV2026_DOI = "DOI:10.1111/1751-7915.70462"


@dataclass(frozen=True)
class TraitSpec:
    """Declarative specification for one EVADES-derived TraitRecord."""

    identifier: str
    proposed_metpo_id: str
    proposed_parent_metpo_id: str
    slug: str
    category: str
    label: str
    definition: str
    definition_source: str
    parent_traits: tuple[str, ...]
    synonyms: tuple[tuple[str, str, str], ...]
    evidence: tuple[tuple[str, str, str], ...]
    canonical_examples: tuple[tuple[str, str, str, str], ...]
    graph: dict
    discussion: dict
    priority: str = "MEDIUM"
    observation: str = ""
    definition_sources: tuple[str, ...] | None = None

    @property
    def rel_path(self) -> Path:
        return Path("data/traits") / self.category.lower() / f"{self.slug}.yaml"


def _ev(reference: str, snippet: str, notes: str) -> dict:
    return {"reference": reference, "snippet": snippet, "notes": notes}


def _node(
    node_id: str,
    label: str,
    node_type: str,
    description: str,
    grounding: str | None = None,
) -> dict:
    item: dict = {
        "node_id": node_id,
        "label": label,
        "node_type": node_type,
        "description": description,
    }
    if grounding:
        item["grounding"] = grounding
    return item


def _edge(
    subject: str,
    predicate: str,
    predicate_id: str,
    obj: str,
    description: str,
    evidence: list[dict],
) -> dict:
    return {
        "subject": subject,
        "predicate": predicate,
        "predicate_id": predicate_id,
        "object": obj,
        "description": description,
        "evidence": evidence,
    }


def _indefinite_article(phrase: str) -> str:
    """Return 'An' before vowel-initial English phrases and 'A' otherwise."""
    stripped = phrase.lstrip()
    return "An" if stripped and stripped[0].lower() in "aeiou" else "A"


def _anti_defense_graph(
    *,
    slug: str,
    label: str,
    identifier: str,
    title: str,
    description: str,
    scope_notes: str,
    locus_label: str,
    locus_desc: str,
    process_id: str,
    process_label: str,
    process_desc: str,
    target_node: dict | None,
    ev_locus_to_process: tuple[str, str, str],
    ev_process_to_target: tuple[str, str, str] | None,
    ev_process_to_trait: tuple[str, str, str],
    ev_isa: tuple[str, str, str],
    target_predicate: str = "inhibits",
) -> dict:
    """Build a standard NONMECHANISTIC system-level anti-defense causal graph."""
    locus_id = f"{slug}_locus"
    trait_id = f"{slug}_trait"
    nodes = [
        _node(locus_id, locus_label, "GENETIC_ELEMENT", locus_desc),
        _node(process_id, process_label, "BIOLOGICAL_PROCESS", process_desc),
        _node(trait_id, label, "TRAIT", f"Possession of a genome-encoded {label}.", identifier),
        _node(
            "anti_defense_system_trait",
            "anti-defense system",
            "TRAIT",
            (
                "Possession by a phage, archaeal virus, or mobile genetic element of one or more "
                "systems that inhibit, evade, or bypass prokaryotic antiviral defenses."
            ),
            "traitmech:000742",
        ),
    ]
    edges = [
        _edge(
            locus_id,
            "contributes to",
            "RO:0002326",
            process_id,
            f"{_indefinite_article(locus_label)} {locus_label} encodes components executing {process_label}.",
            [_ev(*ev_locus_to_process)],
        ),
        _edge(
            process_id,
            "confers",
            "METPO:2007700",
            trait_id,
            f"{process_label[0].upper()}{process_label[1:]} realizes the {label} trait.",
            [_ev(*ev_process_to_trait)],
        ),
        _edge(
            trait_id,
            "is a",
            "rdfs:subClassOf",
            "anti_defense_system_trait",
            f"{label[0].upper()}{label[1:]} is a subclass of anti-defense system.",
            [_ev(*ev_isa)],
        ),
    ]
    if target_node is not None and ev_process_to_target is not None:
        nodes.append(target_node)
        edges.insert(
            1,
            _edge(
                process_id,
                target_predicate,
                "RO:0002212",
                target_node["node_id"],
                f"{process_label[0].upper()}{process_label[1:]} counteracts {target_node['label']}.",
                [_ev(*ev_process_to_target)],
            ),
        )
    return {
        "graph_id": f"{slug}_activity",
        "title": title,
        "description": description,
        "scope_status": "NONMECHANISTIC",
        "scope_notes": scope_notes,
        "nodes": nodes,
        "edges": edges,
    }


TRAIT_SPECS: list[TraitSpec] = [
    # =========================================================================
    # Group A: 6 missing prokaryotic defense and genomics traits
    # =========================================================================
    TraitSpec(
        identifier="traitmech:000736",
        proposed_metpo_id="METPO:1068900",
        proposed_parent_metpo_id="METPO:1000188",
        slug="toxin_antitoxin_system",
        category="GENOMICS",
        label="toxin-antitoxin system",
        definition=(
            "A genomics trait describing possession of a prokaryotic genetic module encoding a "
            "toxin capable of inhibiting an essential cellular process and a cognate protein or "
            "RNA antitoxin that counteracts the toxin, mediating functions including plasmid "
            "maintenance, abortive antiphage defense, or growth arrest."
        ),
        definition_source="DOI:10.1016/j.molcel.2018.01.003",
        parent_traits=("METPO:1000188",),
        synonyms=(
            ("TA system", "EXACT_SYNONYM", "DOI:10.1111/j.1365-2958.2012.07974.x"),
            ("toxin-antitoxin module", "EXACT_SYNONYM", "DOI:10.1038/nchembio.1364"),
        ),
        evidence=(
            (
                "DOI:10.1016/j.molcel.2018.01.003",
                (
                    "Bacterial toxin-antitoxin (TA) modules are abundant genetic elements that "
                    "encode a toxin protein capable of inhibiting cell growth and an antitoxin "
                    "that counteracts the toxin."
                ),
                "Harms et al. define bacterial toxin-antitoxin modules and their two-part toxin/antitoxin architecture.",
            ),
            (
                "DOI:10.1038/s41579-021-00661-1",
                (
                    "Toxin-antitoxin systems are widespread in bacterial genomes. They are "
                    "usually composed of two elements: a toxin that inhibits an essential "
                    "cellular process and an antitoxin that counteracts its cognate toxin."
                ),
                "Jurenas et al. review the prevalence, two-component architecture, and viral defense / plasmid stability roles of TA systems.",
            ),
            (
                "DOI:10.1534/genetics.110.121798",
                (
                    "Ectopic expression of RnlA caused inhibition of cell growth and rapid "
                    "degradation of mRNAs in ΔrnlAB cells. On the other hand, RnlB neutralized "
                    "these RnlA effects."
                ),
                "Koga et al. establish the endogenous Escherichia coli K-12 chromosomal rnlA-rnlB locus as an antiphage toxin-antitoxin system.",
            ),
            (
                "DOI:10.1016/j.molcel.2013.02.002",
                (
                    "Toxin-antitoxin (TA) modules, composed of a toxic protein and a "
                    "counteracting antitoxin, play important roles in bacterial physiology."
                ),
                "Sberro et al. heterologously screened 388 microbial genomes in E. coli to uncover widespread bacterial TA families and antiphage defense modules.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:562",
                "Escherichia coli",
                "DOI:10.1534/genetics.110.121798",
                (
                    "Escherichia coli K-12 natively harbors the chromosomal rnlA-rnlB "
                    "toxin-antitoxin system, which antagonizes bacteriophage T4 dmd mutants."
                ),
            ),
        ),
        graph={
            "graph_id": "toxin_antitoxin_system_activity",
            "title": "Toxin-antitoxin modules regulate toxin-mediated growth inhibition",
            "description": (
                "System-level sketch linking prokaryotic toxin-antitoxin loci to cognate "
                "antitoxin control, toxin-mediated cellular inhibition, and the umbrella "
                "toxin-antitoxin system trait."
            ),
            "scope_status": "NONMECHANISTIC",
            "scope_notes": (
                "Umbrella genomics trait spanning TA types I-VIII with distinct protein or RNA "
                "antitoxins and diverse toxin targets; individual TA families should carry "
                "family-specific mechanistic graphs."
            ),
            "nodes": [
                _node(
                    "toxin_antitoxin_locus",
                    "toxin-antitoxin locus",
                    "GENETIC_ELEMENT",
                    "Prokaryotic chromosomal or MGE-borne genetic module encoding a toxin and its cognate antitoxin.",
                ),
                _node(
                    "toxin_antitoxin_regulation",
                    "cognate antitoxin neutralization of toxin",
                    "BIOLOGICAL_PROCESS",
                    "Neutralization or transcriptional/translational control of a toxin by its cognate protein or RNA antitoxin.",
                ),
                _node(
                    "ta_mediated_growth_or_phage_restriction",
                    "toxin-antitoxin-mediated growth arrest or phage restriction",
                    "BIOLOGICAL_PROCESS",
                    "Activation of the toxin component to inhibit essential cellular processes during plasmid loss or phage infection.",
                ),
                _node(
                    "toxin_antitoxin_system_trait",
                    "toxin-antitoxin system",
                    "TRAIT",
                    "Possession of a genome-encoded prokaryotic toxin-antitoxin system.",
                    "traitmech:000736",
                ),
            ],
            "edges": [
                _edge(
                    "toxin_antitoxin_locus",
                    "contributes to",
                    "RO:0002326",
                    "toxin_antitoxin_regulation",
                    "TA loci encode cognate antitoxins that counteract toxin activity under basal conditions.",
                    [
                        _ev(
                            "DOI:10.1016/j.molcel.2018.01.003",
                            "Antitoxins are proteins or RNAs that often control their cognate toxins through direct interactions and, in conjunction with other signaling elements, through transcriptional and translational regulation of TA module expression.",
                            "Harms et al. describe protein and RNA antitoxin control of cognate toxins.",
                        )
                    ],
                ),
                _edge(
                    "toxin_antitoxin_regulation",
                    "inhibits",
                    "RO:0002212",
                    "ta_mediated_growth_or_phage_restriction",
                    "Intact antitoxin activity suppresses toxic growth arrest until triggered by curing or phage infection.",
                    [
                        _ev(
                            "DOI:10.1038/s41579-021-00661-1",
                            "Toxin-antitoxin systems are widespread in bacterial genomes. They are usually composed of two elements: a toxin that inhibits an essential cellular process and an antitoxin that counteracts its cognate toxin.",
                            "Jurenas et al. define cognate antitoxin counteraction of toxin activity.",
                        )
                    ],
                ),
                _edge(
                    "ta_mediated_growth_or_phage_restriction",
                    "confers",
                    "METPO:2007700",
                    "toxin_antitoxin_system_trait",
                    "Regulated toxin-antitoxin activity realizes the toxin-antitoxin system trait.",
                    [
                        _ev(
                            "DOI:10.1016/j.molcel.2013.02.002",
                            "Infection experiments with T7 phage showed that two of the new modules can provide resistance against phage.",
                            "Sberro et al. link TA modules directly to antiphage resistance.",
                        )
                    ],
                ),
            ],
        },
        discussion={
            "discussion_id": "toxin-antitoxin-parent-reconciliation",
            "prompt": "Reconcile existing TraitMech TA family records under toxin-antitoxin system where appropriate.",
            "kind": "CURATION_TODO",
            "status": "OPEN",
            "rationale": (
                "Several existing TraitMech defense records (such as ToxIN, MazEF, DarTG, RnlAB, "
                "SanaTA, CapRel, and ShosTA) currently sit under phage defense system or abortive "
                "infection system. Because not all toxin-antitoxin systems act exclusively in "
                "antiphage defense, this umbrella sits under quality (METPO:1000188); existing "
                "TA-family records were left unmodified in this EVADES intake PR to avoid "
                "scope expansion and cross-PR merge conflicts."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        priority="HIGH",
        observation="Umbrella class for bacterial and archaeal TA systems referenced by EVADES.",
        definition_sources=(
            "DOI:10.1016/j.molcel.2018.01.003",
            "DOI:10.1038/s41579-021-00661-1",
            "DOI:10.1534/genetics.110.121798",
        ),
    ),
    TraitSpec(
        identifier="traitmech:000737",
        proposed_metpo_id="METPO:1068901",
        proposed_parent_metpo_id="METPO:1068900",
        slug="phd_doc_system",
        category="GENOMICS",
        label="Phd-Doc system",
        definition=(
            "A toxin-antitoxin system in which an organism or mobile genetic element possesses a "
            "phd-doc type II operon encoding the Fic-family kinase toxin Doc, which inhibits "
            "translation elongation factor EF-Tu by phosphorylation, and its cognate antitoxin "
            "Phd, mediating plasmid addiction or antiphage immunity."
        ),
        definition_source="DOI:10.1006/jmbi.1993.1521",
        parent_traits=("traitmech:000736",),
        synonyms=(
            ("phd-doc addiction module", "RELATED_SYNONYM", "DOI:10.1006/jmbi.1993.1521"),
            ("doc-phd toxin-antitoxin module", "EXACT_SYNONYM", "DOI:10.1038/nchembio.1364"),
        ),
        evidence=(
            (
                "DOI:10.1006/jmbi.1993.1521",
                (
                    "The plasmid withdrawal response depends on a gene named doc (death on "
                    "curing), encoding a 126 amino acid protein."
                ),
                "Lehnherr et al. discovered the phage P1 plasmid-prophage phd-doc addiction operon.",
            ),
            (
                "DOI:10.1038/nchembio.1364",
                (
                    "Doc is a new type of kinase that inhibits bacterial translation by "
                    "phosphorylating the conserved threonine (Thr382) of the translation "
                    "elongation factor EF-Tu, rendering EF-Tu unable to bind aminoacylated tRNAs."
                ),
                "Castro-Roa et al. established Doc's Fic-domain kinase mechanism on EF-Tu Thr382.",
            ),
            (
                "DOI:10.1038/nchembio.2078",
                (
                    "We provide evidence that the IDR of Phd provides an entropic barrier "
                    "precluding full operon repression in the absence of Doc. Binding of Doc "
                    "results in a cooperativity switch and consequent strong operon repression, "
                    "enabling context-specific modulation of the regulatory process."
                ),
                "Garcia-Pino et al. characterized conditional cooperativity in Phd-Doc transcriptional regulation.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2886926",
                "Escherichia phage P1",
                "DOI:10.1006/jmbi.1993.1521",
                (
                    "The canonical phd-doc operon was discovered on the temperate bacteriophage "
                    "P1 plasmid prophage maintained in Escherichia coli."
                ),
            ),
        ),
        graph={
            "graph_id": "phd_doc_system_activity",
            "title": "Phd-Doc operons couple Phd neutralization with Doc phosphorylation of EF-Tu",
            "description": (
                "System-level sketch linking a phd-doc operon to Phd antitoxin neutralization, "
                "Doc kinase-mediated translation inhibition, and the Phd-Doc system trait."
            ),
            "scope_status": "NONMECHANISTIC",
            "scope_notes": (
                "Captures Phd-Doc at the system level across bacterial plasmid prophages (e.g., P1) "
                "and archaeal homologs (e.g., Saccharolobus islandicus) without assigning one "
                "taxon-specific UniProt example."
            ),
            "nodes": [
                _node(
                    "phd_doc_operon",
                    "phd-doc operon",
                    "GENETIC_ELEMENT",
                    "Type II toxin-antitoxin operon encoding the Phd antitoxin and Fic-family kinase toxin Doc.",
                ),
                _node(
                    "doc_ef_tu_translation_inhibition",
                    "Doc-mediated EF-Tu phosphorylation and translation inhibition",
                    "BIOLOGICAL_PROCESS",
                    "Phosphorylation of EF-Tu by Doc toxin, blocking aminoacyl-tRNA binding and arresting translation.",
                ),
                _node(
                    "phd_doc_system_trait",
                    "Phd-Doc system",
                    "TRAIT",
                    "Possession of a genome-encoded Phd-Doc type II toxin-antitoxin system.",
                    "traitmech:000737",
                ),
                _node(
                    "toxin_antitoxin_system_trait",
                    "toxin-antitoxin system",
                    "TRAIT",
                    "Possession of a genome-encoded prokaryotic toxin-antitoxin system.",
                    "traitmech:000736",
                ),
            ],
            "edges": [
                _edge(
                    "phd_doc_operon",
                    "contributes to",
                    "RO:0002326",
                    "doc_ef_tu_translation_inhibition",
                    "The phd-doc operon encodes the Doc kinase toxin that phosphorylates EF-Tu when released from Phd.",
                    [
                        _ev(
                            "DOI:10.1038/nchembio.1364",
                            "Doc is a new type of kinase that inhibits bacterial translation by phosphorylating the conserved threonine (Thr382) of the translation elongation factor EF-Tu, rendering EF-Tu unable to bind aminoacylated tRNAs.",
                            "Castro-Roa et al. link Doc from the doc-phd module to bacterial translation inhibition.",
                        )
                    ],
                ),
                _edge(
                    "doc_ef_tu_translation_inhibition",
                    "confers",
                    "METPO:2007700",
                    "phd_doc_system_trait",
                    "Regulated Doc-mediated translation arrest realizes the Phd-Doc toxin-antitoxin system trait.",
                    [
                        _ev(
                            "DOI:10.1006/jmbi.1993.1521",
                            "In cells that retain P1 the killing is prevented by the product of a gene named phd (prevent host death), encoding a 73 amino acid protein.",
                            "Lehnherr et al. show Phd prevents Doc-mediated host killing in P1 lysogens.",
                        )
                    ],
                ),
                _edge(
                    "phd_doc_system_trait",
                    "is a",
                    "rdfs:subClassOf",
                    "toxin_antitoxin_system_trait",
                    "Phd-Doc system possession is a type II toxin-antitoxin system trait.",
                    [
                        _ev(
                            "DOI:10.1038/nchembio.1364",
                            "Doc from the doc-phd toxin-antitoxin module is a member of the Fic family and inhibits bacterial translation by an unknown mechanism.",
                            "Castro-Roa et al. explicitly classify doc-phd as a toxin-antitoxin module.",
                        )
                    ],
                ),
            ],
        },
        discussion={
            "discussion_id": "phd-doc-archaeal-antiviral-scope",
            "prompt": "Track viral counter-defenses targeting bacterial and archaeal Phd-Doc homologs.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Phd-Doc was originally characterized as a plasmid-prophage addiction module in "
                "phage P1 and is countered by lambda RexB (DOI:10.1073/pnas.95.26.15481) and by "
                "archaeal virus SMV1 gp44 (ADG.17) in Saccharolobus islandicus "
                "(DOI:10.1038/s41467-024-48074-x). Taxon-specific UniProt protein examples remain "
                "to be curated in a follow-up mechanistic pass."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="Type II TA family targeted by EVADES ADPs (lambda RexB and archaeal ADG.17/SMV1 gp44).",
    ),
    TraitSpec(
        identifier="traitmech:000738",
        proposed_metpo_id="METPO:1068902",
        proposed_parent_metpo_id="METPO:1068900",
        slug="lsoab_system",
        category="GENOMICS",
        label="LsoAB system",
        definition=(
            "A toxin-antitoxin system in which a bacterium possesses an lsoAB locus encoding the "
            "HEPN-family endoribonuclease toxin LsoA and its cognate antitoxin LsoB, conferring "
            "antiphage resistance against phages lacking a functional Dmd-like antitoxin."
        ),
        definition_source="DOI:10.1111/j.1365-2958.2012.07975.x",
        parent_traits=("traitmech:000736",),
        synonyms=(
            ("lsoAB", "RELATED_SYNONYM", "DOI:10.1111/j.1365-2958.2012.07974.x"),
        ),
        evidence=(
            (
                "DOI:10.1111/j.1365-2958.2012.07975.x",
                (
                    "Enterohaemorrhagic Escherichia coli O157:H7 harbours a cryptic plasmid, "
                    "pOSAK1, that carries only three ORFs: mobA (involved in plasmid "
                    "mobilization), ORF1 and ORF2. Predicted proteins encoded by these two ORFs "
                    "were found to share a weak homology with RnlA and RnlB, respectively, a "
                    "toxin–antitoxin system encoded on the E. coli K-12 chromosome. Here, we "
                    "report that lsoA (ORF1) encodes a toxin and lsoB (ORF2) an antitoxin."
                ),
                "Otsuka and Yonesaki discovered and defined the plasmid pOSAK1 lsoAB toxin-antitoxin system in E. coli O157:H7.",
            ),
            (
                "DOI:10.1111/j.1365-2958.2012.07974.x",
                (
                    "The study by Otsuka and Yonesaki, published in this issue of Molecular "
                    "Microbiology, describes a new plasmid-encoded TA system, lsoAB, which "
                    "confers resistance to a dmd(-) mutant of bacteriophage T4 through the "
                    "activity of the LsoA toxin."
                ),
                "Short et al. summarize LsoAB as a plasmid-encoded antiphage TA system active against T4 dmd mutants.",
            ),
            (
                "DOI:10.1111/mmi.13420",
                (
                    "Dmd from T4 phage can suppress the toxicities of homologous toxins LsoA and "
                    "RnlA from Escherichia coli, representing the first example of a phage "
                    "antitoxin against multiple bacterial toxins in known TA systems."
                ),
                "Wan et al. structurally characterized LsoA inhibition by phage T4 antitoxin Dmd.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:562",
                "Escherichia coli",
                "DOI:10.1111/j.1365-2958.2012.07975.x",
                (
                    "Enterohemorrhagic Escherichia coli O157:H7 natively carries lsoAB on the "
                    "cryptic plasmid pOSAK1."
                ),
            ),
        ),
        graph={
            "graph_id": "lsoab_system_activity",
            "title": "LsoAB loci confer toxin-antitoxin-mediated antiphage defense",
            "description": (
                "System-level sketch linking an lsoAB locus to LsoA toxin antiphage activity "
                "and LsoAB system possession."
            ),
            "scope_status": "NONMECHANISTIC",
            "scope_notes": (
                "System-level representation of LsoAB as a plasmid-encoded type II TA system "
                "homologous to RnlAB; specific RNA cleavage kinetics and protein examples remain "
                "deferred."
            ),
            "nodes": [
                _node(
                    "lsoab_locus",
                    "lsoAB locus",
                    "GENETIC_ELEMENT",
                    "Plasmid-borne type II toxin-antitoxin locus encoding the LsoA toxin and LsoB antitoxin.",
                ),
                _node(
                    "lsoa_antiphage_activity",
                    "LsoA-mediated antiphage toxin activity",
                    "BIOLOGICAL_PROCESS",
                    "Antiphage growth-inhibitory toxin activity of LsoA when freed from LsoB during phage infection.",
                ),
                _node(
                    "lsoab_system_trait",
                    "LsoAB system",
                    "TRAIT",
                    "Possession of a genome-encoded LsoAB toxin-antitoxin system.",
                    "traitmech:000738",
                ),
                _node(
                    "toxin_antitoxin_system_trait",
                    "toxin-antitoxin system",
                    "TRAIT",
                    "Possession of a genome-encoded prokaryotic toxin-antitoxin system.",
                    "traitmech:000736",
                ),
            ],
            "edges": [
                _edge(
                    "lsoab_locus",
                    "contributes to",
                    "RO:0002326",
                    "lsoa_antiphage_activity",
                    "The lsoAB locus encodes the LsoA toxin that restricts T4 dmd-mutant phage infection.",
                    [
                        _ev(
                            "DOI:10.1111/j.1365-2958.2012.07974.x",
                            "The study by Otsuka and Yonesaki, published in this issue of Molecular Microbiology, describes a new plasmid-encoded TA system, lsoAB, which confers resistance to a dmd(-) mutant of bacteriophage T4 through the activity of the LsoA toxin.",
                            "Short et al. link lsoAB directly to LsoA-mediated phage resistance.",
                        )
                    ],
                ),
                _edge(
                    "lsoa_antiphage_activity",
                    "confers",
                    "METPO:2007700",
                    "lsoab_system_trait",
                    "LsoA-mediated antiphage toxin activity realizes the LsoAB system trait.",
                    [
                        _ev(
                            "DOI:10.1111/mmi.13420",
                            "Further mutagenesis identified the conserved Dmd-binding residues (R243, E246 and R305) of LsoA are vital for its toxicity, and suggested Dmd and LsoB may possess different inhibitory mechanisms against LsoA toxicity.",
                            "Wan et al. confirm active-site residues essential for LsoA toxicity.",
                        )
                    ],
                ),
                _edge(
                    "lsoab_system_trait",
                    "is a",
                    "rdfs:subClassOf",
                    "toxin_antitoxin_system_trait",
                    "LsoAB system possession is a toxin-antitoxin system trait.",
                    [
                        _ev(
                            "DOI:10.1111/j.1365-2958.2012.07974.x",
                            "The study by Otsuka and Yonesaki, published in this issue of Molecular Microbiology, describes a new plasmid-encoded TA system, lsoAB, which confers resistance to a dmd(-) mutant of bacteriophage T4 through the activity of the LsoA toxin.",
                            "Short et al. classify lsoAB as a plasmid-encoded toxin-antitoxin (TA) system.",
                        )
                    ],
                ),
            ],
        },
        discussion={
            "discussion_id": "lsoab-rnlab-orthology-and-uniprot",
            "prompt": "Curate taxon-paired UniProt examples for LsoA/LsoB and distinguish from chromosomal RnlAB.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "LsoAB (plasmid pOSAK1 in E. coli O157:H7) shares weak homology with chromosomal "
                "RnlAB (traitmech:000367) and both are inhibited by phage T4 Dmd, yet LsoB and "
                "RnlB antitoxins are not interchangeable. Keep LsoAB distinct from RnlAB and add "
                "reviewed UniProt protein examples in a dedicated protein-curation pass."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="Plasmid-borne TA system targeted alongside RnlAB by EVADES ADP T4 Dmd.",
    ),
    TraitSpec(
        identifier="traitmech:000739",
        proposed_metpo_id="METPO:1068903",
        proposed_parent_metpo_id="METPO:1000059",
        slug="o_antigen_mediated_phage_resistance",
        category="PHYSIOLOGY",
        label="O-antigen-mediated phage resistance",
        definition=(
            "A physiological phenotype in which surface lipopolysaccharide O-antigen "
            "polysaccharide chains of a Gram-negative bacterium sterically shield underlying "
            "outer-membrane or core-LPS receptors and impede bacteriophage adsorption and "
            "infection."
        ),
        definition_source="DOI:10.1371/journal.pbio.3003063",
        parent_traits=("METPO:1000059",),
        synonyms=(
            ("O-antigen barrier phage resistance", "RELATED_SYNONYM", "DOI:10.1371/journal.pbio.3003063"),
            ("O-antigen steric hindrance of phage", "RELATED_SYNONYM", "DOI:10.1128/aem.01384-25"),
        ),
        evidence=(
            (
                "DOI:10.1371/journal.pbio.3003063",
                (
                    "Our results highlighted dominant roles of the O-antigen barrier for viral "
                    "host recognition and of restriction-modification systems in bacterial "
                    "immunity."
                ),
                "Humolli et al. (BASEL completion) establish the O-antigen barrier as a dominant determinant of phage resistance using genetically restored wbbL(+) E. coli K-12.",
            ),
            (
                "DOI:10.1128/aem.01384-25",
                (
                    "Despite its broad host range, we observed significantly reduced efficiency "
                    "of plating (EOP) on a subset of Salmonella enterica strains, including "
                    "serovar Typhimurium 4/74 (S. 4/74). We found that O-antigen-mediated steric "
                    "hindrance contributes to this resistance, which can be partially overcome by "
                    "supplementation with the SP6 phage tailspike protein (TSP)."
                ),
                "Bosma et al. demonstrate that O-antigen-mediated steric hindrance restricts phage Felix O1 infectivity in wild-type Salmonella enterica serovar Typhimurium 4/74.",
            ),
            (
                "DOI:10.1371/journal.pbio.3001424",
                (
                    "Importantly, the adsorption to many potential hosts is blocked by long "
                    "O-antigen chains on the lipopolysaccharide (LPS) and other "
                    "exopolysaccharides that effectively shield the cell surface unless they can "
                    "be degraded or specifically serve as the phage’s primary receptor [33–36]."
                ),
                "Maffei et al. (PMC8594841 full text) summarize how long surface LPS O-antigen chains shield Gram-negative cell surfaces from bacteriophage adsorption.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:28901",
                "Salmonella enterica",
                "DOI:10.1128/aem.01384-25",
                (
                    "Wild-type Salmonella enterica serovar Typhimurium 4/74 exhibits "
                    "O-antigen-mediated steric hindrance against phage Felix O1."
                ),
            ),
        ),
        graph={
            "graph_id": "o_antigen_phage_resistance_activity",
            "title": "O-antigen surface polysaccharides impede phage receptor access",
            "description": (
                "System-level physiological sketch linking lipopolysaccharide O-antigen chains "
                "to steric shielding of phage receptors and O-antigen-mediated phage resistance."
            ),
            "scope_status": "NONMECHANISTIC",
            "scope_notes": (
                "Applies to phages blocked by O-antigen steric shielding; does not generalize to "
                "O-antigen-dependent phages that use O-antigen as an essential primary receptor."
            ),
            "nodes": [
                _node(
                    "lipopolysaccharide_o_antigen",
                    "lipopolysaccharide O-antigen layer",
                    "CELLULAR_LOCALIZATION",
                    "Outermost O-polysaccharide repeat layer of Gram-negative bacterial lipopolysaccharide.",
                ),
                _node(
                    "o_antigen_steric_phage_shielding",
                    "O-antigen-mediated steric hindrance of phage adsorption",
                    "BIOLOGICAL_PROCESS",
                    "Physical shielding of underlying outer-membrane or core-LPS phage receptors by surface O-antigen chains.",
                ),
                _node(
                    "o_antigen_mediated_phage_resistance_trait",
                    "O-antigen-mediated phage resistance",
                    "TRAIT",
                    "Physiological phage resistance conferred by a surface O-antigen polysaccharide barrier.",
                    "traitmech:000739",
                ),
            ],
            "edges": [
                _edge(
                    "lipopolysaccharide_o_antigen",
                    "contributes to",
                    "RO:0002326",
                    "o_antigen_steric_phage_shielding",
                    "Surface O-antigen polysaccharide layers create a steric barrier around underlying bacterial receptors.",
                    [
                        _ev(
                            "DOI:10.1371/journal.pbio.3003063",
                            "Our results highlighted dominant roles of the O-antigen barrier for viral host recognition and of restriction-modification systems in bacterial immunity.",
                            "Humolli et al. document the surface O-antigen barrier restricting viral host recognition.",
                        )
                    ],
                ),
                _edge(
                    "o_antigen_steric_phage_shielding",
                    "confers",
                    "METPO:2007700",
                    "o_antigen_mediated_phage_resistance_trait",
                    "Steric hindrance of phage access to terminal receptors confers O-antigen-mediated phage resistance.",
                    [
                        _ev(
                            "DOI:10.1128/aem.01384-25",
                            "Here, we report that S. 4/74 restricts FO1 through a combination of O-antigen-associated interference and a novel prophage-encoded resistance gene.",
                            "Bosma et al. demonstrate O-antigen steric interference directly restricting phage Felix O1 in S. enterica serovar Typhimurium 4/74.",
                        )
                    ],
                ),
            ],
        },
        discussion={
            "discussion_id": "o-antigen-barrier-vs-receptor-duality",
            "prompt": "Keep O-antigen steric shielding distinct from O-antigen receptor loss.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "O-antigen plays a dual, phage-specific role: it acts as a steric barrier "
                "protecting inner receptors from many phages (captured here, matching EVADES "
                "target 'O-antigen-based barrier'), while other podophages require O-antigen as "
                "a primary receptor and lose infectivity when O-antigen biosynthesis is disrupted. "
                "EVADES lists three uncharacterized anti-O-antigen-barrier candidates (Gnarl1-3) "
                "from a 2023 preprint (DOI:10.1101/2023.04.06.535777); no anti-O-antigen-barrier "
                "trait is minted until peer-reviewed mechanisms are established."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="Gram-negative envelope defense barrier corresponding to EVADES target 'O-antigen-based barrier'.",
    ),
    TraitSpec(
        identifier="traitmech:000740",
        proposed_metpo_id="METPO:1068904",
        proposed_parent_metpo_id="METPO:1000059",
        slug="lon_mediated_antiviral_defense",
        category="PHYSIOLOGY",
        label="Lon-mediated antiviral defense",
        definition=(
            "A physiological phenotype in which the bacterial ATP-dependent Lon protease "
            "contributes to antiviral defense by degrading essential bacteriophage proteins, "
            "such as phage genome-packaging endonucleases, thereby restricting productive viral "
            "propagation."
        ),
        definition_source="DOI:10.1038/s41564-024-01719-5",
        parent_traits=("METPO:1000059",),
        synonyms=(
            ("Lon-mediated antiphage defense", "RELATED_SYNONYM", "DOI:10.1038/s44318-026-00740-0"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41564-024-01719-5",
                (
                    "Results also show that deletion of dap1 in PaoP5 significantly reduces "
                    "genome packaging. In this case, Dap1 directly binds to phage HNH "
                    "endonuclease, prohibiting host Lon-mediated HNH degradation and promoting "
                    "phage genome packaging."
                ),
                "Le et al. demonstrate Pseudomonas aeruginosa host Lon protease degradation of phage PaoP5 HNH endonuclease as an antiphage barrier.",
            ),
            (
                "DOI:10.1038/s44318-026-00740-0",
                (
                    "Furthermore, Dap2 also directly binds the host Lon protease to prevent "
                    "degradation of the phage-encoded HNH endonuclease."
                ),
                "Zhao et al. confirm host Lon-mediated degradation of phage HNH endonuclease as an antiphage defense countered synergistically by Dap1 and Dap2.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:287",
                "Pseudomonas aeruginosa",
                "DOI:10.1038/s41564-024-01719-5",
                (
                    "Pseudomonas aeruginosa host Lon protease degrades the phage PaoP5 HNH "
                    "endonuclease unless counteracted by phage Dap1 and Dap2."
                ),
            ),
        ),
        graph={
            "graph_id": "lon_mediated_antiviral_defense_activity",
            "title": "Host Lon proteolysis of viral proteins restricts phage propagation",
            "description": (
                "System-level sketch linking bacterial Lon-dependent proteolysis of essential "
                "phage proteins to restricted viral packaging and Lon-mediated antiviral defense."
            ),
            "scope_status": "NONMECHANISTIC",
            "scope_notes": (
                "Represents the antiviral defense role of housekeeping ATP-dependent Lon protease "
                "at the process level; taxon-paired Lon UniProt examples are deferred."
            ),
            "nodes": [
                _node(
                    "lon_proteolytic_viral_protein_degradation",
                    "Lon-mediated degradation of phage proteins",
                    "BIOLOGICAL_PROCESS",
                    "ATP-dependent proteolytic degradation of essential phage proteins by host Lon protease.",
                ),
                _node(
                    "impaired_phage_genome_packaging",
                    "impaired phage genome packaging",
                    "BIOLOGICAL_PROCESS",
                    "Reduction of phage genome packaging and viable virion production caused by degradation of phage packaging factors.",
                ),
                _node(
                    "lon_mediated_antiviral_defense_trait",
                    "Lon-mediated antiviral defense",
                    "TRAIT",
                    "Physiological antiviral defense mediated by host Lon protease degradation of viral proteins.",
                    "traitmech:000740",
                ),
            ],
            "edges": [
                _edge(
                    "lon_proteolytic_viral_protein_degradation",
                    "contributes to",
                    "RO:0002326",
                    "impaired_phage_genome_packaging",
                    "Host Lon protease degrades phage packaging proteins such as HNH endonuclease, impairing genome packaging.",
                    [
                        _ev(
                            "DOI:10.1038/s44318-026-00740-0",
                            "Deletion of dap2 in PaoP5 strongly impairs phage genome packaging due to insufficient levels of HNH.",
                            "Demonstrates that uninhibited host Lon degradation of HNH impairs phage genome packaging.",
                        )
                    ],
                ),
                _edge(
                    "impaired_phage_genome_packaging",
                    "confers",
                    "METPO:2007700",
                    "lon_mediated_antiviral_defense_trait",
                    "Proteolytic impairment of phage protein levels and genome packaging confers Lon-mediated antiviral defense.",
                    [
                        _ev(
                            "DOI:10.1038/s41564-024-01719-5",
                            "Results also show that deletion of dap1 in PaoP5 significantly reduces genome packaging. In this case, Dap1 directly binds to phage HNH endonuclease, prohibiting host Lon-mediated HNH degradation and promoting phage genome packaging.",
                            "Le et al. link host Lon-mediated HNH degradation directly to antiphage restriction.",
                        )
                    ],
                ),
            ],
        },
        discussion={
            "discussion_id": "lon-housekeeping-vs-defense-scope",
            "prompt": "Distinguish Lon antiviral proteolysis from general bacterial protein quality control.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Lon is a conserved housekeeping protease present across bacteria. This physiology "
                "trait specifically captures its antiviral defense function against phage proteins "
                "(corresponding to EVADES target 'Lon-mediated antiviral defence'), rather than "
                "mere genomic presence of the lon gene."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="Host proteolytic defense corresponding to EVADES target 'Lon-mediated antiviral defence'.",
    ),
    TraitSpec(
        identifier="traitmech:000741",
        proposed_metpo_id="METPO:1068905",
        proposed_parent_metpo_id="METPO:1000059",
        slug="recbcd_mediated_phage_defense",
        category="PHYSIOLOGY",
        label="RecBCD-mediated phage defense",
        definition=(
            "A physiological phenotype in which the bacterial RecBCD helicase-nuclease complex "
            "acts as an antiviral defense hub by resecting and degrading linear double-stranded "
            "bacteriophage DNA that lacks host Chi protection, thereby restricting phage "
            "infection."
        ),
        definition_source="DOI:10.7554/eLife.83409",
        parent_traits=("METPO:1000059",),
        synonyms=(
            ("RecBCD antiphage defense", "RELATED_SYNONYM", "DOI:10.7554/eLife.83409"),
        ),
        evidence=(
            (
                "DOI:10.7554/eLife.83409",
                (
                    "Following infection of bacterial cells, bacteriophage modulate "
                    "double-stranded DNA break repair pathways to protect themselves from host "
                    "immunity systems and prioritise their own recombinases."
                ),
                "Wilkinson et al. characterize RecBCD as a bacterial immunity hub targeted by diverse phage inhibitors.",
            ),
            (
                "DOI:10.1073/pnas.70.8.2215",
                (
                    "Previous experiments have indicated that the gam gene of bacteriophage "
                    "lambda is responsible for an inhibition of the RecBC DNase-an enzyme that "
                    "is essential for the major host pathway of genetic recombination."
                ),
                "Sakaki et al. establish host RecBC(D) DNase activity as a barrier targeted by bacteriophage lambda Gam.",
            ),
            (
                "DOI:10.1006/jmbi.1999.3486",
                (
                    "Productive growth of phage P22 in wild-type Salmonella typhimurium "
                    "correlates with the presence of Abc2, but is independent of the absolute "
                    "level of ATP-dependent nuclease activity, suggesting a qualitative change "
                    "in the nature of Abc2-modified RecBCD nuclease activity relative to the "
                    "native enzyme."
                ),
                "Murphy demonstrates that productive Salmonella phage P22 growth requires countering host RecBCD.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:562",
                "Escherichia coli",
                "DOI:10.7554/eLife.83409",
                (
                    "Escherichia coli RecBCD serves as the canonical bacterial DNA-resection "
                    "immunity hub targeted by phages lambda, T7, and T4."
                ),
            ),
            (
                "NCBITaxon:28901",
                "Salmonella enterica",
                "DOI:10.1006/jmbi.1999.3486",
                (
                    "Wild-type Salmonella enterica serovar Typhimurium RecBCD restricts phage "
                    "P22 lacking Abc2."
                ),
            ),
        ),
        graph={
            "graph_id": "recbcd_mediated_phage_defense_activity",
            "title": "RecBCD exonuclease resection of viral DNA mediates phage defense",
            "description": (
                "System-level sketch linking bacterial RecBCD DNA break resection of linear "
                "phage DNA to RecBCD-mediated phage defense."
            ),
            "scope_status": "NONMECHANISTIC",
            "scope_notes": (
                "Captures the antiviral immunity role of the RecBCD complex without enumerating "
                "subunits or Chi-site kinetics; distinct from core homologous recombination."
            ),
            "nodes": [
                _node(
                    "recbcd_viral_dna_resection",
                    "RecBCD resection of invading linear phage DNA",
                    "BIOLOGICAL_PROCESS",
                    "Processive helicase-exonuclease degradation of linear double-stranded viral DNA ends by host RecBCD.",
                ),
                _node(
                    "recbcd_mediated_phage_defense_trait",
                    "RecBCD-mediated phage defense",
                    "TRAIT",
                    "Physiological antiviral defense mediated by bacterial RecBCD degradation of invading phage DNA.",
                    "traitmech:000741",
                ),
            ],
            "edges": [
                _edge(
                    "recbcd_viral_dna_resection",
                    "confers",
                    "METPO:2007700",
                    "recbcd_mediated_phage_defense_trait",
                    "RecBCD degradation of invading linear phage DNA confers RecBCD-mediated phage defense.",
                    [
                        _ev(
                            "DOI:10.7554/eLife.83409",
                            "Following infection of bacterial cells, bacteriophage modulate double-stranded DNA break repair pathways to protect themselves from host immunity systems and prioritise their own recombinases. Here, we present biochemical and structural analysis of two phage proteins, gp5.9 and Abc2, which target the DNA break resection complex RecBCD.",
                            "Wilkinson et al. frame the DNA break resection complex RecBCD as an antiviral immunity hub.",
                        )
                    ],
                ),
            ],
        },
        discussion={
            "discussion_id": "recbcd-repair-vs-immunity-scope",
            "prompt": "Separate RecBCD antiviral defense from housekeeping double-strand break repair.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "RecBCD performs essential chromosomal double-strand break repair and homologous "
                "recombination in addition to restricting linear phage DNA and feeding spacers "
                "to CRISPR-Cas. This physiology trait captures its phage-defense role matching "
                "EVADES target 'RecBCD'."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="Host DNA-resection defense corresponding to EVADES target 'RecBCD'.",
    ),
    # =========================================================================
    # Group B: Umbrella anti-defense system (1 trait)
    # =========================================================================
    TraitSpec(
        identifier="traitmech:000742",
        proposed_metpo_id="METPO:1068906",
        proposed_parent_metpo_id="METPO:1000188",
        slug="anti_defense_system",
        category="GENOMICS",
        label="anti-defense system",
        definition=(
            "A genomics trait describing possession by a bacteriophage, archaeal virus, or "
            "prokaryotic mobile genetic element (such as a prophage, plasmid, or integrative "
            "conjugative element) of one or more genome-encoded systems that inhibit, evade, "
            "bypass, or neutralize prokaryotic antiviral defense systems."
        ),
        definition_source=EVADES_DOI,
        parent_traits=("METPO:1000188",),
        synonyms=(
            ("anti-defence system", "EXACT_SYNONYM", EVADES_MOA_DOI),
            ("counter-defense system", "RELATED_SYNONYM", "DOI:10.1016/j.chom.2025.06.010"),
            ("anti-prokaryotic immune system", "RELATED_SYNONYM", DBAPIS_DOI),
        ),
        evidence=(
            (
                EVADES_DOI,
                (
                    "The ongoing arms race between bacteriophages and their bacterial hosts has "
                    "driven the evolution of diverse anti-defense proteins (ADPs) that counteract "
                    "host immune systems."
                ),
                "Murtazalieva et al. (EVADES) systematically catalog 266 non-redundant ADPs across 247 anti-defense systems targeting 45 bacterial defense families.",
            ),
            (
                ADF_DOI,
                (
                    "The co-evolution of prokaryotes, phages and mobile genetic elements (MGEs) "
                    "has driven the diversification of defense and anti-defense systems alike."
                ),
                "Tesson et al. (AntiDefenseFinder) establish anti-defense systems across prokaryotes, phages, and MGEs, with 89% localizing in MGEs.",
            ),
            (
                DBAPIS_DOI,
                (
                    "Anti-prokaryotic immune system (APIS) proteins, typically encoded by phages, "
                    "prophages, and plasmids, inhibit prokaryotic immune systems (e.g. "
                    "restriction modification, toxin-antitoxin, CRISPR-Cas)."
                ),
                "Yan et al. (dbAPIS) document phage, prophage, and plasmid carriage of anti-prokaryotic immune systems.",
            ),
            (
                EVADES_MOA_DOI,
                (
                    "Bacteriophages and bacteria are engaged in a perpetual molecular arms race, "
                    "in which phage anti-defence proteins (ADPs) enable phages to evade bacterial "
                    "immune systems."
                ),
                "Companion EVADES mechanistic study surveying ADP modes of action and host defense evasion.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2681598",
                "Escherichia phage T4",
                ADF_DOI,
                (
                    "Tesson et al. note that anti-defense genes co-localize in anti-defense "
                    "islands in Escherichia coli phage T4."
                ),
            ),
            (
                "NCBITaxon:2681611",
                "Escherichia phage Lambda",
                ADF_DOI,
                (
                    "Tesson et al. note anti-defense island co-localization in Escherichia coli "
                    "phage Lambda."
                ),
            ),
        ),
        graph={
            "graph_id": "anti_defense_system_hierarchy",
            "title": "Anti-defense systems counteract prokaryotic antiviral defense systems",
            "description": (
                "Umbrella ontology sketch linking prokaryotic phage defense selection pressure "
                "to anti-defense system possession, defense inhibition, and major child classes."
            ),
            "scope_status": "NONMECHANISTIC",
            "scope_notes": (
                "Umbrella genomics trait grouping phage, archaeal-virus, and prokaryotic-MGE "
                "anti-defense systems across diverse mechanisms (direct binding, signal "
                "depletion/sequestration, DNA modification, PTM, metabolite/tRNA restoration); "
                "no single molecular mechanism is shared by all members."
            ),
            "nodes": [
                _node(
                    "phage_defense_system_trait",
                    "phage defense system",
                    "TRAIT",
                    "Possession of one or more genome-encoded immune systems that inhibit bacteriophage infection.",
                    "traitmech:000209",
                ),
                _node(
                    "anti_defense_system_trait",
                    "anti-defense system",
                    "TRAIT",
                    (
                        "Possession by a phage, archaeal virus, or mobile genetic element of one "
                        "or more systems that counteract prokaryotic antiviral defenses."
                    ),
                    "traitmech:000742",
                ),
                _node(
                    "anti_crispr_system_trait",
                    "anti-CRISPR system",
                    "TRAIT",
                    "Possession of a genome-encoded anti-CRISPR system inhibiting CRISPR-Cas immunity.",
                    "traitmech:000751",
                ),
                _node(
                    "anti_restriction_modification_system_trait",
                    "anti-restriction-modification system",
                    "TRAIT",
                    "Possession of a genome-encoded system countering host restriction-modification defenses.",
                    "traitmech:000752",
                ),
            ],
            "edges": [
                _edge(
                    "phage_defense_system_trait",
                    "selects for",
                    "METPO:2007401",
                    "anti_defense_system_trait",
                    "Prokaryotic antiviral defense systems drive evolutionary selection for viral and MGE anti-defense systems.",
                    [
                        _ev(
                            ADF_DOI,
                            "The co-evolution of prokaryotes, phages and mobile genetic elements (MGEs) has driven the diversification of defense and anti-defense systems alike.",
                            "Tesson et al. establish co-evolutionary selection linking defense and anti-defense diversification.",
                        )
                    ],
                ),
                _edge(
                    "anti_defense_system_trait",
                    "inhibits",
                    "RO:0002212",
                    "phage_defense_system_trait",
                    "Anti-defense systems inhibit, evade, or bypass prokaryotic antiviral defense systems.",
                    [
                        _ev(
                            EVADES_DOI,
                            "The ongoing arms race between bacteriophages and their bacterial hosts has driven the evolution of diverse anti-defense proteins (ADPs) that counteract host immune systems.",
                            "EVADES defines anti-defense systems by their counteraction of bacterial host immune systems.",
                        )
                    ],
                ),
                _edge(
                    "anti_crispr_system_trait",
                    "is a",
                    "rdfs:subClassOf",
                    "anti_defense_system_trait",
                    "Anti-CRISPR system possession is a canonical anti-defense system class.",
                    [
                        _ev(
                            DBAPIS_DOI,
                            "Anti-prokaryotic immune system (APIS) proteins, typically encoded by phages, prophages, and plasmids, inhibit prokaryotic immune systems (e.g. restriction modification, toxin-antitoxin, CRISPR-Cas).",
                            "dbAPIS enumerates CRISPR-Cas inhibitors among anti-prokaryotic immune systems.",
                        )
                    ],
                ),
                _edge(
                    "anti_restriction_modification_system_trait",
                    "is a",
                    "rdfs:subClassOf",
                    "anti_defense_system_trait",
                    "Anti-restriction-modification system possession is a canonical anti-defense system class.",
                    [
                        _ev(
                            DBAPIS_DOI,
                            "Anti-prokaryotic immune system (APIS) proteins, typically encoded by phages, prophages, and plasmids, inhibit prokaryotic immune systems (e.g. restriction modification, toxin-antitoxin, CRISPR-Cas).",
                            "dbAPIS explicitly enumerates restriction-modification inhibitors among anti-prokaryotic immune systems.",
                        )
                    ],
                ),
            ],
        },
        discussion={
            "discussion_id": "anti-defense-system-axis-and-deferrals",
            "prompt": "Maintain non-disjoint strategy vs target-family axes and review deferred EVADES entries.",
            "kind": "CURATION_TODO",
            "status": "OPEN",
            "rationale": (
                "Children of anti-defense system span two complementary, non-disjoint axes: "
                "mechanistic strategy classes (traitmech:000743-000750) and target-family classes "
                "(traitmech:000751-000767); one phage locus can simultaneously instantiate both "
                "(for example, T4 Pnk+Rnl1 is an anti-PrrC tRNA repair system; JSS1_004 is both "
                "a post-translational inactivation and broad-spectrum anti-defense system). "
                "Single-study, preprint-only, paywalled-only, and uncharacterized unknown-MoA "
                "EVADES entries "
                "(anti-Gasdermin, anti-Zorya, anti-Hachiman, anti-Dnd, anti-Avs, anti-Druantia, "
                "TerI/anti-TerI, DRT, Septu, AbiH, AbiU, NLR/bNACHT, Tmn, hhe, Sir2+HerA, Ugi, "
                "and Gnarl1-3) are deliberately deferred in reports/evades_2026_reconciliation.md "
                "pending >=2 independent peer-reviewed sources."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        priority="HIGH",
        observation="Top-level microbiology umbrella trait for viral and MGE anti-defense systems (EVADES #2109).",
    ),
    # =========================================================================
    # Group B1: 8 Mechanistic-strategy and multicomponent anti-defense classes
    # =========================================================================
    TraitSpec(
        identifier="traitmech:000743",
        proposed_metpo_id="METPO:1068907",
        proposed_parent_metpo_id="METPO:1068906",
        slug="phage_dna_modification_anti_defense",
        category="GENOMICS",
        label="phage DNA modification anti-defense",
        definition=(
            "An anti-defense system in which a bacteriophage or archaeal virus encodes enzymes "
            "that covalently modify bases in its own genomic DNA—such as glucosylated "
            "5-hydroxymethylcytosine or 2'-deoxy-7-deazaguanine derivatives—to evade cleavage "
            "by host restriction-modification and other nucleic-acid-targeting defenses."
        ),
        definition_source="DOI:10.1038/s41467-019-13384-y",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("viral DNA hypermodification anti-defense", "RELATED_SYNONYM", "DOI:10.1038/s41467-019-13384-y"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41467-019-13384-y",
                (
                    "Genetic studies with the Escherichia phage CAjan show that DpdA is essential "
                    "to insert the 7-deazaguanine base in phage genomic DNA and that "
                    "2'-deoxy-7-deazaguanine modifications protect phage DNA from host "
                    "restriction enzymes."
                ),
                "Hutinet et al. demonstrate multicomponent 7-deazaguanine DNA modification protecting phage DNA across 180 phages/archaeal viruses.",
            ),
            (
                "DOI:10.1002/j.1460-2075.1994.tb06646.x",
                (
                    "Bacteriophage T4 beta-glucosyltransferase (EC 2.4.1.27) catalyses the "
                    "transfer of glucose from uridine diphosphoglucose to hydroxymethyl groups of "
                    "modified cytosine bases in T4 duplex DNA forming beta-glycosidic linkages. "
                    "The enzyme forms part of a phage DNA protection system."
                ),
                "Vrielink et al. characterize T4 beta-glucosyltransferase in T4 glucosylated hmC DNA protection.",
            ),
            (
                "DOI:10.1093/emboj/18.5.1104",
                (
                    "Bacteriophage T4 deoxycytidylate hydroxymethylase (EC 2.1.2.8), a homodimer "
                    "of 246-residue subunits, catalyzes hydroxymethylation of the cytosine base "
                    "in deoxycytidylate (dCMP) to produce 5-hydroxymethyl-dCMP. It forms part of "
                    "a phage DNA protection system and appears to function in vivo as a component "
                    "of a multienzyme complex called deoxyribonucleoside triphosphate (dNTP) "
                    "synthetase."
                ),
                "Song et al. link T4 dCMP hydroxymethylase to the multicomponent T4 DNA protection pathway.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:1610828",
                "Escherichia phage CAjan",
                "DOI:10.1038/s41467-019-13384-y",
                (
                    "Escherichia phage CAjan uses DpdA-dependent 2'-deoxy-7-deazaguanine DNA "
                    "modification to resist host restriction enzymes."
                ),
            ),
            (
                "NCBITaxon:2681598",
                "Escherichia phage T4",
                "DOI:10.1002/j.1460-2075.1994.tb06646.x",
                (
                    "Escherichia phage T4 incorporates and glucosylates 5-hydroxymethylcytosine "
                    "to protect its genomic DNA from host restriction."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="phage_dna_modification_anti_defense",
            label="phage DNA modification anti-defense",
            identifier="traitmech:000743",
            title="Covalent phage DNA modification shields viral genomes from host restriction",
            description=(
                "System-level sketch linking phage DNA-modification operons to covalent viral "
                "DNA base modification, evasion of restriction-modification defenses, and the "
                "phage DNA modification anti-defense trait."
            ),
            scope_notes=(
                "Covers multicomponent covalent DNA-modification anti-defense pathways (such as "
                "T4 hmC glucosylation and 7-deazaguanine synthesis/insertion, matching EVADES "
                "MoA category 'modifies phage molecules to avoid recognition')."
            ),
            locus_label="phage DNA modification gene cluster",
            locus_desc="Phage or archaeal-virus operon encoding DNA base-modifying enzymes (e.g., hmC/glucosylation or 7-deazaguanine pathway).",
            process_id="covalent_phage_dna_base_modification",
            process_label="covalent modification of phage genomic DNA bases",
            process_desc="Enzymatic synthesis and incorporation or glucosylation of non-canonical bases in phage genomic DNA.",
            target_node=_node(
                "restriction_modification_system",
                "restriction-modification system",
                "TRAIT",
                "Paired methyltransferase and restriction-endonuclease system for self/non-self DNA discrimination.",
                "traitmech:000095",
            ),
            ev_locus_to_process=(
                "DOI:10.1093/emboj/18.5.1104",
                "Bacteriophage T4 deoxycytidylate hydroxymethylase (EC 2.1.2.8), a homodimer of 246-residue subunits, catalyzes hydroxymethylation of the cytosine base in deoxycytidylate (dCMP) to produce 5-hydroxymethyl-dCMP.",
                "Song et al. document enzymatic synthesis of modified cytosine precursors in phage T4.",
            ),
            ev_process_to_target=(
                "DOI:10.1038/s41467-019-13384-y",
                "Genetic studies with the Escherichia phage CAjan show that DpdA is essential to insert the 7-deazaguanine base in phage genomic DNA and that 2'-deoxy-7-deazaguanine modifications protect phage DNA from host restriction enzymes.",
                "Hutinet et al. show covalent 7-deazaguanine DNA modification prevents cleavage by host restriction enzymes.",
            ),
            ev_process_to_trait=(
                "DOI:10.1002/j.1460-2075.1994.tb06646.x",
                "Bacteriophage T4 beta-glucosyltransferase (EC 2.4.1.27) catalyses the transfer of glucose from uridine diphosphoglucose to hydroxymethyl groups of modified cytosine bases in T4 duplex DNA forming beta-glycosidic linkages. The enzyme forms part of a phage DNA protection system.",
                "Vrielink et al. link enzymatic phage DNA glucosylation to the phage DNA protection trait.",
            ),
            ev_isa=(
                "DOI:10.1038/s41467-019-13384-y",
                "Genome modifications are central components of the continuous arms race between viruses and their hosts. The archaeosine base (G+), which was thought to be found only in archaeal tRNAs, was recently detected in genomic DNA of Enterobacteria phage 9g and was proposed to protect phage DNA from a wide variety of restriction enzymes.",
                "Hutinet et al. classify phage genomic DNA modification as a core viral anti-defense strategy against host restriction.",
            ),
            target_predicate="prevents",
        ),
        discussion={
            "discussion_id": "dna-modification-vs-type-iv-counter-adaptation",
            "prompt": "Track host modification-dependent Type IV restriction systems that counter modified phage DNA.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Phage DNA modifications (glucosylated hmC, 7-deazaguanine, Mom carbamoylmethylation) "
                "evade classical Types I-III RM systems but can themselves become targets of "
                "modification-dependent Type IV restriction systems (such as GmrSD or McrBC), "
                "selecting for secondary inhibitors like T4 IPI*."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES MoA category: modifies phage molecules to avoid recognition (15 ADPs, incl. T4 hmC/bgt and 7-deazaguanine clusters).",
    ),
    TraitSpec(
        identifier="traitmech:000744",
        proposed_metpo_id="METPO:1068908",
        proposed_parent_metpo_id="METPO:1068906",
        slug="host_defense_signaling_depletion_or_sequestration_anti_defense",
        category="GENOMICS",
        label="host-defense signaling-molecule depletion or sequestration anti-defense",
        definition=(
            "An anti-defense system in which a phage or mobile genetic element encodes enzymes "
            "that hydrolyze or deplete—or sponge proteins that bind and sequester—bacterial "
            "immune second messengers or essential defense cofactors (such as cyclic "
            "oligonucleotides, gcADPR, or S-adenosylmethionine) to block activation of "
            "downstream antiviral effectors."
        ),
        definition_source="DOI:10.1038/s41586-022-04716-y",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("immune-signal sponge or nuclease anti-defense", "RELATED_SYNONYM", REV2026_DOI),
        ),
        evidence=(
            (
                "DOI:10.1038/s41586-022-04716-y",
                (
                    "Active Acb1 and Apyc1 enzymes are conserved in phylogenetically diverse "
                    "phages, demonstrating that cleavage of host cyclic nucleotide signals is a "
                    "key strategy of immune evasion in phage biology."
                ),
                "Hobbs et al. establish enzymatic degradation of host cyclic nucleotide immune signals across diverse phages.",
            ),
            (
                "DOI:10.1038/s41586-022-05375-9",
                (
                    "We found that Tad1 proteins are 'sponges' that bind and sequester the immune "
                    "signalling molecule produced by TIR-domain proteins, thus decoupling phage "
                    "sensing from immune effector activation and rendering Thoeris inactive."
                ),
                "Leavitt et al. establish non-catalytic sponge sequestration of bacterial immune second messengers.",
            ),
            (
                "DOI:10.1016/j.celrep.2023.112972",
                (
                    "The anti-BREX activity of T3 SAMase is mediated not just by enzymatic "
                    "degradation of SAM but also by direct inhibition of MetK, the host SAM "
                    "synthase."
                ),
                "Andriianov et al. demonstrate cofactor depletion (SAM cleavage and MetK inhibition) neutralizing BREX and Type I RM.",
            ),
            (
                REV2026_DOI,
                (
                    "Phage sponge proteins were also described inactivating the CBASS and Pycsar "
                    "APS. Still other phages use phosphodiesterases that cleave cyclic nucleotide "
                    "signals to inactivate APS."
                ),
                "2026 review summarizing phage signal-sequestering sponges and signal-degrading phosphodiesterases.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2681598",
                "Escherichia phage T4",
                "DOI:10.1038/s41586-022-04716-y",
                (
                    "Escherichia phage T4 encodes Acb1, which enzymatically hydrolyzes cyclic "
                    "oligonucleotide signals of CBASS."
                ),
            ),
            (
                "NCBITaxon:2045370",
                "Bacillus phage SBSphiJ",
                "DOI:10.1038/s41586-022-04716-y",
                (
                    "Bacillus phage SBSphiJ encodes the cyclic-pyrimidine phosphodiesterase "
                    "Apyc1 countering Pycsar."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="host_defense_signaling_depletion_or_sequestration_anti_defense",
            label="host-defense signaling-molecule depletion or sequestration anti-defense",
            identifier="traitmech:000744",
            title="Viral cleavage or sequestration of host immune signals blocks effector activation",
            description=(
                "System-level sketch linking phage signal-depleting or sponge loci to depletion "
                "or sequestration of host immune second messengers and cofactors."
            ),
            scope_notes=(
                "Captures EVADES MoA category 'degrades or sequesters molecules utilised by host "
                "defence systems' across cyclic nucleotides (CBASS, Pycsar, Type III CRISPR), "
                "gcADPR (Thoeris), (p)ppGpp alarmones, and SAM (BREX/RM)."
            ),
            locus_label="signal-depleting or sponge anti-defense locus",
            locus_desc="Phage or MGE locus encoding a signal-cleaving enzyme or high-affinity immune-signal sponge protein.",
            process_id="host_immune_signal_depletion_or_sequestration",
            process_label="depletion or sequestration of host immune signaling molecules or cofactors",
            process_desc="Enzymatic degradation or non-catalytic sequestration of bacterial immune messengers or defense cofactors.",
            target_node=_node(
                "phage_defense_system_trait",
                "phage defense system",
                "TRAIT",
                "Possession of one or more genome-encoded immune systems that inhibit bacteriophage infection.",
                "traitmech:000209",
            ),
            ev_locus_to_process=(
                "DOI:10.1038/s41586-022-04716-y",
                "Here we show that phages encode anti-CBASS (Acb) and anti-Pycsar (Apyc) proteins that counteract defence by specifically degrading cyclic nucleotide signals that activate host immunity.",
                "Hobbs et al. link Acb/Apyc genes to degradation of host cyclic nucleotide signals.",
            ),
            ev_process_to_target=(
                "DOI:10.1038/s41586-022-05375-9",
                "We found that Tad1 proteins are 'sponges' that bind and sequester the immune signalling molecule produced by TIR-domain proteins, thus decoupling phage sensing from immune effector activation and rendering Thoeris inactive.",
                "Leavitt et al. show signal sequestration decouples phage sensing from bacterial defense effector activation.",
            ),
            ev_process_to_trait=(
                REV2026_DOI,
                "Phage sponge proteins were also described inactivating the CBASS and Pycsar APS.",
                "2026 review confirms sponge sequestration as a conserved phage anti-defense strategy.",
            ),
            ev_isa=(
                "DOI:10.1038/s41586-022-04716-y",
                "Active Acb1 and Apyc1 enzymes are conserved in phylogenetically diverse phages, demonstrating that cleavage of host cyclic nucleotide signals is a key strategy of immune evasion in phage biology.",
                "Hobbs et al. establish depletion/sequestration of host immune signaling molecules as a core phage anti-defense strategy.",
            ),
        ),
        discussion={
            "discussion_id": "signal-depletion-vs-sponge-subtypes",
            "prompt": "Evaluate splitting enzymatic signal degradation from non-catalytic sponge sequestration.",
            "kind": "CURATION_TODO",
            "status": "OPEN",
            "rationale": (
                "EVADES groups enzymatic degradation (e.g., Acb1, Apyc1, AcrIII-1, Atd1, SAMase) "
                "and stoichiometric sponge sequestration (e.g., Acb2, Tad1, Tad2) into one MoA "
                "category (n=17 ADPs). Splitting into enzymatic vs sponge subclasses can be "
                "considered once protein-level examples are expanded."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES MoA category: degrades or sequesters molecules utilised by host defence systems (17 ADPs).",
    ),
    TraitSpec(
        identifier="traitmech:000745",
        proposed_metpo_id="METPO:1068909",
        proposed_parent_metpo_id="METPO:1068906",
        slug="host_defense_post_translational_inactivation_anti_defense",
        category="GENOMICS",
        label="host-defense post-translational inactivation anti-defense",
        definition=(
            "An anti-defense system in which a phage or mobile genetic element encodes an enzyme "
            "that covalently attaches a post-translational modification—such as phosphorylation, "
            "ADP-ribosylation, or acetylation—to host bacterial defense proteins to inactivate "
            "antiviral immunity."
        ),
        definition_source="DOI:10.1038/s41564-024-01851-2",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("covalent modification anti-defense", "RELATED_SYNONYM", "DOI:10.1038/s41586-026-10934-5"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41564-024-01851-2",
                (
                    "Using quantitative proteomic and phosphoproteomic analyses, we show that "
                    "the protein JSS1_004 employs N-terminal Ser/Thr/Tyr protein kinase activity "
                    "to catalyse the multisite phosphorylation of host DndFGH."
                ),
                "Jiang et al. demonstrate phage-encoded protein kinase JSS1_004 disarming Dnd and multiple other defenses via phosphorylation.",
            ),
            (
                "DOI:10.1038/s41586-026-10934-5",
                (
                    "Here we identify a mechanism by which the T7 bacteriophage broadly "
                    "counteracts bacterial defences using protein phosphorylation."
                ),
                "Bartolec et al. establish hyperpromiscuous phage T7 kinase (T7K) phosphorylation deactivating DNA-targeting and DNA-containing defenses.",
            ),
            (
                "DOI:10.1016/j.molcel.2020.09.015",
                (
                    "Our structural and biochemical studies demonstrate that AcrIF11 functions as "
                    "a novel mono-ADP-ribosyltransferase (mART) to modify N250 of the Cas8f "
                    "subunit, a residue required for recognition of the protospacer-adjacent "
                    "motif, within the crRNA-guided surveillance (Csy) complex from Pseudomonas "
                    "aeruginosa."
                ),
                "Niu et al. demonstrate covalent ADP-ribosylation of CRISPR-Cas8f by AcrIF11.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2972748",
                "Salmonella phage JSS1",
                "DOI:10.1038/s41564-024-01851-2",
                (
                    "Salmonella phage JSS1 encodes the Ser/Thr/Tyr kinase JSS1_004 that "
                    "phosphorylates host DndFGH and other defense systems."
                ),
            ),
            (
                "NCBITaxon:10760",
                "Escherichia phage T7",
                "DOI:10.1038/s41586-026-10934-5",
                (
                    "Escherichia phage T7 encodes the hyperpromiscuous kinase T7K that broadly "
                    "disarms bacterial defenses via phosphorylation."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="host_defense_post_translational_inactivation_anti_defense",
            label="host-defense post-translational inactivation anti-defense",
            identifier="traitmech:000745",
            title="Phage-encoded modifying enzymes covalently inactivate host defense proteins",
            description=(
                "System-level sketch linking phage PTM-enzyme loci to covalent post-translational "
                "modification and deactivation of bacterial defense proteins."
            ),
            scope_notes=(
                "Matches EVADES MoA category 'adds a post-translational modification and "
                "deactivates bacterial defence' across kinases (T7K, JSS1_004), "
                "ADP-ribosyltransferases (AcrIF11, T4 Alt), and acetyltransferases (AcrVA5)."
            ),
            locus_label="defense-modifying PTM anti-defense locus",
            locus_desc="Phage gene encoding a kinase, ADP-ribosyltransferase, acetyltransferase, or other covalent protein-modifying enzyme.",
            process_id="covalent_ptm_inactivation_of_host_defenses",
            process_label="covalent post-translational modification of host defense proteins",
            process_desc="Enzymatic addition of phosphate, ADP-ribose, acetyl, or related groups to host defense subunits.",
            target_node=_node(
                "phage_defense_system_trait",
                "phage defense system",
                "TRAIT",
                "Possession of one or more genome-encoded immune systems that inhibit bacteriophage infection.",
                "traitmech:000209",
            ),
            ev_locus_to_process=(
                "DOI:10.1038/s41586-026-10934-5",
                "Stoichiometry analysis of phosphorylation sites revealed strong bias in T7K activity towards nucleic-acid-binding substrates mediated by its C-terminal DNA-binding domain. This highly stoichiometric phosphorylation enables the deactivation of DNA-targeting or DNA-containing bacterial defence systems.",
                "Bartolec et al. show phage T7 kinase phosphorylation directly deactivates bacterial defense systems.",
            ),
            ev_process_to_target=(
                "DOI:10.1016/j.molcel.2020.09.015",
                "The AcrIF11-mediated ADP-ribosylation of the Csy complex results in complete loss of its double-stranded DNA (dsDNA) binding activity.",
                "Niu et al. show enzymatic ADP-ribosylation abolishes CRISPR-Cas surveillance activity.",
            ),
            ev_process_to_trait=(
                "DOI:10.1038/s41564-024-01851-2",
                "Given that JSS1_004 and its homologues are widespread in phylogenetically diverse phages, we suggest that this strategy constitutes a family of immune evasion proteins that increases the chances of phage proliferation even when a host deploys multiple defence systems.",
                "Jiang et al. establish covalent phosphorylation as a widespread phage immune evasion strategy.",
            ),
            ev_isa=(
                "DOI:10.1038/s41586-026-10934-5",
                "Here we identify a mechanism by which the T7 bacteriophage broadly counteracts bacterial defences using protein phosphorylation.",
                "Bartolec et al. classify covalent post-translational inactivation of host defense proteins as a phage anti-defense mechanism.",
            ),
        ),
        discussion={
            "discussion_id": "ptm-anti-defense-chemistry-subclasses",
            "prompt": "Document distinct covalent chemistries (phosphorylation, ADP-ribosylation, acetylation) within this strategy.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "EVADES groups 6 characterized PTM anti-defense proteins spanning distinct "
                "enzymatic chemistries (Ser/Thr/Tyr phosphorylation, mono-ADP-ribosylation, and "
                "acetylation). Subclassing by modification chemistry can follow if additional "
                "multi-source enzymatic families accumulate."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES MoA category: adds a post-translational modification and deactivates bacterial defence (6 ADPs).",
    ),
    TraitSpec(
        identifier="traitmech:000746",
        proposed_metpo_id="METPO:1068910",
        proposed_parent_metpo_id="METPO:1068906",
        slug="co_injected_dna_shielding_anti_defense",
        category="GENOMICS",
        label="co-injected DNA-shielding anti-defense",
        definition=(
            "An anti-defense system in which a bacteriophage packages effector proteins inside "
            "its virion capsid and co-injects them into the host cell together with the viral "
            "genome upon infection so that they act immediately—prior to phage gene expression—"
            "to shield viral DNA from host restriction endonucleases or exonucleases."
        ),
        definition_source="DOI:10.1016/0042-6822(87)90324-2",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("virion-packaged antirestriction system", "RELATED_SYNONYM", "DOI:10.1111/mmi.13705"),
        ),
        evidence=(
            (
                "DOI:10.1016/0042-6822(87)90324-2",
                (
                    "The darA and darB gene products are found in the phage head and protect any "
                    "DNA packaged into a phage head, including transduced chromosomal markers, "
                    "from restriction. The proteins must, therefore, be injected into recipient "
                    "cells along with the DNA."
                ),
                "Iida et al. established phage P1 DarA and DarB as capsid-packaged, cis-acting co-injected antirestriction proteins.",
            ),
            (
                "DOI:10.1111/mmi.13705",
                (
                    "The temperate phage P1 packages several proteins into the virion that "
                    "protect the phage DNA from host restriction."
                ),
                "Piya et al. resolved the six-component P1 Dar antirestriction system (DarA, DarB, DdrA, DdrB, Hdf, Ulx) packaged during capsid morphogenesis.",
            ),
            (
                "DOI:10.1016/j.jmb.2007.10.064",
                (
                    "Phage T4 protects its DNA from the two-gene-encoded gmrS/gmrD "
                    "(glucose-modified hydroxymethylcytosine restriction endonuclease) CT of "
                    "pathogenic Escherichia coli, CT596, by injecting several hundred copies of "
                    "the 76-amino-acid-residue nuclease inhibitor, IPI*, into the infected host."
                ),
                "Rifat et al. demonstrate virion co-injection of T4 IPI* through the portal and tail tube to protect incoming T4 DNA.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2886926",
                "Escherichia phage P1",
                "DOI:10.1111/mmi.13705",
                (
                    "Escherichia phage P1 packages the multicomponent DarA/DarB/DdrA/DdrB/Hdf/Ulx "
                    "antirestriction proteins into its virion."
                ),
            ),
            (
                "NCBITaxon:2681598",
                "Escherichia phage T4",
                "DOI:10.1016/j.jmb.2007.10.064",
                (
                    "Escherichia phage T4 co-injects virion-packaged IPI* copies with its genome "
                    "to protect glucosylated hmC DNA against GmrSD."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="co_injected_dna_shielding_anti_defense",
            label="co-injected DNA-shielding anti-defense",
            identifier="traitmech:000746",
            title="Virion-packaged co-injected proteins protect incoming phage DNA from restriction",
            description=(
                "System-level sketch linking capsid-packaged antirestriction loci to virion "
                "co-injection of DNA-protective effectors and immediate protection against host "
                "restriction."
            ),
            scope_notes=(
                "Captures co-injected virion-packaged anti-defense systems (e.g., the 6-protein "
                "phage P1 Dar system and T4 IPI*), reflecting EVADES multicomponent P1 Dar and "
                "target-protection mechanisms."
            ),
            locus_label="virion-packaged DNA-shielding anti-defense locus",
            locus_desc="Phage genes encoding capsid-incorporated proteins co-injected with viral DNA upon infection.",
            process_id="virion_coinjected_dna_protection",
            process_label="co-injection of virion-packaged DNA-protective proteins",
            process_desc="Delivery of capsid-packaged phage proteins alongside viral DNA to block immediate host restriction prior to viral transcription.",
            target_node=_node(
                "restriction_modification_system",
                "restriction-modification system",
                "TRAIT",
                "Paired methyltransferase and restriction-endonuclease system for self/non-self DNA discrimination.",
                "traitmech:000095",
            ),
            ev_locus_to_process=(
                "DOI:10.1111/mmi.13705",
                "The P1 antirestriction system is more complex than previously realized and is comprised of multiple proteins including DdrA, DdrB, Hdf, and Ulx in addition to DarA and DarB.",
                "Piya et al. link the six-gene P1 Dar system to virion packaging and antirestriction.",
            ),
            ev_process_to_target=(
                "DOI:10.1016/0042-6822(87)90324-2",
                "For example, upon double infection of restricting cells with dar+ and dar- P1 phages, the dar+ genomes are protected from restriction while the dar- genomes are efficiently restricted.",
                "Iida et al. demonstrate cis-acting protection of co-injected phage DNA from Type I restriction.",
            ),
            ev_process_to_trait=(
                "DOI:10.1016/j.jmb.2007.10.064",
                "Phage T4 protects its DNA from the two-gene-encoded gmrS/gmrD (glucose-modified hydroxymethylcytosine restriction endonuclease) CT of pathogenic Escherichia coli, CT596, by injecting several hundred copies of the 76-amino-acid-residue nuclease inhibitor, IPI*, into the infected host.",
                "Rifat et al. link virion co-injection of IPI* directly to immediate antirestriction immunity.",
            ),
            ev_isa=(
                "DOI:10.1111/mmi.13705",
                "The temperate phage P1 packages several proteins into the virion that protect the phage DNA from host restriction.",
                "Piya et al. classify virion-packaged co-injected proteins as a phage anti-defense strategy against host restriction.",
            ),
            target_predicate="prevents",
        ),
        discussion={
            "discussion_id": "coinjected-cis-shielding-vs-direct-inhibition",
            "prompt": "Separate cis-acting DNA shielding from co-injected direct endonuclease inhibition.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Phage P1 Dar proteins act strictly in cis by associating with packaged DNA, "
                "whereas co-injected T4 IPI* binds the host GmrSD endonuclease directly; both "
                "share the defining physiological strategy of virion packaging and pre-expression "
                "co-injection with the viral genome."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="Covers EVADES 6-component phage P1 Dar system (dara/darb/ddra/ddrb/hdf/ulx) and co-injected T4 IPI*.",
    ),
    TraitSpec(
        identifier="traitmech:000747",
        proposed_metpo_id="METPO:1068911",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_prrc_trna_repair_system",
        category="GENOMICS",
        label="anti-PrrC tRNA repair system",
        definition=(
            "An anti-defense system in which a bacteriophage encodes a two-enzyme RNA repair "
            "pathway comprising a polynucleotide kinase (Pnk) and an RNA ligase (Rnl1) that "
            "heals and rejoins host lysine tRNA cleaved in the anticodon loop by the bacterial "
            "PrrC anticodon nuclease defense system."
        ),
        definition_source="DOI:10.1002/j.1460-2075.1987.tb02532.x",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("Pnk-Rnl1 tRNA repair anti-defense", "RELATED_SYNONYM", "DOI:10.1016/j.virol.2011.03.022"),
        ),
        evidence=(
            (
                "DOI:10.1002/j.1460-2075.1987.tb02532.x",
                (
                    "Thus, the T4-induced anticodon nuclease cleaves lysine tRNA 5' to the wobble "
                    "position, yielding 2':3'-P greater than and 5'-OH termini. Polynucleotide "
                    "kinase converts them into a 3'-OH and 5' P pair joined in turn by RNA "
                    "ligase. Presumably, lysine tRNA depletion, in the absence of polynucleotide "
                    "kinase and RNA ligase mediated repair, underlies prr restriction."
                ),
                "Amitsur et al. discovered the two-enzyme T4 Pnk + RNA ligase pathway repairing PrrC-cleaved host tRNA(Lys).",
            ),
            (
                "DOI:10.1016/j.virol.2011.03.022",
                (
                    "The anticodon nuclease (ACNase) PrrC is silenced in Escherichia coli by an "
                    "associated DNA restriction-modification protein, activated by the phage "
                    "T4-encoded anti-DNA restriction factor Stp and counteracted by T4's tRNA "
                    "repair enzymes polynucleotide kinase and RNA ligase 1."
                ),
                "Klaiman et al. summarize PrrC activation by T4 Stp and counteraction by T4 Pnk and Rnl1.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2681598",
                "Escherichia phage T4",
                "DOI:10.1002/j.1460-2075.1987.tb02532.x",
                (
                    "Escherichia phage T4 encodes polynucleotide kinase (Pnk) and RNA ligase 1 "
                    "(Rnl1) to repair host lysine tRNA cleaved by E. coli PrrC."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_prrc_trna_repair_system",
            label="anti-PrrC tRNA repair system",
            identifier="traitmech:000747",
            title="Phage Pnk and RNA ligase repair PrrC-cleaved host lysine tRNA",
            description=(
                "System-level sketch linking the two-component Pnk/Rnl1 tRNA-repair module to "
                "reprocessing of PrrC-cleaved host lysine tRNA and counteraction of PrrC defense."
            ),
            scope_notes=(
                "Models the classic multicomponent Pnk + RNA ligase 1 anti-PrrC tRNA-repair "
                "system documented in EVADES (pnk + rna_ligase)."
            ),
            locus_label="phage pnk-rnl1 tRNA-repair locus",
            locus_desc="Phage genes encoding 5'-polynucleotide kinase/3'-phosphatase (Pnk) and RNA ligase 1 (Rnl1).",
            process_id="phage_cleaved_trna_end_healing_and_ligation",
            process_label="healing and ligation of PrrC-cleaved host lysine tRNA",
            process_desc="Sequential end-remodeling by polynucleotide kinase and ligation by RNA ligase to restore cleaved host tRNA(Lys).",
            target_node=_node(
                "prrc_system_trait",
                "PrrC system",
                "TRAIT",
                "Possession of a genome-encoded PrrC phage-defense system.",
                "traitmech:000364",
            ),
            ev_locus_to_process=(
                "DOI:10.1002/j.1460-2075.1987.tb02532.x",
                "Thus, the T4-induced anticodon nuclease cleaves lysine tRNA 5' to the wobble position, yielding 2':3'-P greater than and 5'-OH termini. Polynucleotide kinase converts them into a 3'-OH and 5' P pair joined in turn by RNA ligase.",
                "Amitsur et al. define the sequential two-enzyme tRNA repair reaction.",
            ),
            ev_process_to_target=(
                "DOI:10.1016/j.virol.2011.03.022",
                "The anticodon nuclease (ACNase) PrrC is silenced in Escherichia coli by an associated DNA restriction-modification protein, activated by the phage T4-encoded anti-DNA restriction factor Stp and counteracted by T4's tRNA repair enzymes polynucleotide kinase and RNA ligase 1. Hence, only tRNA repair-deficient phages succumb to PrrC's restriction.",
                "Klaiman et al. confirm that Pnk/Rnl1 tRNA repair neutralizes PrrC restriction.",
            ),
            ev_process_to_trait=(
                "DOI:10.1016/j.virol.2011.03.022",
                "The anticodon nuclease (ACNase) PrrC is silenced in Escherichia coli by an associated DNA restriction-modification protein, activated by the phage T4-encoded anti-DNA restriction factor Stp and counteracted by T4's tRNA repair enzymes polynucleotide kinase and RNA ligase 1.",
                "Klaiman et al. establish Pnk and Rnl1 as T4's anti-PrrC tRNA repair system.",
            ),
            ev_isa=(
                "DOI:10.1002/j.1460-2075.1987.tb02532.x",
                "Host tRNAs cleaved near the anticodon occur specifically in T4-infected Escherichia coli prr strains which restrict polynucleotide kinase (pnk) or RNA ligase (rli) phage mutants.",
                "Amitsur et al. classify phage Pnk/Rnl1 tRNA repair as a counter-defense mechanism against host prr restriction.",
            ),
            target_predicate="prevents",
        ),
        discussion={
            "discussion_id": "anti-prrc-repair-vs-replenishment",
            "prompt": "Keep enzymatic tRNA repair distinct from phage-encoded tRNA gene replenishment.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "PrrC-family anticodon nucleases can be countered either by enzymatic repair of "
                "cleaved host tRNA (Pnk + Rnl1, captured here) or by phage-encoded tRNA gene "
                "replenishment (traitmech:000749, e.g., T1/T7 tRNA(Lys) against PrrC170)."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES multicomponent system: pnk + rna_ligase targeting PrrC.",
    ),
    TraitSpec(
        identifier="traitmech:000748",
        proposed_metpo_id="METPO:1068912",
        proposed_parent_metpo_id="METPO:1068906",
        slug="nad_reconstitution_anti_defense_system",
        category="GENOMICS",
        label="NAD+ reconstitution anti-defense system",
        definition=(
            "An anti-defense system in which a bacteriophage encodes a multienzyme metabolic "
            "salvage pathway—such as NARP1 (ADPS and NAMAT) or NARP2 (NAMPT and NMNAT)—that "
            "resynthesizes cellular NAD+ from cleavage products or precursors to counter "
            "NAD+-depleting bacterial antiviral defense systems."
        ),
        definition_source="DOI:10.1038/s41586-024-07986-w",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("NARP anti-defense pathway", "RELATED_SYNONYM", "DOI:10.1038/s41586-024-07986-w"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41586-024-07986-w",
                (
                    "Here we show that a substantial fraction of phages possess enzymatic "
                    "pathways allowing reconstitution of NAD+ from its degradation products in "
                    "infected cells."
                ),
                "Osterman et al. discovered the phage-encoded NARP1 and NARP2 NAD+ reconstitution pathways.",
            ),
            (
                "DOI:10.1038/s41586-024-07986-w",
                (
                    "Phages encoding NARP1 can overcome a diverse set of defence systems, "
                    "including Thoeris, DSR1, DSR2, SIR2-HerA and SEFIR, all of which deplete "
                    "NAD+ as part of their defensive mechanism."
                ),
                "Demonstrates broad counteraction across NADase-based defense families by NARP1.",
            ),
            (
                REV2026_DOI,
                (
                    "Many bacterial APS effectors are NADase, destroying the essential metabolite "
                    "NAD+. Phages evolved enzymes that resynthesize NAD+ from its cleavage "
                    "products or proteins directly inactivating the NADase."
                ),
                "2026 review confirms phage NAD+ resynthesis as a major countermeasure against NADase defenses.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2852035",
                "Escherichia phage JohannRWettstein",
                "DOI:10.1038/s41586-024-07986-w",
                (
                    "GenBank MZ501086.1 (BASEL phage Bas63, NCBI-resolved to Escherichia phage "
                    "JohannRWettstein) carries the two-enzyme NARP1 pathway (adps + namat) "
                    "documented in Osterman et al. and EVADES (DOI:10.1002/pro.70888)."
                ),
            ),
            (
                "NCBITaxon:75320",
                "Vibrio phage KVP40",
                "DOI:10.1038/s41586-024-07986-w",
                (
                    "GenBank NC_005083.2 (NCBI-resolved to Vibrio phage KVP40) carries the "
                    "two-enzyme NARP2 pathway (nampt + nmnat) documented in Osterman et al. and "
                    "EVADES (DOI:10.1002/pro.70888)."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="nad_reconstitution_anti_defense_system",
            label="NAD+ reconstitution anti-defense system",
            identifier="traitmech:000748",
            title="Phage NARP pathways rebuild cellular NAD+ to overcome NADase defenses",
            description=(
                "System-level sketch linking phage NAD+ reconstitution pathways (NARP1/NARP2) "
                "to enzymatic NAD+ resynthesis and neutralization of NAD+-depleting defenses."
            ),
            scope_notes=(
                "Models EVADES multicomponent NARP1 (adps + namat) and NARP2 (nampt + nmnat) "
                "pathways countering Thoeris, DSR1, DSR2, SIR2-HerA, and SEFIR."
            ),
            locus_label="phage NAD+ reconstitution pathway locus (NARP1 or NARP2)",
            locus_desc="Phage two-gene salvage module (NARP1 or NARP2) encoding NAD+ biosynthetic enzymes.",
            process_id="phage_enzymatic_nad_reconstitution",
            process_label="phage enzymatic reconstitution of cellular NAD+",
            process_desc="Two-step enzymatic conversion of ADPR and nicotinamide (NARP1) or PRPP and nicotinamide (NARP2) back into NAD+.",
            target_node=_node(
                "phage_defense_system_trait",
                "phage defense system",
                "TRAIT",
                "Possession of one or more genome-encoded immune systems that inhibit bacteriophage infection.",
                "traitmech:000209",
            ),
            ev_locus_to_process=(
                "DOI:10.1038/s41586-024-07986-w",
                "We describe NAD+ reconstitution pathway 1 (NARP1), a two-step pathway in which one enzyme phosphorylates ADPR to generate ADPR pyrophosphate (ADPR-PP), and the second enzyme conjugates ADPR-PP and nicotinamide to generate NAD+.",
                "Osterman et al. resolve the two-step NARP1 enzymatic salvage pathway.",
            ),
            ev_process_to_target=(
                "DOI:10.1038/s41586-024-07986-w",
                "A second pathway, NARP2, allows phages to overcome bacterial defences by building NAD+ using metabolites different from ADPR-PP.",
                "Osterman et al. show both NARP1 and NARP2 overcome NAD+-depleting bacterial defenses.",
            ),
            ev_process_to_trait=(
                REV2026_DOI,
                "Phages evolved enzymes that resynthesize NAD+ from its cleavage products or proteins directly inactivating the NADase.",
                "Brüssow (2026) identifies enzymatic NAD+ resynthesis as a phage anti-defense strategy.",
            ),
            ev_isa=(
                "DOI:10.1038/s41586-024-07986-w",
                "Our findings reveal a unique immune evasion strategy in which viruses rebuild molecules depleted by defence systems, thus overcoming host immunity.",
                "Osterman et al. classify phage NAD+ reconstitution as a viral immune-evasion anti-defense strategy.",
            ),
            target_predicate="prevents",
        ),
        discussion={
            "discussion_id": "narp1-narp2-canonical-phage-taxa",
            "prompt": "Curate taxon-paired UniProt protein_examples for NARP1 (ADPS/NAMAT) and NARP2 (NAMPT/NMNAT).",
            "kind": "CURATION_TODO",
            "status": "OPEN",
            "rationale": (
                "Osterman et al. (DOI:10.1038/s41586-024-07986-w) and EVADES "
                "(DOI:10.1002/pro.70888) document NARP1 in Escherichia phage JohannRWettstein "
                "(Bas63, MZ501086.1) and NARP2 in Vibrio phage KVP40 (NC_005083.2). "
                "Taxon-paired UniProt protein_examples and a protein-resolved MECHANISTIC graph "
                "remain future curation work."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES multicomponent systems NARP1 (adps+namat) and NARP2 (nampt+nmnat).",
    ),
    TraitSpec(
        identifier="traitmech:000749",
        proposed_metpo_id="METPO:1068913",
        proposed_parent_metpo_id="METPO:1068906",
        slug="phage_trna_replenishment_anti_defense",
        category="GENOMICS",
        label="phage tRNA replenishment anti-defense",
        definition=(
            "An anti-defense system in which a bacteriophage encodes and expresses its own tRNA "
            "genes—often in tRNA-rich genomic arrays or with nuclease-resistant sequences—to "
            "replenish specific host tRNA isoacceptors degraded by bacterial tRNA-targeting "
            "antiviral defense nucleases."
        ),
        definition_source="DOI:10.1038/s41467-024-53789-y",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("viral tRNA-mediated immune evasion", "RELATED_SYNONYM", "DOI:10.1038/s41467-024-53789-y"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41467-024-53789-y",
                (
                    "Here, we show that some phages can evade retrons and other defense systems "
                    "by producing specific tRNAs."
                ),
                "Establishes phage-encoded tRNA expression (T5 tRNA-Tyr against Retron-Eco7 and T1/T7 tRNA-Lys against PrrC170) as an anti-defense mechanism.",
            ),
            (
                "DOI:10.1093/nar/gkaf874",
                (
                    "Phage-encoded threonyl-tRNAs with the same anticodon rescued P2-OLD-induced "
                    "cell death by replacing the degraded host version."
                ),
                "Independently demonstrates phage-encoded tRNA-Thr replenishment rescuing host cell death caused by P2-OLD tRNA amputation.",
            ),
            (
                REV2026_DOI,
                (
                    "Several APS cleave specific tRNA, phages responded by mutating cleavage "
                    "sites in tRNA (anti-PARIS) or increasing tRNA expression to compensate for "
                    "their destruction (anti-Septu)."
                ),
                "2026 review confirms phage tRNA replenishment and cleavage-site escape across tRNA-degrading defenses.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2695836",
                "Escherichia phage T5",
                "DOI:10.1038/s41467-024-53789-y",
                (
                    "Escherichia phage T5 carries a tRNA-rich region including a highly expressed "
                    "tRNA-Tyr gene that confers protection against Retron-Eco7."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="phage_trna_replenishment_anti_defense",
            label="phage tRNA replenishment anti-defense",
            identifier="traitmech:000749",
            title="Phage-encoded tRNAs replenish host tRNAs cleaved by antiviral nucleases",
            description=(
                "System-level sketch linking phage tRNA gene arrays to replacement of degraded "
                "host tRNAs and counteraction of tRNA-cleaving bacterial defenses."
            ),
            scope_notes=(
                "Covers non-coding RNA-based phage tRNA replenishment countering tRNA-cleaving "
                "defenses (Retron-Eco7, PrrC170, P2-OLD, PARIS, Septu); complements protein-only "
                "ADP catalogs such as EVADES."
            ),
            locus_label="phage tRNA gene array",
            locus_desc="Phage genomic locus encoding specific tRNA genes that replace cleaved host tRNA isoacceptors.",
            process_id="phage_trna_pool_replenishment",
            process_label="replenishment of degraded host tRNAs by phage-encoded tRNAs",
            process_desc="Expression of phage-encoded tRNAs to substitute for host tRNAs destroyed by antiviral RNases and sustain viral translation.",
            target_node=_node(
                "phage_defense_system_trait",
                "phage defense system",
                "TRAIT",
                "Possession of one or more genome-encoded immune systems that inhibit bacteriophage infection.",
                "traitmech:000209",
            ),
            ev_locus_to_process=(
                "DOI:10.1038/s41467-024-53789-y",
                "The genomes of T5 phages that evade retron-Eco7 include a tRNA-rich region, including a highly expressed tRNATyr gene, which confers protection against retron-Eco7.",
                "Connects phage tRNA loci directly to replenishment of degraded host tRNA-Tyr.",
            ),
            ev_process_to_target=(
                "DOI:10.1093/nar/gkaf874",
                "Phage-encoded threonyl-tRNAs with the same anticodon rescued P2-OLD-induced cell death by replacing the degraded host version.",
                "Shows phage tRNA replacement neutralizes P2-OLD-mediated abortive cell death.",
            ),
            ev_process_to_trait=(
                "DOI:10.1038/s41467-024-53789-y",
                "Furthermore, we show that other phages (T1, T7) can use a similar strategy, expressing a tRNALys, to counteract a tRNA anticodon defense system (PrrC170).",
                "Azam et al. generalize phage tRNA replenishment across distinct phage families and tRNA-targeting defenses.",
            ),
            ev_isa=(
                REV2026_DOI,
                "Several APS cleave specific tRNA, phages responded by mutating cleavage sites in tRNA (anti-PARIS) or increasing tRNA expression to compensate for their destruction (anti-Septu).",
                "Brüssow (2026) classifies phage tRNA replenishment among phage anti-defense countermeasures against tRNA-cleaving APS.",
            ),
            target_predicate="prevents",
        ),
        discussion={
            "discussion_id": "noncoding-rna-anti-defense-outside-evades-proteins",
            "prompt": "Track non-coding RNA anti-defense strategies alongside protein-only ADP databases.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Because EVADES catalogs anti-defense proteins (ADPs), non-coding RNA "
                "countermeasures such as phage tRNA replenishment (identified in literature "
                "cited by EVADES, DOI:10.1038/s41467-024-53789-y) are absent from EVADES's "
                "protein FASTA despite being a widespread microbiological anti-defense trait."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="Non-coding RNA phage countermeasure surfaced via EVADES Retron reference DOI:10.1038/s41467-024-53789-y.",
    ),
    TraitSpec(
        identifier="traitmech:000750",
        proposed_metpo_id="METPO:1068914",
        proposed_parent_metpo_id="METPO:1068906",
        slug="broad_spectrum_anti_defense_system",
        category="GENOMICS",
        label="broad-spectrum anti-defense system",
        definition=(
            "An anti-defense system in which a single phage or mobile genetic element gene or "
            "module simultaneously inhibits, evades, or neutralizes multiple unrelated "
            "prokaryotic antiviral defense system families."
        ),
        definition_source="DOI:10.1016/j.chom.2025.06.010",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("broad defense inhibitor", "RELATED_SYNONYM", "DOI:10.1016/j.chom.2025.06.010"),
            ("multi-defense anti-defense system", "RELATED_SYNONYM", "DOI:10.1038/s41586-026-10934-5"),
        ),
        evidence=(
            (
                "DOI:10.1016/j.chom.2025.06.010",
                (
                    "Examining the variable regions in Pseudomonas model phages of the "
                    "Pbunavirus genus revealed five anti-defense genes, including one inhibiting "
                    "Druantia type III named DadIII-1, another targeting Thoeris type III named "
                    "TadIII-1, one inhibiting Zorya type I named ZadI-1, and two related broad "
                    "defense inhibitors named Bdi1 and Bdi2 targeting four defenses. A typical "
                    "Pbunavirus encodes up to five known anti-defense genes, some inhibiting "
                    "four unrelated defense systems with distinct nucleic-acid-targeting "
                    "mechanisms."
                ),
                "Costa et al. establish broad defense inhibitors (Bdi1/Bdi2) countering multiple unrelated nucleic-acid-targeting defenses.",
            ),
            (
                "DOI:10.1038/s41564-024-01851-2",
                (
                    "Notably, JSS1_004 also phosphorylates other bacterial immune systems to "
                    "varying degrees, including CRISPR‒Cas, QatABCD, SIR2+HerA and DUF4297+HerA."
                ),
                "Demonstrates broad multi-defense inactivation by the phage kinase JSS1_004 across five defense families.",
            ),
            (
                "DOI:10.1038/s41586-026-10934-5",
                (
                    "Moreover, by screening a large collection of E. coli strains, we provide "
                    "evidence of broad anti-defence abilities of T7K in nature, as counteracted "
                    "strains contain diverse bacterial defence systems."
                ),
                "Establishes broad natural anti-defense capability of phage T7 kinase (T7K).",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:10760",
                "Escherichia phage T7",
                "DOI:10.1038/s41586-026-10934-5",
                (
                    "Escherichia phage T7 encodes both T7K (broad phosphorylation-based "
                    "anti-defense) and Ocr (broad DNA-mimic counteracting Type I RM and BREX)."
                ),
            ),
            (
                "NCBITaxon:2972748",
                "Salmonella phage JSS1",
                "DOI:10.1038/s41564-024-01851-2",
                (
                    "Salmonella phage JSS1 encodes the broad-spectrum kinase JSS1_004 targeting "
                    "Dnd, CRISPR-Cas, QatABCD, SIR2+HerA, and DUF4297+HerA."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="broad_spectrum_anti_defense_system",
            label="broad-spectrum anti-defense system",
            identifier="traitmech:000750",
            title="Broad-spectrum anti-defense loci neutralize multiple unrelated host defenses",
            description=(
                "System-level sketch linking broad-spectrum anti-defense loci to multi-family "
                "defense inactivation and broad-spectrum anti-defense system possession."
            ),
            scope_notes=(
                "Groups broad-acting anti-defense systems (e.g., Bdi1/Bdi2, T7K, JSS1_004, Ocr, "
                "NARP1, cross-family sponges) without implying one shared molecular mechanism."
            ),
            locus_label="broad-spectrum anti-defense locus",
            locus_desc="Phage or MGE gene or module active against multiple distinct bacterial defense system families.",
            process_id="multi_family_bacterial_defense_inactivation",
            process_label="simultaneous inactivation of multiple bacterial defense families",
            process_desc="Counteraction of two or more unrelated prokaryotic antiviral defense families by a single viral factor or pathway.",
            target_node=_node(
                "phage_defense_system_trait",
                "phage defense system",
                "TRAIT",
                "Possession of one or more genome-encoded immune systems that inhibit bacteriophage infection.",
                "traitmech:000209",
            ),
            ev_locus_to_process=(
                "DOI:10.1016/j.chom.2025.06.010",
                "Structural homologs of broad-acting Bdi1 and Bdi2 are encoded across diverse phage taxa infecting multiple bacterial hosts.",
                "Documents broad-acting defense inhibitors conserved across diverse phage taxa.",
            ),
            ev_process_to_target=(
                "DOI:10.1038/s41586-026-10934-5",
                "Here we identify a mechanism by which the T7 bacteriophage broadly counteracts bacterial defences using protein phosphorylation.",
                "Demonstrates broad counteraction across diverse bacterial defense systems.",
            ),
            ev_process_to_trait=(
                "DOI:10.1016/j.chom.2025.06.010",
                "Structural homologs of broad-acting Bdi1 and Bdi2 are encoded across diverse phage taxa infecting multiple bacterial hosts. These findings show that phages face a variety of bacterial defenses, driving them to evolve both specific and general strategies to overcome these barriers.",
                "Costa et al. establish general/broad-spectrum anti-defense as a distinct evolutionary strategy alongside target-specific anti-defenses.",
            ),
            ev_isa=(
                "DOI:10.1038/s41586-026-10934-5",
                "Moreover, by screening a large collection of E. coli strains, we provide evidence of broad anti-defence abilities of T7K in nature, as counteracted strains contain diverse bacterial defence systems.",
                "Bartolec et al. classify broad-spectrum multi-defense counteraction as an anti-defense system class.",
            ),
        ),
        discussion={
            "discussion_id": "broad-spectrum-overlap-with-target-families",
            "prompt": "Clarify non-disjoint membership between broad-spectrum and single-target anti-defense classes.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Broad-spectrum anti-defense systems (e.g., Ocr targeting Type I RM and BREX; "
                "Tad1/Acb2 targeting CBASS and Thoeris; JSS1_004 targeting Dnd/CRISPR/QatABCD/"
                "SIR2+HerA/DUF4297+HerA; Bdi1/Bdi2 targeting Druantia/Zorya/Hypnos/RADAR; T7K "
                "targeting Retron/TA/others) overlap multiple target-family classes rather than "
                "being disjoint from them. Uncharacterized broad counter-defense ORFs (ORF126, "
                "ORF148 from preprint DOI:10.1101/2023.04.06.535777) are excluded as examples."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="Covers EVADES multi-target ADPs (Bdi1/Bdi2, T7K, JSS1_004, Ocr, NARP1/NARP2, dual sponges).",
    ),
]

TRAIT_SPECS.extend([
    # =========================================================================
    # Group B2: 17 Target-family anti-defense classes (all >=2 peer-reviewed)
    # =========================================================================
    TraitSpec(
        identifier="traitmech:000751",
        proposed_metpo_id="METPO:1068915",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_crispr_system",
        category="GENOMICS",
        label="anti-CRISPR system",
        definition=(
            "An anti-defense system in which a bacteriophage, archaeal virus, prophage, or "
            "plasmid encodes one or more anti-CRISPR (Acr) proteins—often alongside "
            "anti-CRISPR-associated (Aca) transcriptional regulators—that inhibit prokaryotic "
            "CRISPR-Cas adaptive immune systems."
        ),
        definition_source="DOI:10.1038/nature11723",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-CRISPR", "EXACT_SYNONYM", "DOI:10.1038/nrmicro.2017.120"),
            ("Acr system", "RELATED_SYNONYM", "DOI:10.1093/nar/gkx835"),
        ),
        evidence=(
            (
                "DOI:10.1038/nature11723",
                (
                    "Five distinct 'anti-CRISPR' genes were found in the genomes of "
                    "bacteriophages infecting Pseudomonas aeruginosa."
                ),
                "Bondy-Denomy et al. discovered the first bacteriophage anti-CRISPR genes in P. aeruginosa phages.",
            ),
            (
                "DOI:10.1038/nrmicro.2017.120",
                (
                    "CRISPR-Cas adaptive immune systems are widespread among bacteria and "
                    "archaea. Recent studies have shown that these systems have minimal "
                    "long-term evolutionary effects in limiting horizontal gene transfer. This "
                    "suggests that the ability to evade CRISPR-Cas immunity must also be "
                    "widespread in phages and other mobile genetic elements."
                ),
                "Pawluk et al. review anti-CRISPR discovery, mechanisms, and widespread carriage in phages and MGEs.",
            ),
            (
                "DOI:10.1093/nar/gkx835",
                (
                    "Anti-CRISPR proteins, which are powerful molecules that inhibit the "
                    "CRISPR-Cas system, may have the potential to promote better utilization of "
                    "the CRISPR-Cas system in gene editing, especially for gene therapy."
                ),
                "Dong et al. (Anti-CRISPRdb) catalog diverse anti-CRISPR families across bacteria, archaea, and phages.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:287",
                "Pseudomonas aeruginosa",
                "DOI:10.1038/nature11723",
                (
                    "Prophages in Pseudomonas aeruginosa provided the founding discovery of "
                    "anti-CRISPR genes inhibiting Type I-F CRISPR-Cas."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_crispr_system",
            label="anti-CRISPR system",
            identifier="traitmech:000751",
            title="Anti-CRISPR loci inhibit prokaryotic CRISPR-Cas adaptive immunity",
            description=(
                "System-level sketch linking anti-CRISPR loci to inhibition of CRISPR-Cas "
                "adaptive immunity and anti-CRISPR system possession."
            ),
            scope_notes=(
                "Groups all CRISPR-Cas-inhibiting anti-defense systems (135 EVADES rows across "
                "Types I-VI); individual Acr protein mechanisms (steric block, DNA mimicry, "
                "ADP-ribosylation, ring nuclease cleavage, Cas degradation) are not collapsed "
                "into one molecular step."
            ),
            locus_label="anti-CRISPR (acr) locus",
            locus_desc="Phage, archaeal-virus, prophage, or plasmid locus encoding anti-CRISPR proteins (frequently with Aca regulators).",
            process_id="anti_crispr_mediated_cas_inhibition",
            process_label="anti-CRISPR-mediated inhibition of CRISPR-Cas immunity",
            process_desc="Inactivation of CRISPR-Cas surveillance complexes, Cas nucleases, or Type III cyclic-oligoadenylate signaling.",
            target_node=_node(
                "crispr_cas_system",
                "CRISPR-Cas system",
                "TRAIT",
                "Adaptive immune system using CRISPR arrays and Cas proteins to recognize invading nucleic acids.",
                "traitmech:000094",
            ),
            ev_locus_to_process=(
                "DOI:10.1038/nature11723",
                "Here we describe the first examples of genes that mediate the inhibition of a CRISPR/Cas system.",
                "Bondy-Denomy et al. link acr genes directly to inhibition of CRISPR-Cas immunity.",
            ),
            ev_process_to_target=(
                "DOI:10.1038/nrmicro.2017.120",
                "In this Progress article, we discuss recent discoveries that highlight how phages inactivate CRISPR-Cas systems by using anti-CRISPR proteins, and we outline evolutionary and biotechnological implications of their activity.",
                "Pawluk et al. document anti-CRISPR inactivation of CRISPR-Cas immunity.",
            ),
            ev_process_to_trait=(
                "DOI:10.1038/nature11723",
                "Phage-encoded anti-CRISPR genes may represent a widespread mechanism for phages to overcome the highly prevalent CRISPR/Cas systems.",
                "Bondy-Denomy et al. connect anti-CRISPR evasion to the anti-CRISPR system trait.",
            ),
            ev_isa=(
                DBAPIS_DOI,
                "Anti-prokaryotic immune system (APIS) proteins, typically encoded by phages, prophages, and plasmids, inhibit prokaryotic immune systems (e.g. restriction modification, toxin-antitoxin, CRISPR-Cas).",
                "Yan et al. (dbAPIS) place CRISPR-Cas inhibitors within prokaryotic anti-defense systems.",
            ),
        ),
        discussion={
            "discussion_id": "anti-crispr-type-subclasses-and-aca-anomaly",
            "prompt": "Evaluate Type I-VI anti-CRISPR subclasses and note EVADES Aca1-Aca13 mislinking.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "EVADES contains 135 CRISPR-Cas-targeting rows (including 13 Aca1-Aca13 "
                "transcriptional regulators that EVADES metadata.tsv erroneously links to "
                "'.../defense-systems/avs' instead of Cas). Individual Acr protein families "
                "(AcrIA-AcrVIA) are excluded as separate TraitRecords; class-level subtypes "
                "(e.g., ring-nuclease anti-Type III CRISPR) can be considered separately."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        priority="HIGH",
        observation="Largest EVADES anti-defense target family (135 rows across 57 DOIs).",
    ),
    TraitSpec(
        identifier="traitmech:000752",
        proposed_metpo_id="METPO:1068916",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_restriction_modification_system",
        category="GENOMICS",
        label="anti-restriction-modification system",
        definition=(
            "An anti-defense system in which a bacteriophage, plasmid, or mobile genetic "
            "element encodes proteins or pathways—such as DNA mimics (Ocr, ArdA), direct "
            "inhibitors (ArdB, KlcA, IPI*), co-injected Dar proteins, methyltransferase "
            "enhancers (Ral), SAM-depleting enzymes, or DNA-modifying enzymes—that inhibit or "
            "evade prokaryotic restriction-modification systems."
        ),
        definition_source="DOI:10.1016/j.mib.2005.06.003",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-RM system", "RELATED_SYNONYM", "DOI:10.1016/j.mib.2005.06.003"),
            ("antirestriction system", "EXACT_SYNONYM", "DOI:10.1111/mmi.13705"),
        ),
        evidence=(
            (
                "DOI:10.1016/j.mib.2005.06.003",
                (
                    "The phenomena of prokaryotic restriction and modification, as well as "
                    "anti-restriction, were first discovered five decades ago but have yielded "
                    "only gradually to rigorous analysis."
                ),
                "Tock and Dryden review prokaryotic restriction-modification and viral/plasmid anti-restriction systems.",
            ),
            (
                "DOI:10.1016/s1097-2765(02)00435-5",
                (
                    "We have solved, by X-ray crystallography to a resolution of 1.8 A, the "
                    "structure of a protein capable of mimicking approximately 20 base pairs of "
                    "B-form DNA. This ocr protein, encoded by gene 0.3 of bacteriophage T7, "
                    "mimics the size and shape of a bent DNA molecule and the arrangement of "
                    "negative charges along the phosphate backbone of B-form DNA."
                ),
                "Walkinshaw et al. establish phage T7 Ocr DNA mimicry inhibiting all Type I RM families.",
            ),
            (
                "DOI:10.1128/jb.174.15.5079-5085.1992",
                (
                    "The Ard proteins are believed to overcome the host restriction barrier "
                    "during bacterial conjugation."
                ),
                "Belogurov et al. demonstrate conjugative-plasmid ArdA/ArdR/ArdK antirestriction operons.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:10760",
                "Escherichia phage T7",
                "DOI:10.1016/s1097-2765(02)00435-5",
                (
                    "Escherichia phage T7 encodes Ocr (gene 0.3), a B-form DNA mimic inhibiting "
                    "Type I restriction-modification systems."
                ),
            ),
            (
                "NCBITaxon:562",
                "Escherichia coli",
                "DOI:10.1128/jb.174.15.5079-5085.1992",
                (
                    "Conjugative plasmids pKM101 and ColIb-P9 in Escherichia coli encode ArdA "
                    "antirestriction systems overcoming host RM during conjugation."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_restriction_modification_system",
            label="anti-restriction-modification system",
            identifier="traitmech:000752",
            title="Anti-restriction-modification systems overcome host RM cleavage barriers",
            description=(
                "System-level sketch linking phage and plasmid antirestriction loci to evasion "
                "or inhibition of host restriction-modification systems."
            ),
            scope_notes=(
                "Encompasses 36 EVADES RM-targeting rows spanning DNA mimics (Ocr, ArdA), "
                "plasmid operons (ArdA/ArdC/ArdK/ArdR, KlcA/ArdB), co-injected P1 Dar and T4 "
                "IPI*, T4/7-deazaguanine DNA modification, Ral, and SAM lyase."
            ),
            locus_label="anti-restriction-modification locus",
            locus_desc="Phage or conjugative-plasmid gene or operon encoding antirestriction proteins or DNA-protection pathways.",
            process_id="antirestriction_evasion_of_host_rm",
            process_label="inhibition or evasion of host restriction-modification systems",
            process_desc="Blockade of host restriction endonucleases or protection of viral/MGE DNA against RM cleavage.",
            target_node=_node(
                "restriction_modification_system",
                "restriction-modification system",
                "TRAIT",
                "Paired methyltransferase and restriction-endonuclease system for self/non-self DNA discrimination.",
                "traitmech:000095",
            ),
            ev_locus_to_process=(
                "DOI:10.1128/jb.174.15.5079-5085.1992",
                "The IncN plasmid pKM101 (a derivative of R46), like the IncI1 plasmid ColIb-P9, carries a gene (ardA, for alleviation of restriction of DNA) encoding an antirestriction function.",
                "Belogurov et al. link plasmid ardA loci to antirestriction activity.",
            ),
            ev_process_to_target=(
                "DOI:10.1016/s1097-2765(02)00435-5",
                "We also demonstrate that ocr is an efficient inhibitor in vivo of all known families of the complex type I DNA restriction enzymes.",
                "Walkinshaw et al. demonstrate potent in vivo inhibition of Type I restriction enzymes.",
            ),
            ev_process_to_trait=(
                "DOI:10.1128/jb.174.15.5079-5085.1992",
                "The Ard proteins are believed to overcome the host restriction barrier during bacterial conjugation.",
                "Belogurov et al. connect Ard antirestriction activity to overcoming host restriction barriers.",
            ),
            ev_isa=(
                DBAPIS_DOI,
                "Anti-prokaryotic immune system (APIS) proteins, typically encoded by phages, prophages, and plasmids, inhibit prokaryotic immune systems (e.g. restriction modification, toxin-antitoxin, CRISPR-Cas).",
                "Yan et al. (dbAPIS) classify restriction-modification inhibitors among prokaryotic anti-defense systems.",
            ),
        ),
        discussion={
            "discussion_id": "anti-rm-type-i-to-iv-breadth",
            "prompt": "Track distinct Type I, II, III, and IV anti-RM mechanisms and EVADES subtype metadata anomalies.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "EVADES includes 36 RM-targeting ADPs across 30 DOIs, including multicomponent "
                "systems (T4 bgt/dcmp_hm/dnmp, 7-deazaguanine folE/queC/queD/queE, P1 Dar, "
                "plasmid Ard, and IncC vcrx089/vcrx090). Note that two EVADES RM rows carry "
                "erroneous 'Vibrio cholerae type I CRISPR-Cas' Defence subtype strings in "
                "metadata.tsv."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        priority="HIGH",
        observation="Second-largest EVADES target family (36 rows across 30 DOIs).",
    ),
    TraitSpec(
        identifier="traitmech:000753",
        proposed_metpo_id="METPO:1068917",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_cbass_system",
        category="GENOMICS",
        label="anti-CBASS system",
        definition=(
            "An anti-defense system in which a bacteriophage or mobile genetic element encodes "
            "anti-CBASS (Acb) proteins—such as cyclic oligonucleotide phosphodiesterases "
            "(Acb1), signal-sequestering sponges (Acb2), or competitive cyclic-dinucleotide "
            "synthetases (NTase)—that neutralize bacterial cyclic oligonucleotide-based "
            "antiphage signaling system (CBASS) immunity."
        ),
        definition_source="DOI:10.1038/s41586-022-04716-y",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-CBASS", "EXACT_SYNONYM", "DOI:10.1016/j.cell.2022.12.041"),
            ("Acb system", "RELATED_SYNONYM", "DOI:10.1038/s41586-022-04716-y"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41586-022-04716-y",
                (
                    "Using a biochemical screen of 57 phages in Escherichia coli and Bacillus "
                    "subtilis, we discover Acb1 from phage T4 and Apyc1 from phage SBSphiJ as "
                    "founding members of distinct families of immune evasion proteins."
                ),
                "Hobbs et al. discovered Acb1 cyclic-oligonucleotide phosphodiesterase neutralizing CBASS.",
            ),
            (
                "DOI:10.1016/j.cell.2022.12.041",
                (
                    "In response, phages express an anti-CBASS protein (\"Acb2\") that forms a "
                    "hexamer with three 3',3'-cGAMP molecules and reduces phospholipase activity."
                ),
                "Huiting et al. established Acb2 hexameric sponge sequestration neutralizing endogenous P. aeruginosa CBASS (published erratum DOI:10.1016/j.cell.2025.08.009 / PMC12483331 verified: corrects four NCBI contig/locus-tag identifiers in P. aeruginosa BWHPSA011 methods without altering Acb2/3',3'-cGAMP findings).",
            ),
            (
                "DOI:10.1016/j.celrep.2023.112305",
                (
                    "Here, we identify a family of bacteriophage nucleotidyltransferases "
                    "(NTases) that synthesize competitor cyclic dinucleotide (CDN) ligands and "
                    "inhibit TIR NADase effectors activated via a linked STING CDN sensor domain "
                    "(TIR-STING)."
                ),
                "Ho et al. discovered phage NTases generating competitive CDN ligands blocking CBASS TIR-STING.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2681598",
                "Escherichia phage T4",
                "DOI:10.1038/s41586-022-04716-y",
                (
                    "Escherichia phage T4 encodes the founding anti-CBASS phosphodiesterase "
                    "Acb1."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_cbass_system",
            label="anti-CBASS system",
            identifier="traitmech:000753",
            title="Anti-CBASS loci disrupt cyclic-oligonucleotide signaling to neutralize CBASS",
            description=(
                "System-level sketch linking anti-CBASS loci to neutralization of CBASS cyclic "
                "oligonucleotide signaling and anti-CBASS system possession."
            ),
            scope_notes=(
                "Covers 10 EVADES CBASS-targeting rows across Acb1 nucleases, Acb2/Tad1/HgmTad2 "
                "sponges, NTase competitor-ligand enzymes, and Acb3."
            ),
            locus_label="anti-CBASS (acb) locus",
            locus_desc="Phage or MGE gene encoding an anti-CBASS nuclease, sponge, or competitive cyclic-dinucleotide synthase.",
            process_id="anti_cbass_signal_neutralization",
            process_label="neutralization of CBASS cyclic oligonucleotide signaling",
            process_desc="Degradation, sequestration, or competitive antagonism of CBASS cyclic oligonucleotide immune messengers.",
            target_node=_node(
                "cbass_system_trait",
                "CBASS system",
                "TRAIT",
                "Possession of a genome-encoded CBASS cyclic oligonucleotide-based antiphage signaling system.",
                "traitmech:000212",
            ),
            ev_locus_to_process=(
                "DOI:10.1016/j.cell.2022.12.041",
                "In response, phages express an anti-CBASS protein (\"Acb2\") that forms a hexamer with three 3',3'-cGAMP molecules and reduces phospholipase activity.",
                "Huiting et al. connect Acb2 expression to sequestration of 3',3'-cGAMP and effector reduction.",
            ),
            ev_process_to_target=(
                "DOI:10.1038/s41586-022-04716-y",
                "We show that Acb1 and Apyc1 block downstream effector activation and protect from CBASS and Pycsar defence in vivo.",
                "Hobbs et al. demonstrate Acb1 blocks CBASS effector activation and protects phages in vivo.",
            ),
            ev_process_to_trait=(
                "DOI:10.1016/j.cell.2022.12.041",
                "Upon Acb2 deletion, CBASS blocks lytic phage replication and lysogenic induction, but rare phages evade CBASS through major capsid gene mutations.",
                "Huiting et al. confirm Acb2 is required for phage evasion of endogenous CBASS immunity.",
            ),
            ev_isa=(
                "DOI:10.1038/s41586-022-04716-y",
                "Here we show that phages encode anti-CBASS (Acb) and anti-Pycsar (Apyc) proteins that counteract defence by specifically degrading cyclic nucleotide signals that activate host immunity.",
                "Hobbs et al. classify anti-CBASS systems as phage anti-defense systems neutralizing cyclic-nucleotide immunity.",
            ),
        ),
        discussion={
            "discussion_id": "anti-cbass-cross-family-sponges",
            "prompt": "Track cross-family sponges active against both CBASS and Thoeris.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Several phage sponge proteins (e.g., Tad1, HgmTad2, Acb2 variants) sequester "
                "both CBASS cyclic oligonucleotides and Thoeris gcADPR isomers; target-family "
                "anti-CBASS and anti-Thoeris classes are therefore non-disjoint."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        priority="HIGH",
        observation="EVADES CBASS target family (10 rows across 11 DOIs).",
    ),
    TraitSpec(
        identifier="traitmech:000754",
        proposed_metpo_id="METPO:1068918",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_thoeris_system",
        category="GENOMICS",
        label="anti-Thoeris system",
        definition=(
            "An anti-defense system in which a bacteriophage or mobile genetic element encodes "
            "anti-Thoeris proteins—such as gcADPR-sequestering sponges (Tad1, Tad2), direct "
            "ThsB/ThsA binders (Tad3-Tad8), or NAD+ reconstitution enzymes (NARP1/NARP2)—that "
            "neutralize bacterial Thoeris antiphage immunity."
        ),
        definition_source="DOI:10.1038/s41586-022-05375-9",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-Thoeris", "EXACT_SYNONYM", "DOI:10.1038/s41586-023-06869-w"),
            ("Tad system", "RELATED_SYNONYM", "DOI:10.1038/s41586-022-05375-9"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41586-022-05375-9",
                (
                    "We identified a large family of phage-encoded proteins, denoted here as "
                    "Thoeris anti-defence 1 (Tad1), that inhibit Thoeris immunity."
                ),
                "Leavitt et al. discovered Tad1 sponges neutralizing TIR-derived gcADPR signaling in Thoeris.",
            ),
            (
                "DOI:10.1038/s41586-023-06869-w",
                (
                    "Our data further reveal that the anti-Thoeris protein Tad2 is a 'sponge' "
                    "that sequesters the immune signalling molecules produced by Thoeris "
                    "TIR-domain proteins in response to phage infection."
                ),
                "Yirmiya et al. discovered the second distinct anti-Thoeris sponge family Tad2.",
            ),
            (
                REV2026_DOI,
                (
                    "Tad1 and 2 are phage sponge proteins that sequester signalling nucleotides "
                    "of the Thoeris APS. Tad3 to 7 interact directly with the ThsB sensor and "
                    "Tad8 with the ThsA effector of the Thoeris APS."
                ),
                "2026 review summarizes sponge-based (Tad1-2) and direct-binding (Tad3-8) anti-Thoeris families.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2930344",
                "Bacillus phage SBSphiJ7",
                "DOI:10.1038/s41586-022-05375-9",
                (
                    "Bacillus phage SBSphiJ7 (GenBank OM982674.1, NCBITaxon:2930344) encodes "
                    "Tad1, the founding anti-Thoeris gcADPR sponge, whereas closely related "
                    "Bacillus phage SBSphiJ (NCBITaxon:2045370) lacks Tad1 and is Thoeris-sensitive."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_thoeris_system",
            label="anti-Thoeris system",
            identifier="traitmech:000754",
            title="Anti-Thoeris loci block TIR signaling or ThsA/ThsB activation",
            description=(
                "System-level sketch linking anti-Thoeris loci to inhibition of bacterial "
                "Thoeris immunity and anti-Thoeris system possession."
            ),
            scope_notes=(
                "Covers 16 EVADES Thoeris-targeting rows including Tad1/Tad2/HgmTad2 sponges, "
                "direct ThsB/ThsA inhibitors (Tad3-Tad8), TadIII-1, and NARP1/NARP2 pathways."
            ),
            locus_label="anti-Thoeris (tad) locus",
            locus_desc="Phage or MGE gene or pathway encoding anti-Thoeris sponges, ThsA/ThsB inhibitors, or NAD+ salvage enzymes.",
            process_id="anti_thoeris_immunity_suppression",
            process_label="suppression of bacterial Thoeris immunity",
            process_desc="Sequestration of gcADPR/His-ADPR signals, direct blockade of ThsB/ThsA, or restoration of depleted NAD+.",
            target_node=_node(
                "thoeris_system_trait",
                "Thoeris system",
                "TRAIT",
                "Possession of a genome-encoded Thoeris TIR-domain antiphage defense system.",
                "traitmech:000216",
            ),
            ev_locus_to_process=(
                "DOI:10.1038/s41586-022-05375-9",
                "We found that Tad1 proteins are 'sponges' that bind and sequester the immune signalling molecule produced by TIR-domain proteins, thus decoupling phage sensing from immune effector activation and rendering Thoeris inactive.",
                "Leavitt et al. link Tad1 to sequestration of Thoeris TIR signaling molecules.",
            ),
            ev_process_to_target=(
                REV2026_DOI,
                "Tad3 to 7 interact directly with the ThsB sensor and Tad8 with the ThsA effector of the Thoeris APS.",
                "Brüssow (2026) documents direct inactivation of Thoeris ThsB and ThsA subunits.",
            ),
            ev_process_to_trait=(
                "DOI:10.1038/s41586-023-06869-w",
                "Here we analysed groups of closely related Bacillus phages that showed differential sensitivity to bacterial defence systems, and discovered four distinct families of anti-defence proteins that inhibit the Gabija, Thoeris and Hachiman systems.",
                "Yirmiya et al. establish anti-Thoeris systems as a distinct phage counter-defense class.",
            ),
            ev_isa=(
                "DOI:10.1038/s41586-023-06869-w",
                "Here we analysed groups of closely related Bacillus phages that showed differential sensitivity to bacterial defence systems, and discovered four distinct families of anti-defence proteins that inhibit the Gabija, Thoeris and Hachiman systems.",
                "Yirmiya et al. classify Thoeris inhibitors as phage anti-defense systems.",
            ),
        ),
        discussion={
            "discussion_id": "anti-thoeris-type-i-ii-iii-diversity",
            "prompt": "Track anti-Thoeris mechanisms across Thoeris types I, II, and III.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "EVADES includes 16 Thoeris-targeting ADPs across 8 DOIs spanning gcADPR sponges "
                "(Tad1 from Bacillus phage SBSphiJ7, GenBank OM982674.1, NCBITaxon:2930344; "
                "Tad2 from Bacillus phage SPO1, NC_011421.1), direct ThsB/ThsA binders "
                "(Tad3-Tad8), TadIII-1 (against Thoeris type III), and NARP1/NARP2 metabolic "
                "bypass."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        priority="HIGH",
        observation="Third-largest EVADES target family (16 rows across 8 DOIs).",
    ),
    TraitSpec(
        identifier="traitmech:000755",
        proposed_metpo_id="METPO:1068919",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_toxin_antitoxin_system",
        category="GENOMICS",
        label="anti-toxin-antitoxin system",
        definition=(
            "An anti-defense system in which a bacteriophage, archaeal virus, or mobile "
            "genetic element encodes surrogate antitoxins, direct toxin inhibitors, protease "
            "inhibitors stabilizing host antitoxins, or toxin-modifying enzymes that neutralize "
            "prokaryotic toxin-antitoxin antiviral defense systems."
        ),
        definition_source="DOI:10.1111/j.1365-2958.2012.07975.x",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-TA system", "RELATED_SYNONYM", REV2026_DOI),
            ("viral antitoxin anti-defense", "RELATED_SYNONYM", "DOI:10.1111/j.1365-2958.2012.07974.x"),
        ),
        evidence=(
            (
                "DOI:10.1111/j.1365-2958.2012.07975.x",
                (
                    "Interestingly, T4 phage Dmd suppressed the toxicities of both RnlA and LsoA "
                    "by direct interaction, the first example of a phage with an antitoxin "
                    "against multiple toxins."
                ),
                "Otsuka and Yonesaki discovered phage T4 Dmd as a multi-toxin phage antitoxin against RnlAB and LsoAB.",
            ),
            (
                "DOI:10.1073/pnas.95.26.15481",
                (
                    "Here we show that the product of lambdarexB, one of the few genes expressed "
                    "in the lysogenic state of bacteriophage lambda, prevents cell death directed "
                    "by each of two addiction modules, phd-doc of plasmid prophage P1 and the rel "
                    "mazEF of E. coli, which is induced by the signal molecule guanosine "
                    "3',5'-bispyrophosphate (ppGpp) and thus by amino acid starvation. lambdaRexB "
                    "inhibits the degradation of the antitoxic labile components Phd and MazE of "
                    "these systems, which are substrates of ClpP proteases."
                ),
                "Engelberg-Kulka et al. demonstrated lambda RexB counteracting Phd-Doc and MazEF TA modules by stabilizing host antitoxins.",
            ),
            (
                "DOI:10.1038/s41467-024-48074-x",
                (
                    "Experimental validation identified a CRISPR subtype I-A inhibitor and the "
                    "first virally encoded inhibitor of an archaeal toxin-antitoxin based immune "
                    "system."
                ),
                "Demonstrates archaeal virus SMV1 gp44 (ADG.17) directly neutralizing the Saccharolobus islandicus Phd-Doc TA system.",
            ),
            (
                REV2026_DOI,
                (
                    "Phages counteract toxin-antitoxin APS by evolving their own antitoxin or by "
                    "blocking the toxin protein."
                ),
                "2026 review summarizes viral antitoxin mimicry and direct toxin blockade across TA defenses.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2681598",
                "Escherichia phage T4",
                "DOI:10.1111/j.1365-2958.2012.07975.x",
                (
                    "Escherichia phage T4 encodes Dmd, a surrogate phage antitoxin directly "
                    "inhibiting E. coli RnlA and LsoA toxins."
                ),
            ),
            (
                "NCBITaxon:2681611",
                "Escherichia phage Lambda",
                "DOI:10.1073/pnas.95.26.15481",
                (
                    "Escherichia phage Lambda encodes RexB, which blocks ClpP-mediated "
                    "degradation of Phd and MazE antitoxins."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_toxin_antitoxin_system",
            label="anti-toxin-antitoxin system",
            identifier="traitmech:000755",
            title="Anti-toxin-antitoxin loci neutralize prokaryotic TA defense toxins",
            description=(
                "System-level sketch linking viral anti-TA loci to toxin neutralization or "
                "host-antitoxin stabilization and anti-toxin-antitoxin system possession."
            ),
            scope_notes=(
                "Covers 12 EVADES TA-targeting rows across bacterial phages and archaeal viruses "
                "(e.g., T4 Dmd, T7 gp4.5, lambda RexB, AdfA, Mga47, ADG.17/SMV1 gp44)."
            ),
            locus_label="anti-toxin-antitoxin locus",
            locus_desc="Phage or archaeal-virus gene encoding a surrogate antitoxin, direct toxin inhibitor, or antitoxin-stabilizing factor.",
            process_id="viral_neutralization_of_host_ta_systems",
            process_label="viral neutralization of host toxin-antitoxin defense systems",
            process_desc="Direct inhibition of host TA toxins, surrogate antitoxin replacement, or stabilization of host labile antitoxins.",
            target_node=_node(
                "toxin_antitoxin_system_trait",
                "toxin-antitoxin system",
                "TRAIT",
                "Possession of a genome-encoded prokaryotic toxin-antitoxin system.",
                "traitmech:000736",
            ),
            ev_locus_to_process=(
                "DOI:10.1111/mmi.13420",
                "Our structure-function studies demonstrate Dmd can recognize LsoA and inhibit its toxicity by occupying the active site possibly via substrate mimicry.",
                "Wan et al. resolve direct active-site inhibition of LsoA toxin by T4 Dmd.",
            ),
            ev_process_to_target=(
                "DOI:10.1111/j.1365-2958.2012.07974.x",
                "Infections with wild-type T4, however, are unaffected as the Dmd protein acts as an alternative antitoxin to LsoA, thus preventing its anti-bacteriophage activity.",
                "Short et al. show viral antitoxin activity prevents TA-mediated antiphage defense.",
            ),
            ev_process_to_trait=(
                REV2026_DOI,
                "Phages counteract toxin-antitoxin APS by evolving their own antitoxin or by blocking the toxin protein.",
                "Brüssow (2026) frames anti-TA neutralization as a major phage counter-defense class.",
            ),
            ev_isa=(
                DBAPIS_DOI,
                "Anti-prokaryotic immune system (APIS) proteins, typically encoded by phages, prophages, and plasmids, inhibit prokaryotic immune systems (e.g. restriction modification, toxin-antitoxin, CRISPR-Cas).",
                "Yan et al. (dbAPIS) explicitly list toxin-antitoxin inhibitors among anti-prokaryotic immune systems.",
            ),
        ),
        discussion={
            "discussion_id": "anti-ta-mechanism-diversity",
            "prompt": "Separate surrogate RNA/protein antitoxin mimicry from host protease inhibition (e.g., gp4.5/RexB/PinA).",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "EVADES groups 12 TA-targeting ADPs across bacterial and archaeal viruses "
                "(targeting DarTG, RnlAB, LsoAB, MazEF, Phd-Doc, ToxIN, SanaTA, ShosTA, and "
                "CapRel). Some act as direct surrogate antitoxins (Dmd, ADG.17), whereas others "
                "stabilize host antitoxins by inhibiting Lon/ClpP proteases (T7 gp4.5, lambda RexB)."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        priority="HIGH",
        observation="Fourth-largest EVADES target family (12 rows across 12 DOIs).",
    ),
    TraitSpec(
        identifier="traitmech:000756",
        proposed_metpo_id="METPO:1068920",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_brex_system",
        category="GENOMICS",
        label="anti-BREX system",
        definition=(
            "An anti-defense system in which a bacteriophage or mobile genetic element encodes "
            "inhibitors—such as the DNA mimic Ocr sequestering BrxX, the BrxC-ATPase disruptor "
            "OrbA, or S-adenosylmethionine-depleting SAM lyase—that neutralize bacterial "
            "bacteriophage exclusion (BREX) immunity."
        ),
        definition_source="DOI:10.1016/j.celrep.2023.112972",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-BREX", "EXACT_SYNONYM", "DOI:10.1016/j.celrep.2023.112972"),
        ),
        evidence=(
            (
                "DOI:10.1016/j.celrep.2023.112972",
                (
                    "We show that SAMase also allows T3 to evade the BREX defense. Although SAM "
                    "depletion weakly affects BREX methylation, it completely inhibits the "
                    "defensive function of BREX, suggesting that SAM could be a co-factor for "
                    "BREX-mediated exclusion of phage DNA, similar to its anti-defense role in "
                    "type I R-M."
                ),
                "Andriianov et al. show phage T3 SAM lyase neutralizes BREX via SAM cleavage and MetK inhibition.",
            ),
            (
                "DOI:10.1128/jb.00206-24",
                (
                    "Here, we determine that OrbA inhibits BREX using a unique mechanism from "
                    "known BREX inhibitors by directly binding to the BREX component BrxC."
                ),
                "Establishes vibriophage ICP1 OrbA as a direct inhibitor of the BREX BrxC ATPase.",
            ),
            (
                "DOI:10.1038/s41467-025-57006-2",
                (
                    "Finally, we present a cryoEM structure of BrxX bound to a phage-encoded "
                    "inhibitor Ocr that sequesters BrxX in an inactive dimeric form."
                ),
                "Resolves structural sequestration of BREX BrxX methyltransferase by phage T7 Ocr.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:10759",
                "Enterobacteria phage T3",
                "DOI:10.1016/j.celrep.2023.112972",
                (
                    "Enterobacteria phage T3 encodes SAM lyase (SAMase) to overcome host BREX "
                    "and Type I RM defenses."
                ),
            ),
            (
                "NCBITaxon:979525",
                "Vibrio phage ICP1",
                "DOI:10.1128/jb.00206-24",
                (
                    "Vibrio phage ICP1 encodes OrbA, which binds BrxC to abrogate SXT-encoded "
                    "BREX defense in Vibrio cholerae."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_brex_system",
            label="anti-BREX system",
            identifier="traitmech:000756",
            title="Anti-BREX loci disable BREX complex subunits or deplete its SAM cofactor",
            description=(
                "System-level sketch linking anti-BREX loci to disruption of BREX subunits "
                "(BrxX, BrxC) or depletion of its SAM cofactor."
            ),
            scope_notes=(
                "Covers EVADES BREX-targeting ADPs with experimentally resolved mechanisms "
                "(Ocr, OrbA, T3 SAM lyase); uncharacterized screening hits (orf46, orf72) "
                "remain excluded as mechanistic exemplars."
            ),
            locus_label="anti-BREX locus",
            locus_desc="Phage gene encoding a BREX subunit inhibitor (Ocr, OrbA) or SAM-depleting enzyme (SAM lyase).",
            process_id="anti_brex_defense_disruption",
            process_label="inactivation of host BREX antiphage immunity",
            process_desc="Sequestration of BrxX, disruption of BrxC multimerization, or depletion of S-adenosylmethionine cofactor.",
            target_node=_node(
                "brex_system_trait",
                "BREX system",
                "TRAIT",
                "Possession of a genome-encoded BREX (bacteriophage exclusion) defense system.",
                "traitmech:000210",
            ),
            ev_locus_to_process=(
                "DOI:10.1128/jb.00206-24",
                "Furthermore, we find that OrbA binding disrupts BrxC-BrxC interactions.",
                "Oshiro et al. show phage OrbA directly disrupts BrxC subunit assembly.",
            ),
            ev_process_to_target=(
                "DOI:10.1016/j.celrep.2023.112972",
                "The anti-BREX activity of T3 SAMase is mediated not just by enzymatic degradation of SAM but also by direct inhibition of MetK, the host SAM synthase.",
                "Andriianov et al. show SAM depletion and MetK inhibition abolish BREX defense activity.",
            ),
            ev_process_to_trait=(
                "DOI:10.1038/s41467-025-57006-2",
                "Finally, we present a cryoEM structure of BrxX bound to a phage-encoded inhibitor Ocr that sequesters BrxX in an inactive dimeric form.",
                "Drobiazko et al. link BrxX sequestration directly to anti-BREX immune evasion.",
            ),
            ev_isa=(
                "DOI:10.1016/j.celrep.2023.112972",
                "Although SAM depletion weakly affects BREX methylation, it completely inhibits the defensive function of BREX, suggesting that SAM could be a co-factor for BREX-mediated exclusion of phage DNA, similar to its anti-defense role in type I R-M.",
                "Andriianov et al. classify anti-BREX counteraction as an anti-defense mechanism parallel to anti-RM.",
            ),
        ),
        discussion={
            "discussion_id": "anti-brex-allele-specificity",
            "prompt": "Document BREX allele specificity (e.g., OrbA active on VchInd5 but not VchBan9 BrxC).",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Anti-BREX inhibitors differ in breadth: Ocr and SAMase act across Type I BREX "
                "and RM, whereas OrbA is specific to VchInd5-type BrxC and fails against "
                "divergent VchBan9 BrxC (DOI:10.1128/jb.00206-24)."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES BREX target family (5 rows across 9 DOIs; 3 with resolved MoAs).",
    ),
    TraitSpec(
        identifier="traitmech:000757",
        proposed_metpo_id="METPO:1068921",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_gabija_system",
        category="GENOMICS",
        label="anti-Gabija system",
        definition=(
            "An anti-defense system in which a bacteriophage or mobile genetic element encodes "
            "Gabija anti-defense proteins (such as Gad1, which forms an octameric web encasing "
            "the GajAB complex, or Gad2) that inhibit bacterial Gabija antiphage DNA-cleavage "
            "immunity."
        ),
        definition_source="DOI:10.1038/s41586-023-06869-w",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-Gabija", "EXACT_SYNONYM", "DOI:10.1038/s41586-023-06869-w"),
            ("Gad system", "RELATED_SYNONYM", "DOI:10.1038/s41586-023-06855-2"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41586-023-06869-w",
                (
                    "We show that the anti-Gabija protein Gad1 blocks the ability of the Gabija "
                    "defence complex to cleave phage-derived DNA."
                ),
                "Yirmiya et al. discovered Gad1 and Gad2 inhibiting bacterial Gabija defense across diverse phages.",
            ),
            (
                "DOI:10.1038/s41586-023-06855-2",
                (
                    "A cryo-EM structure of the virally inhibited state shows that Gad1 forms an "
                    "octameric web that encases the GajAB complex and inhibits DNA recognition "
                    "and cleavage."
                ),
                "Antine et al. solved the cryo-EM mechanism of Gad1 encasing the 4:4 GajAB complex.",
            ),
            (
                REV2026_DOI,
                (
                    "The phage defence protein Gad1 forms an octamer web that wraps around the "
                    "complex of the Gabija APS."
                ),
                "2026 review confirms Gad1 octameric-web inhibition of Gabija.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:10736",
                "Bacillus phage phi3T",
                "DOI:10.1038/s41586-023-06855-2",
                (
                    "Antine et al. (PMC10781630) and EVADES (GenBank KY030782.1, NCBI-resolved "
                    "to Bacillus phage phi3T) establish Bacillus phage phi3T as the source of "
                    "Gad1, which encases the Gabija GajAB complex as an octameric web."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_gabija_system",
            label="anti-Gabija system",
            identifier="traitmech:000757",
            title="Anti-Gabija proteins encase and disable the GajAB endonuclease complex",
            description=(
                "System-level sketch linking anti-Gabija loci (gad1, gad2) to inhibition of "
                "GajAB DNA recognition/cleavage and anti-Gabija system possession."
            ),
            scope_notes=(
                "Covers EVADES Gabija-targeting ADPs Gad1 (resolved octameric-web mechanism) and "
                "Gad2 (mechanism still unresolved)."
            ),
            locus_label="anti-Gabija (gad) locus",
            locus_desc="Phage gene encoding a Gabija anti-defense protein such as Gad1 or Gad2.",
            process_id="anti_gabija_gajab_inactivation",
            process_label="inactivation of the bacterial Gabija GajAB complex",
            process_desc="Binding and steric encasement of the GajAB supramolecular complex to block phage DNA recognition and cleavage.",
            target_node=_node(
                "gabija_system_trait",
                "Gabija system",
                "TRAIT",
                "Possession of a genome-encoded Gabija GajAB antiphage defense system.",
                "traitmech:000215",
            ),
            ev_locus_to_process=(
                "DOI:10.1038/s41586-023-06855-2",
                "We show that a phage-encoded protein, Gabija anti-defence 1 (Gad1), directly binds to the Gabija GajAB complex and inactivates defence.",
                "Antine et al. link Gad1 binding directly to GajAB complex inactivation.",
            ),
            ev_process_to_target=(
                "DOI:10.1038/s41586-023-06869-w",
                "We show that the anti-Gabija protein Gad1 blocks the ability of the Gabija defence complex to cleave phage-derived DNA.",
                "Yirmiya et al. demonstrate blockade of Gabija phage-DNA cleavage.",
            ),
            ev_process_to_trait=(
                "DOI:10.1038/s41586-023-06855-2",
                "Our results reveal the structural basis of assembly of the Gabija anti-phage defence complex and define a unique mechanism of viral immune evasion.",
                "Antine et al. establish Gad1-mediated inactivation as a viral immune evasion mechanism.",
            ),
            ev_isa=(
                "DOI:10.1038/s41586-023-06869-w",
                "Here we analysed groups of closely related Bacillus phages that showed differential sensitivity to bacterial defence systems, and discovered four distinct families of anti-defence proteins that inhibit the Gabija, Thoeris and Hachiman systems.",
                "Yirmiya et al. classify Gabija inhibitors as phage anti-defense systems.",
            ),
        ),
        discussion={
            "discussion_id": "anti-gabija-gad2-mechanism-and-exemplars",
            "prompt": "Resolve Gad2 molecular mechanism and curate UniProt protein_examples for Gad1/Gad2.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Gad1 (Bacillus phage phi3T, KY030782.1, NCBITaxon:10736) acts via an octameric "
                "web encasing GajAB, whereas Gad2's molecular mechanism remains uncharacterized "
                "in EVADES. Taxon-paired UniProt protein_examples remain future curation work."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES Gabija target family (gad1, gad2 across 2 Nature 2024 papers).",
    ),
    TraitSpec(
        identifier="traitmech:000758",
        proposed_metpo_id="METPO:1068922",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_retron_system",
        category="GENOMICS",
        label="anti-Retron system",
        definition=(
            "An anti-defense system in which a bacteriophage or prophage encodes factors—such "
            "as direct retron-effector blockers (e.g., prophage RcaT blockers), msDNA/ncRNA-"
            "degrading nucleases (Rad), defense-inactivating kinases (T7K), or replenishing "
            "phage tRNAs—that neutralize bacterial retron antiphage defense systems."
        ),
        definition_source="DOI:10.1038/s41586-022-05091-4",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-retron", "RELATED_SYNONYM", "DOI:10.1038/s41467-024-53789-y"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41586-022-05091-4",
                (
                    "By contrast, prophage proteins circumvent retrons by directly blocking "
                    "RcaT."
                ),
                "Bobonis et al. demonstrated prophage-encoded blockers (including RacC) directly inhibiting Retron-Sen2 RcaT.",
            ),
            (
                "DOI:10.1038/s41467-024-53789-y",
                (
                    "The genomes of T5 phages that evade retron-Eco7 include a tRNA-rich region, "
                    "including a highly expressed tRNATyr gene, which confers protection against "
                    "retron-Eco7."
                ),
                "Demonstrates phage T5 tRNA-Tyr replenishment evading Retron-Eco7 effector tRNA degradation.",
            ),
            (
                "DOI:10.1038/s41586-026-10934-5",
                (
                    "We provide mechanistic insights into how T7K weakens DNA-containing "
                    "Retron-Eco9 through specific phosphorylation events, with single "
                    "phosphomimetic mutations in key sites of the toxin abolishing defence."
                ),
                "Establishes direct phosphorylation inactivation of Retron-Eco9 by phage T7 kinase (T7K).",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2695836",
                "Escherichia phage T5",
                "DOI:10.1038/s41467-024-53789-y",
                (
                    "Escherichia phage T5 evades Retron-Eco7 via a highly expressed phage "
                    "tRNA-Tyr gene."
                ),
            ),
            (
                "NCBITaxon:10760",
                "Escherichia phage T7",
                "DOI:10.1038/s41586-026-10934-5",
                (
                    "Escherichia phage T7 disarms DNA-containing Retron-Eco9 through "
                    "T7K-mediated phosphorylation."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_retron_system",
            label="anti-Retron system",
            identifier="traitmech:000758",
            title="Anti-Retron loci disable retron effectors, msDNA, or depleted host tRNAs",
            description=(
                "System-level sketch linking anti-Retron loci to inhibition or bypass of "
                "bacterial retron defense systems."
            ),
            scope_notes=(
                "Covers EVADES Retron-targeting ADPs (RacC, Rad, T7K, U56) plus phage tRNA "
                "replenishment against Retron-Eco7; mechanisms vary by retron effector class."
            ),
            locus_label="anti-Retron locus",
            locus_desc="Phage or prophage gene or tRNA locus counteracting bacterial retron defense systems.",
            process_id="anti_retron_defense_evasion",
            process_label="neutralization or bypass of bacterial retron defense",
            process_desc="Direct inhibition or phosphorylation of retron toxins, degradation of retron msDNA/ncRNA, or replenishment of cleaved tRNAs.",
            target_node=_node(
                "retron_system_trait",
                "Retron system",
                "TRAIT",
                "Possession of a genome-encoded bacterial retron antiphage defense system.",
                "traitmech:000235",
            ),
            ev_locus_to_process=(
                "DOI:10.1038/s41586-026-10934-5",
                "We provide mechanistic insights into how T7K weakens DNA-containing Retron-Eco9 through specific phosphorylation events, with single phosphomimetic mutations in key sites of the toxin abolishing defence.",
                "Bartolec et al. demonstrate T7K phosphorylation disabling Retron-Eco9.",
            ),
            ev_process_to_target=(
                "DOI:10.1038/s41586-022-05091-4",
                "By contrast, prophage proteins circumvent retrons by directly blocking RcaT.",
                "Bobonis et al. show prophage anti-retron proteins block the RcaT toxin effector.",
            ),
            ev_process_to_trait=(
                "DOI:10.1038/s41467-024-53789-y",
                "Here, we show that some phages can evade retrons and other defense systems by producing specific tRNAs.",
                "Azam et al. confirm phage evasion of bacterial retron immunity.",
            ),
            ev_isa=(
                "DOI:10.1038/s41467-024-53789-y",
                "Here, we show that some phages can evade retrons and other defense systems by producing specific tRNAs.",
                "Azam et al. classify retron evasion alongside other phage anti-defense systems.",
            ),
        ),
        discussion={
            "discussion_id": "anti-retron-effector-diversity",
            "prompt": "Resolve uncharacterized anti-retron mechanisms (U56, Enki) as structural evidence emerges.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Bacterial retrons deploy diverse effectors (RcaT, NADases, tRNases, OLD "
                "nucleases), so phage anti-retron systems act by equally diverse mechanisms "
                "(direct effector blockade, phosphorylation, msDNA degradation, or tRNA "
                "replenishment). EVADES entries u56 and enki lack confirmed molecular MoAs."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES Retron target family (5 rows across 6 DOIs).",
    ),
    TraitSpec(
        identifier="traitmech:000759",
        proposed_metpo_id="METPO:1068923",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_recbcd_system",
        category="GENOMICS",
        label="anti-RecBCD system",
        definition=(
            "An anti-defense system in which a bacteriophage encodes proteins—such as DNA "
            "mimics (lambda Gam, T7 gp5.9) or RecC-reprogramming factors (P22 Abc2)—that "
            "inhibit or co-opt the bacterial RecBCD helicase-nuclease complex to prevent "
            "degradation of linear viral DNA."
        ),
        definition_source="DOI:10.7554/eLife.83409",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-RecBCD", "EXACT_SYNONYM", "DOI:10.1006/jmbi.1999.3486"),
        ),
        evidence=(
            (
                "DOI:10.7554/eLife.83409",
                (
                    "Gp5.9 completely inhibits RecBCD by preventing it from binding to DNA. The "
                    "RecBCD-gp5.9 structure shows that gp5.9 acts by substrate mimicry, binding "
                    "predominantly to the RecB arm domain and competing sterically for the DNA "
                    "binding site."
                ),
                "Wilkinson et al. structurally resolved T7 gp5.9 inhibition and P22 Abc2 reprogramming of RecBCD.",
            ),
            (
                "DOI:10.1073/pnas.70.8.2215",
                (
                    "We report here experiments that define the inhibitor as the protein product "
                    "of the gam gene (\"gamma-protein\") and that characterize the inhibition "
                    "reaction with highly purified preparations of gamma-protein and RecBC DNase."
                ),
                "Sakaki et al. biochemically established bacteriophage lambda Gam as an inhibitor of host RecBC(D).",
            ),
            (
                "DOI:10.1006/jmbi.1999.3486",
                (
                    "These results are discussed in terms of a model in which Abc2 converts the "
                    "RecBCD exonuclease for use in the P22 phage recombination pathway. This "
                    "mechanism of P22-mediated recombination distinguishes it from phage lambda "
                    "recombination, in which the phage recombination system (Red) and its "
                    "anti-RecBCD function (Gam) work independently."
                ),
                "Murphy contrasts phage P22 Abc2 modification of RecBCD with phage lambda anti-RecBCD Gam.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2681611",
                "Escherichia phage Lambda",
                "DOI:10.1073/pnas.70.8.2215",
                (
                    "Escherichia phage Lambda encodes the Gam DNA-mimic inhibitor of host "
                    "RecBCD."
                ),
            ),
            (
                "NCBITaxon:10760",
                "Escherichia phage T7",
                "DOI:10.7554/eLife.83409",
                (
                    "Escherichia phage T7 encodes the coiled-coil DNA mimic gp5.9 inhibiting "
                    "RecBCD."
                ),
            ),
            (
                "NCBITaxon:2908168",
                "Salmonella phage P22",
                "DOI:10.1006/jmbi.1999.3486",
                (
                    "Salmonella phage P22 encodes Abc2, which binds RecC to reprogram host "
                    "RecBCD."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_recbcd_system",
            label="anti-RecBCD system",
            identifier="traitmech:000759",
            title="Anti-RecBCD proteins inhibit or co-opt the host RecBCD nuclease complex",
            description=(
                "System-level sketch linking phage anti-RecBCD loci (gam, gp5.9, abc2) to "
                "inhibition or reprogramming of host RecBCD-mediated phage defense."
            ),
            scope_notes=(
                "Covers EVADES RecBCD-targeting ADPs (Gam, gp5.9, Abc2, Abc1); note that Gam "
                "also triggers secondary host guards such as Retron-Ec48 and P2 OLD."
            ),
            locus_label="anti-RecBCD locus",
            locus_desc="Phage gene encoding a RecBCD inhibitor or modulator such as lambda gam, T7 gene 5.9, or P22 abc2.",
            process_id="anti_recbcd_complex_modulation",
            process_label="inhibition or co-option of host RecBCD complex",
            process_desc="Steric DNA-mimic blockade (Gam, gp5.9) or RecC-binding reprogramming (Abc2) preventing destructive RecBCD exonuclease digestion.",
            target_node=_node(
                "recbcd_mediated_phage_defense_trait",
                "RecBCD-mediated phage defense",
                "TRAIT",
                "Physiological antiviral defense mediated by bacterial RecBCD degradation of invading phage DNA.",
                "traitmech:000741",
            ),
            ev_locus_to_process=(
                "DOI:10.7554/eLife.83409",
                "Here, we present biochemical and structural analysis of two phage proteins, gp5.9 and Abc2, which target the DNA break resection complex RecBCD. These exemplify two contrasting mechanisms for control of DNA break repair in which the RecBCD complex is either inhibited or co-opted for the benefit of the invading phage.",
                "Wilkinson et al. distinguish direct inhibition (gp5.9) and co-option (Abc2) of RecBCD.",
            ),
            ev_process_to_target=(
                "DOI:10.1073/pnas.70.8.2215",
                "For biochemical characterization, the gamma-protein has been purified more than 800-fold. This highly purified preparation inhibited all of the known catalytic activities associated with the RecBC enzyme, but exhibited no detectable DNase or ATPase activities by itself.",
                "Sakaki et al. demonstrate full inhibition of host RecBC catalytic activities by Gam.",
            ),
            ev_process_to_trait=(
                "DOI:10.1006/jmbi.1999.3486",
                "Bacteriophage P22 Abc2 protein binds to the RecBCD enzyme from Escherichia coli to promote phage growth and recombination.",
                "Murphy connects RecBCD-targeting phage proteins to productive phage growth.",
            ),
            ev_isa=(
                "DOI:10.7554/eLife.83409",
                "Following infection of bacterial cells, bacteriophage modulate double-stranded DNA break repair pathways to protect themselves from host immunity systems and prioritise their own recombinases. Here, we present biochemical and structural analysis of two phage proteins, gp5.9 and Abc2, which target the DNA break resection complex RecBCD.",
                "Wilkinson et al. place RecBCD-targeting phage proteins among viral countermeasures against host immunity systems.",
            ),
        ),
        discussion={
            "discussion_id": "anti-recbcd-guard-triggering",
            "prompt": "Document secondary defense-guard triggering by RecBCD inhibitors.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "As highlighted in EVADES (DOI:10.1002/pro.70888, DOI:10.26508/lsa.202603724), "
                "phage anti-RecBCD inhibitors such as lambda Gam and T7 gp5.9 act as molecular "
                "triggers for guard immunity systems including Retron-Ec48, Retron-Se72, and "
                "OLD nuclease."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES RecBCD target family (gam, gp5_9, abc1, abc2 across 5 DOIs).",
    ),
    TraitSpec(
        identifier="traitmech:000760",
        proposed_metpo_id="METPO:1068924",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_sos_response_system",
        category="GENOMICS",
        label="anti-SOS response system",
        definition=(
            "An anti-defense system in which a conjugative plasmid or temperate bacteriophage "
            "encodes inhibitors (such as plasmid PsiB or prophage AriS) that bind RecA or "
            "suppress RecA-dependent activation of the host bacterial SOS response during "
            "conjugative ssDNA transfer or prophage maintenance."
        ),
        definition_source="DOI:10.1016/j.molcel.2009.07.026",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-SOS system", "RELATED_SYNONYM", "DOI:10.1111/j.1365-2958.1992.tb01539.x"),
            ("plasmid SOS inhibition system", "RELATED_SYNONYM", "DOI:10.1016/j.molcel.2009.07.026"),
        ),
        evidence=(
            (
                "DOI:10.1016/j.molcel.2009.07.026",
                (
                    "The potentially deleterious SOS response, which is normally triggered by the "
                    "appearance of single-stranded DNA, is suppressed in the recipient cell by a "
                    "conjugative plasmid system centered on the product of the psiB gene."
                ),
                "Petrova et al. established that plasmid PsiB binds free RecA in solution to impede RecA filament formation and SOS activation.",
            ),
            (
                "DOI:10.1111/j.1365-2958.1992.tb01539.x",
                (
                    "PsiB, an anti-SOS protein, shown previously to prevent activation of RecA "
                    "protein, was purified from the crude extract of PsiB overproducing cells."
                ),
                "Bagdasarian et al. showed transient zygotic PsiB expression by the F plasmid suppressing host SOS during conjugation.",
            ),
            (
                "DOI:10.1016/j.celrep.2022.110723",
                (
                    "AriS is a two-domain protein that possesses two distinct activities, one "
                    "regulating the genes of its encoding phage and the other downregulating the "
                    "bacterial SOS response."
                ),
                "Demonstrates prophage-encoded AriS in Listeria monocytogenes suppressing bacterial SOS-driven prophage induction.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:562",
                "Escherichia coli",
                "DOI:10.1111/j.1365-2958.1992.tb01539.x",
                (
                    "Conjugative plasmids F and R6-5 in Escherichia coli encode the anti-SOS "
                    "protein PsiB during conjugative transfer."
                ),
            ),
            (
                "NCBITaxon:1639",
                "Listeria monocytogenes",
                "DOI:10.1016/j.celrep.2022.110723",
                (
                    "Prophages in Listeria monocytogenes 10403S encode AriS, which downregulates "
                    "the host bacterial SOS response."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_sos_response_system",
            label="anti-SOS response system",
            identifier="traitmech:000760",
            title="Plasmid and prophage anti-SOS systems suppress RecA-mediated SOS activation",
            description=(
                "System-level sketch linking plasmid psiB and prophage ariS loci to suppression "
                "of the host bacterial SOS response."
            ),
            scope_notes=(
                "Covers EVADES 'SOS stress response' target family (PsiB, PsiA, AriS) across "
                "conjugative plasmids and temperate prophages."
            ),
            locus_label="anti-SOS locus (psiB or ariS)",
            locus_desc="Conjugative-plasmid or temperate-prophage gene encoding an inhibitor of RecA-driven host SOS activation.",
            process_id="mge_suppression_of_host_sos_response",
            process_label="suppression of RecA-dependent host SOS response",
            process_desc="Sequestration of free RecA (PsiB) or downregulation of SOS activation (AriS) during MGE transfer or lysogeny.",
            target_node=_node(
                "sos_response_trait",
                "SOS response",
                "TRAIT",
                "Inducible bacterial DNA-damage stress response mediated by RecA and LexA.",
                "traitmech:000207",
            ),
            ev_locus_to_process=(
                "DOI:10.1016/j.molcel.2009.07.026",
                "The RecA-PsiB complex impedes formation of RecA nucleoprotein filaments on DNA.",
                "Petrova et al. link PsiB binding of free RecA to blockade of RecA nucleoprotein filament assembly.",
            ),
            ev_process_to_target=(
                "DOI:10.1016/j.molcel.2009.07.026",
                "The F plasmid PsiB protein inhibits all activities of the RecA protein, including DNA binding, DNA strand exchange, and LexA protein cleavage.",
                "Petrova et al. show PsiB blocks LexA cleavage and SOS induction.",
            ),
            ev_process_to_trait=(
                "DOI:10.1111/j.1365-2958.1992.tb01539.x",
                "PsiB protein, when overproduced, may interfere with RecA protein at chromosomal single-stranded DNA sites generated by discontinuous DNA replication, thus causing an SOS inhibitory phenotype.",
                "Bagdasarian et al. connect PsiB expression to the anti-SOS phenotype.",
            ),
            ev_isa=(
                "DOI:10.1016/j.molcel.2009.07.026",
                "The potentially deleterious SOS response, which is normally triggered by the appearance of single-stranded DNA, is suppressed in the recipient cell by a conjugative plasmid system centered on the product of the psiB gene.",
                "Petrova et al. classify plasmid psiB SOS suppression as a mobile-genetic-element anti-defense system.",
            ),
            target_predicate="suppresses",
        ),
        discussion={
            "discussion_id": "anti-sos-psia-mechanism-gap",
            "prompt": "Clarify PsiA role relative to PsiB and RecA inhibition.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "EVADES lists psia alongside psib and aris under 'SOS stress response', but "
                "PsiA's molecular mechanism remains uncharacterized (MoA: unknown in EVADES)."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES 'SOS stress response' target family (psib, psia, aris across 4 DOIs).",
    ),
    TraitSpec(
        identifier="traitmech:000761",
        proposed_metpo_id="METPO:1068925",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_pycsar_system",
        category="GENOMICS",
        label="anti-Pycsar system",
        definition=(
            "An anti-defense system in which a bacteriophage encodes cyclic-pyrimidine "
            "phosphodiesterases (such as Apyc1) or signal-sequestering sponges that degrade "
            "or sequester cCMP and cUMP second messengers to neutralize bacterial Pycsar "
            "antiphage immunity."
        ),
        definition_source="DOI:10.1038/s41586-022-04716-y",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-Pycsar", "EXACT_SYNONYM", "DOI:10.1038/s41586-022-04716-y"),
            ("Apyc system", "RELATED_SYNONYM", "DOI:10.1016/j.tibs.2023.05.013"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41586-022-04716-y",
                (
                    "Structures of Apyc1 reveal a metal-dependent cyclic NMP phosphodiesterase "
                    "that uses relaxed specificity to target Pycsar cyclic pyrimidine "
                    "mononucleotide signals."
                ),
                "Hobbs et al. discovered Apyc1 from Bacillus phage SBSphiJ and resolved its cyclic-pyrimidine PDE mechanism.",
            ),
            (
                "DOI:10.1016/j.tibs.2023.05.013",
                (
                    "In bacteria, cCMP and cUMP have a key role in defense against infection "
                    "with bacterial viruses. Bacteriophages encode phosphodiesterases (PDEs; "
                    "'nucleases'; Apyc1), which cleave cCMP/cUMP, counteracting this defense."
                ),
                "Seifert and Bugert review phage Apyc1 cCMP/cUMP phosphodiesterases countering bacterial Pycsar defense.",
            ),
            (
                ADF_DOI,
                (
                    "Evolutionary analysis and biochemical experiments revealed that Apyc1 "
                    "likely originated in bacteria to regulate cyclic nucleotide (cNMP) "
                    "signaling, but phage co-opted Apyc1 to overcome cNMP-utilizing defenses."
                ),
                "Tesson et al. demonstrate bacterial origin and phage co-option of Apyc1.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2045370",
                "Bacillus phage SBSphiJ",
                "DOI:10.1038/s41586-022-04716-y",
                (
                    "Bacillus phage SBSphiJ encodes the founding anti-Pycsar cyclic NMP "
                    "phosphodiesterase Apyc1."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_pycsar_system",
            label="anti-Pycsar system",
            identifier="traitmech:000761",
            title="Anti-Pycsar phosphodiesterases cleave cCMP/cUMP signals to block Pycsar",
            description=(
                "System-level sketch linking anti-Pycsar loci (apyc1) to cyclic pyrimidine "
                "mononucleotide cleavage and inhibition of Pycsar immunity."
            ),
            scope_notes=(
                "Models EVADES Pycsar target family (apyc1); also encompasses sponge-based "
                "Pycsar neutralization noted in 2026 review literature."
            ),
            locus_label="anti-Pycsar (apyc1) locus",
            locus_desc="Phage gene encoding a cyclic pyrimidine mononucleotide phosphodiesterase or sponge countering Pycsar.",
            process_id="anti_pycsar_cnmp_signal_degradation",
            process_label="cleavage of Pycsar cyclic pyrimidine signals (cCMP/cUMP)",
            process_desc="Metal-dependent phosphodiesterase hydrolysis of cCMP and cUMP second messengers to prevent Pycsar effector activation.",
            target_node=_node(
                "pycsar_system_trait",
                "Pycsar system",
                "TRAIT",
                "Possession of a genome-encoded Pycsar pyrimidine-cyclase antiphage defense system.",
                "traitmech:000236",
            ),
            ev_locus_to_process=(
                "DOI:10.1016/j.tibs.2023.05.013",
                "In bacteria, cCMP and cUMP have a key role in defense against infection with bacterial viruses. Bacteriophages encode phosphodiesterases (PDEs; 'nucleases'; Apyc1), which cleave cCMP/cUMP, counteracting this defense.",
                "Seifert and Bugert link Apyc1 directly to cCMP/cUMP hydrolysis.",
            ),
            ev_process_to_target=(
                "DOI:10.1038/s41586-022-04716-y",
                "We show that Acb1 and Apyc1 block downstream effector activation and protect from CBASS and Pycsar defence in vivo.",
                "Hobbs et al. show Apyc1 blocks downstream Pycsar effector activation in vivo.",
            ),
            ev_process_to_trait=(
                "DOI:10.1038/s41586-022-04716-y",
                "Active Acb1 and Apyc1 enzymes are conserved in phylogenetically diverse phages, demonstrating that cleavage of host cyclic nucleotide signals is a key strategy of immune evasion in phage biology.",
                "Hobbs et al. establish Apyc1 as a conserved phage anti-Pycsar immune evasion strategy.",
            ),
            ev_isa=(
                ADF_DOI,
                "Evolutionary analysis and biochemical experiments revealed that Apyc1 likely originated in bacteria to regulate cyclic nucleotide (cNMP) signaling, but phage co-opted Apyc1 to overcome cNMP-utilizing defenses.",
                "Tesson et al. (AntiDefenseFinder) classify Apyc1 among phage anti-defense systems.",
            ),
        ),
        discussion={
            "discussion_id": "anti-pycsar-bacterial-homologs-and-evades-anomaly",
            "prompt": "Distinguish bacterial cNMP-signaling Apyc1 homologs from phage-borne anti-Pycsar loci and note EVADES metadata error.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Tesson et al. (DOI:10.1093/nar/gkae1171) showed that >80% of Apyc1 homologs "
                "reside in non-mobile bacterial genomic regions regulating bacterial cNMP "
                "signaling, while phages co-opted Apyc1 for anti-Pycsar defense. Also note that "
                "EVADES metadata.tsv erroneously sets Defence subtype of apyc1 to 'E. coli "
                "KTE188 type III CBASS' while setting Defences='Pycsar'."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES Pycsar target family (apyc1) backed by Nature 2022, TiBS 2023, and NAR 2025.",
    ),
    TraitSpec(
        identifier="traitmech:000762",
        proposed_metpo_id="METPO:1068926",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_dsr_system",
        category="GENOMICS",
        label="anti-DSR system",
        definition=(
            "An anti-defense system in which a bacteriophage encodes either direct DSR2 "
            "inhibitors (such as DSAD1, which competes with phage tail tube protein binding to "
            "prevent SIR2 NADase activation) or NAD+ reconstitution enzymes (NARP1/NARP2) that "
            "overcome bacterial defense-associated sirtuin (DSR) antiphage immunity."
        ),
        definition_source="DOI:10.1038/s41564-022-01207-8",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-DSR2 system", "RELATED_SYNONYM", "DOI:10.1038/s41564-022-01207-8"),
            ("DSAD1 anti-defense", "RELATED_SYNONYM", "DOI:10.1038/s41467-024-48291-4"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41564-022-01207-8",
                (
                    "Using a phage mating methodology that promotes genetic exchange between "
                    "pairs of DSR2-sensitive and DSR2-resistant phages, we further show that "
                    "some phages express anti-DSR2 proteins that bind and repress DSR2."
                ),
                "Garb et al. discovered phage anti-DSR2 proteins (DSAD1) binding and repressing Bacillus subtilis DSR2.",
            ),
            (
                "DOI:10.1038/s41467-024-48291-4",
                (
                    "DSR2 recognizes phage tail tube proteins and induces abortive infection by "
                    "depleting intracellular NAD+, a process that is counteracted by another "
                    "phage-encoded protein, DSR Anti Defense 1 (DSAD1)."
                ),
                "Huang et al. resolve cryo-EM competitive inhibition of DSR2 NADase activation by DSAD1.",
            ),
            (
                "DOI:10.1038/s41467-024-50410-0",
                (
                    "The enzymatic activity of DSR2 is triggered by the SPR phage tail tube "
                    "protein (TTP), while suppressed by the SPbeta phage-encoded DSAD1 protein, "
                    "enabling phages to evade the host defense."
                ),
                "Wang et al. structurally establish SPbeta phage DSAD1 competing with tail tube protein at the DSR2 regulatory cavity.",
            ),
            (
                "DOI:10.1038/s41586-024-07986-w",
                (
                    "Phages encoding NARP1 can overcome a diverse set of defence systems, "
                    "including Thoeris, DSR1, DSR2, SIR2-HerA and SEFIR, all of which deplete "
                    "NAD+ as part of their defensive mechanism."
                ),
                "Osterman et al. demonstrate metabolic NAD+ reconstitution countering both DSR1 and DSR2.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2932878",
                "Bacillus phage SPBc2",
                "DOI:10.1038/s41467-024-50410-0",
                (
                    "Bacillus phage SPbeta (SPBc2) encodes DSAD1, which binds the C-terminal "
                    "regulatory cavity of DSR2 to block tail-tube activation."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_dsr_system",
            label="anti-DSR system",
            identifier="traitmech:000762",
            title="Anti-DSR systems repress DSR2 NADase activation or rebuild depleted NAD+",
            description=(
                "System-level sketch linking anti-DSR loci (dsad1, NARP1/NARP2) to inhibition "
                "or metabolic bypass of bacterial DSR immunity."
            ),
            scope_notes=(
                "Covers EVADES DSR-targeting rows (dsad1 direct inhibitor + NARP1/NARP2 "
                "metabolic bypass pathways)."
            ),
            locus_label="anti-DSR locus",
            locus_desc="Phage gene or pathway encoding a direct DSR2 repressor (DSAD1) or NAD+ salvage enzymes.",
            process_id="anti_dsr_nadase_neutralization",
            process_label="repression or metabolic bypass of bacterial DSR NADase defense",
            process_desc="Competitive/allosteric blockade of DSR2 SIR2 NADase activation by DSAD1 or replenishment of depleted cellular NAD+.",
            target_node=_node(
                "dsr_system_trait",
                "Dsr system",
                "TRAIT",
                "Possession of a genome-encoded bacterial defense-associated sirtuin (DSR) system.",
                "traitmech:000280",
            ),
            ev_locus_to_process=(
                "DOI:10.1038/s41467-024-48291-4",
                "DSAD1 competes with Tube for binding to DSR2 by occupying an overlapping region, thereby inhibiting DSR2 immunity.",
                "Huang et al. show DSAD1 competes with phage tail tube protein on the DSR2 sensor domain.",
            ),
            ev_process_to_target=(
                "DOI:10.1038/s41564-022-01207-8",
                "Using a phage mating methodology that promotes genetic exchange between pairs of DSR2-sensitive and DSR2-resistant phages, we further show that some phages express anti-DSR2 proteins that bind and repress DSR2.",
                "Garb et al. confirm direct repression of DSR2 antiphage activity.",
            ),
            ev_process_to_trait=(
                "DOI:10.1038/s41467-024-50410-0",
                "The enzymatic activity of DSR2 is triggered by the SPR phage tail tube protein (TTP), while suppressed by the SPbeta phage-encoded DSAD1 protein, enabling phages to evade the host defense.",
                "Wang et al. link DSAD1 repression of DSR2 directly to phage immune evasion.",
            ),
            ev_isa=(
                "DOI:10.1038/s41467-024-48291-4",
                "DSR2 recognizes phage tail tube proteins and induces abortive infection by depleting intracellular NAD+, a process that is counteracted by another phage-encoded protein, DSR Anti Defense 1 (DSAD1).",
                "Huang et al. classify DSAD1 as a phage anti-defense system countering DSR2.",
            ),
        ),
        discussion={
            "discussion_id": "anti-dsr-direct-vs-narp-split",
            "prompt": "Keep direct DSR2 repression (DSAD1) linked to metabolic bypass (NARP1/NARP2).",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Both direct binding repression (DSAD1) and downstream metabolite reconstitution "
                "(NARP1/NARP2, traitmech:000748) counter DSR systems in EVADES (5 rows). "
                "Notice Bacillus phage SPbeta resolves in NCBI Taxonomy as Bacillus phage SPBc2 "
                "(NCBITaxon:2932878)."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES DSR target family (dsad1 + NARP1/NARP2, backed by 5 peer-reviewed papers).",
    ),
    TraitSpec(
        identifier="traitmech:000763",
        proposed_metpo_id="METPO:1068927",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_lon_counter_defense_system",
        category="GENOMICS",
        label="anti-Lon counter-defense system",
        definition=(
            "An anti-defense system in which a bacteriophage encodes proteins that either "
            "directly inhibit the host bacterial ATP-dependent Lon protease (such as T4 PinA "
            "or PaoP5 Dap2) or bind and shield essential phage substrates from Lon-mediated "
            "degradation (such as PaoP5 Dap1, acting synergistically with Dap2)."
        ),
        definition_source="DOI:10.1038/s41564-024-01719-5",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-Lon anti-defense system", "RELATED_SYNONYM", "DOI:10.1038/s44318-026-00740-0"),
        ),
        evidence=(
            (
                "DOI:10.1038/s41564-024-01719-5",
                (
                    "Dap1 directly binds to phage HNH endonuclease, prohibiting host "
                    "Lon-mediated HNH degradation and promoting phage genome packaging."
                ),
                "Demonstrates Pseudomonas phage PaoP5 Dap1 shielding viral HNH endonuclease from host Lon proteolysis.",
            ),
            (
                "DOI:10.1038/s44318-026-00740-0",
                (
                    "Finally, Dap2 synergizes with its genomically adjacent partner Dap1, a "
                    "previously identified HNH-binding protein providing partial Lon resistance, "
                    "to completely protect HNH against degradation."
                ),
                "Demonstrates two-component synergistic Dap2+Dap1 neutralization of host Lon antiviral defense.",
            ),
            (
                "DOI:10.1074/jbc.273.1.518",
                (
                    "The properties of PinA in vitro suggest that PinA inhibits protein "
                    "degradation in vivo by forming a tight, reversible complex with Lon "
                    "protease."
                ),
                "Hilliard et al. establish bacteriophage T4 PinA as a direct reversible inhibitor of E. coli Lon protease.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:1716042",
                "Pseudomonas phage PaoP5",
                "DOI:10.1038/s44318-026-00740-0",
                (
                    "Pseudomonas phage PaoP5 encodes the synergistic adjacent counter-defense "
                    "proteins Dap1 and Dap2 neutralizing P. aeruginosa Lon protease."
                ),
            ),
            (
                "NCBITaxon:2681598",
                "Escherichia phage T4",
                "DOI:10.1074/jbc.273.1.518",
                (
                    "Escherichia phage T4 encodes PinA, a specific inhibitor of E. coli "
                    "ATP-dependent Lon protease."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_lon_counter_defense_system",
            label="anti-Lon counter-defense system",
            identifier="traitmech:000763",
            title="Anti-Lon proteins block Lon protease or shield phage substrates",
            description=(
                "System-level sketch linking phage anti-Lon loci (dap1/dap2, pinA) to "
                "protection of viral proteins from host Lon-mediated antiviral defense."
            ),
            scope_notes=(
                "Covers EVADES multicomponent dap1 + dap2 system (PaoP5) and direct Lon "
                "inhibitors such as phage T4 PinA."
            ),
            locus_label="anti-Lon counter-defense locus",
            locus_desc="Phage gene or adjacent gene pair (e.g., dap1/dap2 or pinA) counteracting host Lon proteolysis.",
            process_id="anti_lon_proteolysis_inhibition",
            process_label="inhibition of host Lon-mediated viral protein degradation",
            process_desc="Direct inhibition of host Lon protease (Dap2, PinA) or steric shielding of Lon substrates such as HNH endonuclease (Dap1).",
            target_node=_node(
                "lon_mediated_antiviral_defense_trait",
                "Lon-mediated antiviral defense",
                "TRAIT",
                "Physiological antiviral defense mediated by host Lon protease degradation of viral proteins.",
                "traitmech:000740",
            ),
            ev_locus_to_process=(
                "DOI:10.1038/s44318-026-00740-0",
                "Furthermore, Dap2 also directly binds the host Lon protease to prevent degradation of the phage-encoded HNH endonuclease.",
                "Zhao et al. demonstrate direct Lon binding by Dap2 to prevent phage HNH proteolysis.",
            ),
            ev_process_to_target=(
                "DOI:10.1038/s44318-026-00740-0",
                "Together, these findings reveal a dual-function phage protein that simultaneously modulates bacterial virulence and anti-phage immunity, and showcase a synergistic mechanism for complete neutralization of bacterial defense system against which individual components provide only partial protection.",
                "Zhao et al. show combined Dap1+Dap2 completely neutralizes host Lon antiviral defense.",
            ),
            ev_process_to_trait=(
                "DOI:10.1074/jbc.273.1.518",
                "PinA binds with high affinity to Lon protease (Kd approximately 10 nM for dimer binding), and a complex with approximately 1 dimer of PinA per tetramer of Lon protease could be isolated by gel filtration.",
                "Hilliard et al. establish high-affinity phage inhibition of host Lon protease.",
            ),
            ev_isa=(
                "DOI:10.1038/s44318-026-00740-0",
                "Finally, Dap2 synergizes with its genomically adjacent partner Dap1, a previously identified HNH-binding protein providing partial Lon resistance, to completely protect HNH against degradation.",
                "Zhao et al. classify synergistic Dap1/Dap2 Lon neutralization as a phage anti-defense mechanism.",
            ),
            target_predicate="prevents",
        ),
        discussion={
            "discussion_id": "anti-lon-dual-virulence-modulation",
            "prompt": "Note dual host-virulence modulation by Dap1 (DipA/c-di-GMP) and Dap2 (ExsA/T3SS).",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Both Dap1 and Dap2 exert pleiotropic effects on P. aeruginosa virulence in "
                "addition to counteracting Lon-mediated HNH degradation. Note also that EVADES "
                "classifies T4 PinA under TA (via stabilization of Lon-degraded antitoxins), "
                "illustrating cross-talk between Lon inhibition and anti-TA activity."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES multicomponent dap1 + dap2 system (upgraded from preprint to EMBO J 2026 DOI:10.1038/s44318-026-00740-0) plus T4 PinA.",
    ),
    TraitSpec(
        identifier="traitmech:000764",
        proposed_metpo_id="METPO:1068928",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_rexab_system",
        category="GENOMICS",
        label="anti-RexAB system",
        definition=(
            "An anti-defense system in which a bacteriophage encodes proteins—such as the "
            "phage T4 rIIA/rIIB pair or phage lambda Ren—that enable productive viral "
            "replication in hosts expressing prophage-encoded RexAB phage-exclusion systems."
        ),
        definition_source="DOI:10.1128/jvi.61.12.3790-3794.1987",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-Rex exclusion system", "RELATED_SYNONYM", "DOI:10.1128/jvi.61.12.3790-3794.1987"),
        ),
        evidence=(
            (
                "DOI:10.1128/jvi.61.12.3790-3794.1987",
                (
                    "The bacteriophage T4 rII genes and the lambda rex (r exclusion) genes "
                    "interact; rII mutants are unable to productively infect rex+ lambda "
                    "lysogens."
                ),
                "Shinedling et al. characterize the quantitative genetic antagonism between T4 rII and lambda rex exclusion.",
            ),
            (
                "DOI:10.1093/nar/gkae212",
                (
                    "RexA and RexB function as an exclusion system that prevents bacteriophage "
                    "T4rII mutants from growing on Escherichia coli λ phage lysogens."
                ),
                "Modern structural study reaffirming RexAB exclusion of T4 rII-deficient phages.",
            ),
            (
                "DOI:10.1089/phage.2022.0020",
                (
                    "The combined expression of rexA and rexB causes Escherichia coli to be more "
                    "ultraviolet (UV) sensitive. Sensitivity is further increased when RexB "
                    "levels are reduced by a defect in the P LIT promoter, thus the degree of "
                    "sensitivity can be modulated by the ratio of RexA/RexB. Expression of the "
                    "phage λ ren gene rescues this host UV sensitive phenotype; Ren also rescues "
                    "an aberrant lysis phenotype caused by RexA and RexB."
                ),
                "Thomason and Court document phage lambda Ren counteracting RexA/RexB exclusion and aberrant lysis phenotypes.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:2681598",
                "Escherichia phage T4",
                "DOI:10.1128/jvi.61.12.3790-3794.1987",
                (
                    "Escherichia phage T4 rIIA and rIIB genes enable productive growth on "
                    "lambda rex+ lysogens (whereas rII mutants are excluded)."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_rexab_system",
            label="anti-RexAB system",
            identifier="traitmech:000764",
            title="Anti-RexAB phage loci overcome lambda-type RexAB phage exclusion",
            description=(
                "System-level sketch linking phage anti-RexAB loci (T4 rIIA/rIIB, lambda ren) "
                "to overcoming RexAB phage exclusion."
            ),
            scope_notes=(
                "Covers EVADES RexAB-targeting entries (T4 rIIA and rIIB) and lambda Ren; the "
                "precise biochemical mechanism by which rIIA/rIIB bypass RexAB remains open."
            ),
            locus_label="anti-RexAB locus (rIIA/rIIB or ren)",
            locus_desc="Phage genes required to overcome prophage-encoded RexAB superinfection exclusion.",
            process_id="anti_rexab_exclusion_evasion",
            process_label="evasion of prophage RexAB exclusion",
            process_desc="Counteraction of RexA/RexB-mediated abortive exclusion so infecting phages complete productive lytic infection.",
            target_node=_node(
                "rexab_system_trait",
                "RexAB system",
                "TRAIT",
                "Possession of a genome-encoded RexAB abortive-infection phage-exclusion system.",
                "traitmech:000324",
            ),
            ev_locus_to_process=(
                "DOI:10.1128/jvi.61.12.3790-3794.1987",
                "The bacteriophage T4 rII genes and the lambda rex (r exclusion) genes interact; rII mutants are unable to productively infect rex+ lambda lysogens.",
                "Shinedling et al. demonstrate that intact T4 rII genes are required to overcome lambda rex exclusion.",
            ),
            ev_process_to_target=(
                "DOI:10.1089/phage.2022.0020",
                "Ren also rescues an aberrant lysis phenotype caused by RexA and RexB.",
                "Thomason and Court show phage Ren counteracts RexA/RexB-induced phenotypes.",
            ),
            ev_process_to_trait=(
                "DOI:10.1093/nar/gkae212",
                "RexA and RexB function as an exclusion system that prevents bacteriophage T4rII mutants from growing on Escherichia coli λ phage lysogens.",
                "Adams et al. confirm T4 rII counter-exclusion of RexAB in E. coli lambda lysogens.",
            ),
            ev_isa=(
                "DOI:10.1128/jvi.61.12.3790-3794.1987",
                "The bacteriophage T4 rII genes and the lambda rex (r exclusion) genes interact; rII mutants are unable to productively infect rex+ lambda lysogens.",
                "Shinedling et al. establish T4 rII counter-exclusion of lambda RexAB as a classical phage anti-defense interaction.",
            ),
            target_predicate="prevents",
        ),
        discussion={
            "discussion_id": "anti-rexab-riia-riib-mechanism-gap",
            "prompt": "Resolve exact biochemical mechanism of T4 rIIA/rIIB and note rIIB Gasdermin trigger role.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Although T4 rIIA/rIIB vs lambda RexAB is one of the oldest classical defense/"
                "anti-defense interactions in molecular genetics, the exact biochemical mode of "
                "action of rIIA and rIIB remains unresolved (MoA category 'unknown' in EVADES, "
                "which also notes that rIIB triggers bacterial Gasdermin defense)."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES RexAB target family (riia, riib) backed by 1987 JVI, 2022 PHAGE, and 2024 NAR papers.",
    ),
    TraitSpec(
        identifier="traitmech:000765",
        proposed_metpo_id="METPO:1068929",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_dgtpase_system",
        category="GENOMICS",
        label="anti-dGTPase system",
        definition=(
            "An anti-defense system in which a bacteriophage encodes a direct inhibitor (such "
            "as phage T7 gene 1.2 protein Gp1.2) that binds and inactivates host bacterial "
            "deoxyguanosine triphosphate triphosphohydrolase (dGTPase, Dgt), preventing dGTP "
            "depletion and preserving the dGTP pool required for viral DNA replication."
        ),
        definition_source="DOI:10.1073/pnas.2123092119",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("dGTPase inhibitor system", "RELATED_SYNONYM", "DOI:10.1073/pnas.87.7.2740"),
        ),
        evidence=(
            (
                "DOI:10.1073/pnas.2123092119",
                (
                    "T7 counteracts Dgt using an inhibitor, the gene 1.2 product (Gp1.2). This "
                    "interaction is a useful model system for studying the ongoing evolutionary "
                    "virus/host \"arms race.\""
                ),
                "Klemm et al. determined cryo-EM/NMR structures showing Gp1.2 and GTP co-inhibit E. coli dGTPase.",
            ),
            (
                "DOI:10.1073/pnas.87.7.2740",
                (
                    "An E. coli mutant, optA1, contains a 50-fold increased level of dGTPase and "
                    "cannot support the growth of phage T7 defective in [corrected] gene 1.2, "
                    "whose product is an inhibitor of dGTPase."
                ),
                "Wurgler and Richardson established genetic essentiality of T7 gene 1.2 against E. coli dGTPase (published erratum Proc Natl Acad Sci U S A 1990;87(10):4022 / PMC343648 verified; PubMed inline '[corrected]' reflects the corrected 'gene 1.2' wording).",
            ),
            (
                "PMID:2155228",
                (
                    "Bacteriophage T7 encodes a specific inhibitor of dGTPase, the gene 1.2 "
                    "protein, that forms a tight complex with the enzyme."
                ),
                "Nakai and Richardson biochemically demonstrated tight complex formation between T7 gp1.2 and E. coli dGTPase.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:10760",
                "Escherichia phage T7",
                "DOI:10.1073/pnas.2123092119",
                (
                    "Escherichia phage T7 encodes Gp1.2 (gene 1.2), a direct inhibitor of E. "
                    "coli dGTPase (Dgt)."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_dgtpase_system",
            label="anti-dGTPase system",
            identifier="traitmech:000765",
            title="Phage anti-dGTPase inhibitors preserve cellular dGTP pools for viral DNA synthesis",
            description=(
                "System-level sketch linking phage anti-dGTPase loci (T7 gene 1.2) to direct "
                "inhibition of host dGTPase and preservation of dGTP pools."
            ),
            scope_notes=(
                "Models EVADES dGTPase target family (gp1_2); broader viral dNTP-depletion "
                "countermeasures (e.g., against dCTP deaminase) remain to be surveyed."
            ),
            locus_label="anti-dGTPase locus (gene 1.2)",
            locus_desc="Phage gene encoding a specific inhibitor of host dGTP triphosphohydrolase (such as T7 Gp1.2).",
            process_id="anti_dgtpase_enzymatic_inhibition",
            process_label="direct inhibition of host dGTPase hydrolysis",
            process_desc="Tight complex formation with host dGTPase (synergizing with GTP) to halt dGTP cleavage and preserve viral DNA precursors.",
            target_node=_node(
                "dgtpase_system_trait",
                "dGTPase system",
                "TRAIT",
                "Possession of a genome-encoded bacterial dGTPase nucleotide-depletion defense system.",
                "traitmech:000276",
            ),
            ev_locus_to_process=(
                "PMID:2155228",
                "Bacteriophage T7 encodes a specific inhibitor of dGTPase, the gene 1.2 protein, that forms a tight complex with the enzyme.",
                "Nakai and Richardson connect T7 gene 1.2 directly to tight dGTPase complex formation.",
            ),
            ev_process_to_target=(
                "DOI:10.1073/pnas.2123092119",
                "We determined the structure of Gp1.2 by NMR spectroscopy and solved high-resolution cryo-electron microscopy structures of the Dgt-Gp1.2 complex also including either dGTP substrate or GTP coinhibitor bound in the active site. These structures reveal the mechanism by which Gp1.2 inhibits Dgt and indicate that Gp1.2 preferentially binds the GTP-bound form of Dgt.",
                "Klemm et al. resolve enzymatic inactivation of Dgt by Gp1.2 + GTP.",
            ),
            ev_process_to_trait=(
                "DOI:10.1073/pnas.87.7.2740",
                "An E. coli mutant, optA1, contains a 50-fold increased level of dGTPase and cannot support the growth of phage T7 defective in [corrected] gene 1.2, whose product is an inhibitor of dGTPase.",
                "Wurgler and Richardson link Gp1.2 dGTPase inhibition directly to phage survival against host dGTPase (PMC343648 erratum verified).",
            ),
            ev_isa=(
                "DOI:10.1073/pnas.2123092119",
                "Escherichia coli encodes a dGTPase (2'-deoxyguanosine-5'-triphosphate [dGTP] triphosphohydrolase [dGTPase]; dgt gene, Dgt) that establishes the normal dGTP level required for accurate DNA replication but also plays a role in protecting E. coli against bacteriophage T7 infection by limiting the dGTP required for viral DNA replication. T7 counteracts Dgt using an inhibitor, the gene 1.2 product (Gp1.2).",
                "Klemm et al. classify phage T7 Gp1.2 inhibition of host dGTPase as a phage anti-defense countermeasure.",
            ),
        ),
        discussion={
            "discussion_id": "anti-dgtpase-broader-dntppase-countermeasures",
            "prompt": "Track whether phage inhibitors of defensive dCTP deaminases or non-T7 dGTPases emerge.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "T7 Gp1.2 is currently the sole entry under dGTPase in EVADES, backed by "
                "decades of independent genetic, biochemical, and cryo-EM structural studies "
                "(1990 PNAS, 1990 JBC, 2022 PNAS)."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES dGTPase target family (gp1_2), backed by 1990 JBC, 1990 PNAS, and 2022 PNAS.",
    ),
    TraitSpec(
        identifier="traitmech:000766",
        proposed_metpo_id="METPO:1068930",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_spbk_system",
        category="GENOMICS",
        label="anti-SpbK system",
        definition=(
            "An anti-defense system in which a temperate bacteriophage encodes a direct "
            "inhibitor (such as phage phi3T Nip) that binds the Toll/interleukin-1 receptor "
            "(TIR) NADase domain of the bacterial ICEBs1-encoded SpbK antiphage defense "
            "protein to prevent NAD+ depletion and abortive infection."
        ),
        definition_source="DOI:10.1371/journal.pgen.1011551",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("SpbK NADase inhibitor system", "RELATED_SYNONYM", "DOI:10.1371/journal.pgen.1011551"),
        ),
        evidence=(
            (
                "DOI:10.1371/journal.pgen.1011551",
                (
                    "We made SPβ-Φ3T hybrid phages that were resistant to SpbK-mediated defense "
                    "and identified a single gene in Φ3T (phi3T_120, now called nip for NADase "
                    "inhibitor from phage) that was both necessary and sufficient to block "
                    "SpbK-mediated anti-phage defense. We found that Nip binds to the TIR "
                    "(NADase) domain of SpbK and inhibits NADase activity."
                ),
                "Loyo and Grossman discover phage phi3T Nip directly binding and inhibiting the SpbK TIR NADase domain.",
            ),
            (
                REV2026_DOI,
                (
                    "Loyo and Grossman (2025) associated the phi3T gene nip (for NADase "
                    "inhibitor from phage) with escape from SpbK control. NIP bound to the "
                    "NADase domain of SpbK, blocking its enzymatic activity although SpbK "
                    "remained associated with YonE activator."
                ),
                "Brüssow (2026, PMC13728456 full text) independently reviews phage phi3T Nip blocking SpbK NADase activity while SpbK remains bound to YonE.",
            ),
            (
                "DOI:10.1038/s41564-025-02063-y",
                (
                    "We first focus on the SpbK system of Bacillus subtilis and then generalize "
                    "to other systems across a range of bacteria. We show that increasing "
                    "expression of defence systems enhances their protection range, and provide "
                    "evidence that this is achieved by overwhelming phage strategies for "
                    "circumventing bacterial defence."
                ),
                "Aframian et al. provide contextual evidence on the dosage battle between SpbK expression and phage circumvention strategies (excluded from IAO:0000119 definition_source because the abstract does not name Nip).",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:10736",
                "Bacillus phage phi3T",
                "DOI:10.1371/journal.pgen.1011551",
                (
                    "Bacillus phage phi3T encodes Nip (phi3T_120), which directly binds and "
                    "inhibits the TIR NADase domain of Bacillus subtilis ICEBs1 SpbK."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_spbk_system",
            label="anti-SpbK system",
            identifier="traitmech:000766",
            title="Phage anti-SpbK inhibitors block the SpbK TIR NADase domain",
            description=(
                "System-level sketch linking phage anti-SpbK loci (nip) to direct inhibition "
                "of SpbK TIR NADase activity and prevention of SpbK-mediated abortive infection."
            ),
            scope_notes=(
                "Covers EVADES SpbK target family (nip from Bacillus phage phi3T) counteracting "
                "ICEBs1-encoded SpbK NADase defense."
            ),
            locus_label="anti-SpbK locus (nip)",
            locus_desc="Phage gene encoding an inhibitor of the SpbK TIR-domain NADase (such as phi3T nip).",
            process_id="anti_spbk_tir_nadase_inhibition",
            process_label="inhibition of SpbK TIR-domain NADase activity",
            process_desc="Direct binding to the SpbK TIR domain to block NAD+ hydrolysis and abortive cell death.",
            target_node=_node(
                "spbk_system_trait",
                "SpbK system",
                "TRAIT",
                "Possession of a genome-encoded ICEBs1 SpbK TIR-NADase abortive-infection defense system.",
                "traitmech:000325",
            ),
            ev_locus_to_process=(
                "DOI:10.1371/journal.pgen.1011551",
                "We found that Nip binds to the TIR (NADase) domain of SpbK and inhibits NADase activity.",
                "Loyo and Grossman connect phage phi3T Nip directly to enzymatic inhibition of SpbK TIR NADase.",
            ),
            ev_process_to_target=(
                "DOI:10.1371/journal.pgen.1011551",
                "We also found that the SPβ-like phage Φ3T has a counter-defense gene that prevents SpbK-mediated abortive infection and enables the phage to produce viable progeny, even in cells expressing spbK.",
                "Loyo and Grossman show inhibition of SpbK NADase prevents abortive infection and restores phage propagation.",
            ),
            ev_process_to_trait=(
                REV2026_DOI,
                "Loyo and Grossman (2025) associated the phi3T gene nip (for NADase inhibitor from phage) with escape from SpbK control.",
                "Brüssow (2026, PMC13728456 full text) links phi3T nip directly to phage escape from SpbK defense.",
            ),
            ev_isa=(
                "DOI:10.1371/journal.pgen.1011551",
                "We also found that the SPβ-like phage Φ3T has a counter-defense gene that prevents SpbK-mediated abortive infection and enables the phage to produce viable progeny, even in cells expressing spbK.",
                "Loyo and Grossman explicitly classify phi3T nip as a phage counter-defense gene targeting SpbK.",
            ),
        ),
        discussion={
            "discussion_id": "anti-spbk-breadth-across-tir-nadases",
            "prompt": "Determine whether Nip homologs inhibit TIR-NADase defenses beyond SpbK.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "Nip directly inhibits the Bacillus subtilis ICEBs1 SpbK TIR-domain NADase "
                "(DOI:10.1371/journal.pgen.1011551); its specificity across other bacterial "
                "TIR-domain NADase defenses remains to be mapped."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES SpbK target family (nip), backed by PLOS Genetics 2025 and Microb Biotechnol 2026 review.",
        definition_sources=(
            "DOI:10.1371/journal.pgen.1011551",
            REV2026_DOI,
        ),
    ),
    TraitSpec(
        identifier="traitmech:000767",
        proposed_metpo_id="METPO:1068931",
        proposed_parent_metpo_id="METPO:1068906",
        slug="anti_old_exonuclease_system",
        category="GENOMICS",
        label="anti-OLD exonuclease system",
        definition=(
            "An anti-defense system in which a bacteriophage encodes either a direct "
            "OLD-nuclease inhibitor (such as vibriophage ICP1 Oad1 inhibiting Class 1 Vc OLD "
            "DNA nickase) or phage-encoded tRNAs (such as threonyl-tRNAs rescuing P2-OLD "
            "anticodon-arm tRNA cleavage) to counteract bacterial overcoming lysogenization "
            "defect (OLD) family antiviral nucleases."
        ),
        definition_source="DOI:10.1093/nar/gkaf728",
        parent_traits=("traitmech:000742",),
        synonyms=(
            ("anti-OLD system", "RELATED_SYNONYM", "DOI:10.1093/nar/gkaf728"),
        ),
        evidence=(
            (
                "DOI:10.1093/nar/gkaf728",
                (
                    "Finally, we identify the first direct inhibitor of a Class 1 OLD family "
                    "nuclease, the ICP1-encoded Oad1."
                ),
                "Discovers vibriophage ICP1 Oad1 as a direct inhibitor of Vibrio cholerae Class 1 OLD DNA nickase (published journal version of EVADES preprint DOI:10.1101/2025.01.06.631583).",
            ),
            (
                "DOI:10.1093/nar/gkaf874",
                (
                    "We discovered P2-OLD causes cell death by degrading host threonyl-tRNA with "
                    "the UGU anticodon (tRNAThrU). Phage-encoded threonyl-tRNAs with the same "
                    "anticodon rescued P2-OLD-induced cell death by replacing the degraded host "
                    "version."
                ),
                "Independent 2025 NAR paper establishing phage-encoded tRNA-Thr replenishment countering P2-OLD antiviral immunity.",
            ),
        ),
        canonical_examples=(
            (
                "NCBITaxon:979525",
                "Vibrio phage ICP1",
                "DOI:10.1093/nar/gkaf728",
                (
                    "Vibrio phage ICP1 encodes Oad1, a direct protein inhibitor of Vibrio "
                    "cholerae Class 1 OLD family nuclease (Vc OLD)."
                ),
            ),
        ),
        graph=_anti_defense_graph(
            slug="anti_old_exonuclease_system",
            label="anti-OLD exonuclease system",
            identifier="traitmech:000767",
            title="Anti-OLD systems directly inhibit OLD nucleases or replenish cleaved tRNAs",
            description=(
                "System-level sketch linking phage anti-OLD loci (oad1, phage tRNA-Thr) to "
                "inhibition or bypass of bacterial OLD-family nuclease immunity."
            ),
            scope_notes=(
                "Covers EVADES 'Old exonuclease' entry (oad1, upgraded from preprint to NAR 2025 "
                "DOI:10.1093/nar/gkaf728) together with independent tRNA-based anti-P2-OLD "
                "counter-defense (NAR 2025 DOI:10.1093/nar/gkaf874)."
            ),
            locus_label="anti-OLD locus",
            locus_desc="Phage gene (e.g., ICP1 oad1) or phage tRNA locus counteracting OLD-family antiviral nucleases.",
            process_id="anti_old_nuclease_neutralization",
            process_label="neutralization or bypass of OLD-family antiviral nucleases",
            process_desc="Direct inhibition of Class 1 OLD DNA nickase (Oad1) or replacement of P2-OLD-cleaved host threonyl-tRNA.",
            target_node=_node(
                "old_exonuclease_system_trait",
                "Old exonuclease system",
                "TRAIT",
                "Possession of a genome-encoded bacterial OLD-family antiviral nuclease defense system.",
                "traitmech:000399",
            ),
            ev_locus_to_process=(
                "DOI:10.1093/nar/gkaf728",
                "Finally, we identify the first direct inhibitor of a Class 1 OLD family nuclease, the ICP1-encoded Oad1.",
                "Patel and Seed link ICP1 oad1 directly to inhibition of V. cholerae Class 1 OLD nuclease.",
            ),
            ev_process_to_target=(
                "DOI:10.1093/nar/gkaf874",
                "Phage-encoded threonyl-tRNAs with the same anticodon rescued P2-OLD-induced cell death by replacing the degraded host version.",
                "Govande et al. demonstrate phage counteraction of P2-OLD-mediated abortive cell death.",
            ),
            ev_process_to_trait=(
                "DOI:10.1093/nar/gkaf728",
                "Our research sheds new light on the role of Class 1 OLD family nucleases in phage defense and highlights the dynamic arms race between V. cholerae and its predatory phage ICP1.",
                "Patel and Seed connect Oad1 inhibition of Vc OLD to phage counter-defense in the V. cholerae-ICP1 arms race.",
            ),
            ev_isa=(
                "DOI:10.1093/nar/gkaf728",
                "Finally, we identify the first direct inhibitor of a Class 1 OLD family nuclease, the ICP1-encoded Oad1.",
                "Patel and Seed establish ICP1 Oad1 as a phage anti-defense inhibitor of bacterial OLD-family nuclease immunity.",
            ),
        ),
        discussion={
            "discussion_id": "anti-old-classes-1-to-4",
            "prompt": "Distinguish anti-OLD mechanisms across Class 1 standalone OLD vs Class 2 (Gabija) and Class 3 (Retron) OLD nucleases.",
            "kind": "KNOWLEDGE_GAP",
            "status": "OPEN",
            "rationale": (
                "OLD-family ATPase-Toprim nucleases occur as standalone Class 1 systems (e.g., "
                "Vc OLD countered by Oad1; P2-OLD countered by phage tRNA-Thr) and inside "
                "multi-gene systems such as Gabija (Class 2, countered by Gad1/Gad2, "
                "traitmech:000757) and Retron-Eco8 (Class 3, traitmech:000758)."
            ),
            "posed_by": CURATOR,
            "posed_date": POSED_DATE,
        },
        observation="EVADES 'Old exonuclease' target family (oad1, upgraded to NAR 2025) + independent NAR 2025 anti-P2-OLD tRNA rescue.",
    ),
])


def build_record(spec: TraitSpec) -> dict:
    """Assemble a schema-compliant TraitRecord dict with curation provenance."""
    record: dict = {
        "identifier": spec.identifier,
        "label": spec.label,
        "definition": spec.definition,
        "definition_source": spec.definition_source,
        "trait_category": spec.category,
        "term_kind": "CLASS",
        "mapping_status": "PROPOSED",
        "parent_traits": list(spec.parent_traits),
    }
    if spec.synonyms:
        record["synonyms"] = [
            {"synonym_text": text, "synonym_type": stype, "source": src}
            for text, stype, src in spec.synonyms
        ]
    record["evidence"] = [
        {"reference": ref, "snippet": snip, "notes": notes}
        for ref, snip, notes in spec.evidence
    ]
    if spec.canonical_examples:
        record["canonical_examples"] = [
            {
                "taxon_id": tid,
                "taxon_label": tlbl,
                "reference": ref,
                "note": note,
            }
            for tid, tlbl, ref, note in spec.canonical_examples
        ]
    record["causal_graphs"] = [spec.graph]
    record["discussions"] = [spec.discussion]

    record_curation_event(
        record,
        curator=CURATOR,
        action="MINTED_TRAITMECH_ID",
        changes=(
            f"Minted {spec.label} ({spec.identifier}) from EVADES (#2109, {EVADES_DOI}) "
            f"microbiology reconciliation with >=2 independent peer-reviewed literature sources, "
            f"verbatim abstract snippets, and a NONMECHANISTIC system-level causal graph; "
            f"reserved {spec.proposed_metpo_id} in proposals/metpo_traitmech_v612."
        ),
        llm_assisted=True,
        timestamp=TIMESTAMP,
    )
    record_curation_event(
        record,
        curator=CURATOR,
        action="REVIEW_REMEDIATION",
        changes=(
            "Applied PR #2110 adversarial review remediations (#2114-#2121): verified "
            "canonical taxa and native examples, corrected author attributions, restricted "
            "EXACT_SYNONYM and IAO:0000119 definition sources to source-attested items, "
            "replaced generic is_a quotes/fragments/anaphora with self-contained verbatim "
            "source sentences, documented published erratum checks, and fixed edge grammar."
        ),
        llm_assisted=True,
        timestamp=REVIEW_TIMESTAMP,
    )
    return record


def render_proposal_tsv(specs: list[TraitSpec] | None = None) -> str:
    """Render the canonical 11-column ROBOT class template for cohort v612."""
    items = TRAIT_SPECS if specs is None else specs
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow([
        "proposed_id",
        "label",
        "definition",
        "definition_source",
        "parent",
        "synonyms",
        "xrefs",
        "subset",
        "priority",
        "observations",
        "traits_addressed",
    ])
    writer.writerow([
        "ID",
        "LABEL",
        "A IAO:0000115",
        ">A IAO:0000119",
        "SC %",
        "A oboInOwl:hasExactSynonym SPLIT=|",
        "A oboInOwl:hasDbXref SPLIT=|",
        "A oboInOwl:inSubset",
        "",
        "",
        "",
    ])
    for spec in items:
        exact_syns = "|".join(
            text for text, stype, _ in spec.synonyms if stype == "EXACT_SYNONYM"
        )
        def_sources: list[str] = [f"TraitMech:{spec.rel_path.as_posix()}"]
        source_refs = (
            list(spec.definition_sources)
            if spec.definition_sources is not None
            else [spec.definition_source] + [r for r, _, _ in spec.evidence]
        )
        for ref in source_refs:
            if ref not in def_sources:
                def_sources.append(ref)
        writer.writerow([
            spec.proposed_metpo_id,
            spec.label,
            spec.definition,
            "|".join(def_sources),
            spec.proposed_parent_metpo_id,
            exact_syns,
            "",
            SUBSET_TAG,
            spec.priority,
            spec.observation,
            spec.identifier,
        ])
    return stream.getvalue()


def run(*, apply: bool, root: Path = ROOT) -> list[Path]:
    """Validate (and when apply=True, write) all 32 EVADES TraitRecords + v612 TSV.

    Fail-closed and atomic with respect to destination conflicts (#2111): every
    TraitRecord is validated in a staging directory and every destination YAML
    plus the proposal TSV is checked for conflicting pre-existing content before
    a single byte is written to ``root``.
    """
    written: list[Path] = []
    proposal_text = render_proposal_tsv(TRAIT_SPECS)
    staged_records: list[tuple[TraitSpec, dict, Path]] = []

    with tempfile.TemporaryDirectory(prefix="evades_dryrun_") as tmpdir:
        tmp_root = Path(tmpdir)
        for spec in TRAIT_SPECS:
            record = build_record(spec)
            target = root / spec.rel_path
            staged = tmp_root / spec.rel_path
            write_validated_trait(record, staged)
            staged_bytes = staged.read_bytes()

            if target.exists() and target.read_bytes() != staged_bytes:
                raise SystemExit(
                    f"Refusing to overwrite modified existing record: {spec.rel_path}"
                )
            staged_records.append((spec, record, target))

    tsv_target = root / PROPOSAL_TSV.relative_to(ROOT)
    if tsv_target.exists() and tsv_target.read_text(encoding="utf-8") != proposal_text:
        raise SystemExit(
            f"Refusing to overwrite modified proposal TSV: {tsv_target.relative_to(root)}"
        )

    if apply:
        for _spec, record, target in staged_records:
            write_validated_trait(record, target)
            written.append(target)
        tsv_target.parent.mkdir(parents=True, exist_ok=True)
        tsv_target.write_text(proposal_text, encoding="utf-8")
        written.append(tsv_target)

    return written


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--apply",
        action="store_true",
        help="Write validated TraitRecord YAMLs and proposals/metpo_traitmech_v612 TSV.",
    )
    args = ap.parse_args(argv)

    written = run(apply=args.apply)
    if args.apply:
        print(
            f"Wrote {len(TRAIT_SPECS)} validated TraitRecord YAMLs and "
            f"{PROPOSAL_TSV.relative_to(ROOT)} ({len(written)} files)."
        )
    else:
        print(
            f"DRY RUN OK: validated {len(TRAIT_SPECS)} EVADES TraitRecords "
            f"(traitmech:000736-traitmech:000767) and v612 ROBOT TSV; pass --apply to write."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
