# EVADES (2026/2027) Microbiology Trait Reconciliation (#2109)

Reconciliation of **EVADES: Encyclopedia of bacterial virus anti-defense systems**
(Murtazalieva K, Karatzas E, Wang J, Finn RD; *Protein Science* 2027; 36(1):e70888;
`DOI:10.1002/pro.70888`, `PMID:43136244`, `PMC13836300`; companion mechanistic study
`DOI:10.26508/lsa.202603724`, `PMID:43057876`, `PMC13785709`; web resource
`https://www.ebi.ac.uk/finn-srv/evades/`) against TraitMech's microbiology trait
corpus for issue [#2109](https://github.com/CultureBotAI/TraitMech/issues/2109).

## 1. Source Verification And Dataset Measurements

Retrieved `2026-12-10` from the EVADES web portal and Europe PMC (`PMC13836300`):

| Source Asset | Size (bytes) | SHA-256 / Checksum | License / Disposition |
|---|---:|---|---|
| `PMC13836300` full-text JATS XML (`DOI:10.1002/pro.70888`) | 70,616 | SHA-256 `0c2655aa9f63e4ed7dfd844fa60768a8a8c389612b95a0273fdbc42042d1091d` | CC-BY-4.0; registered locally in shared literature catalog (`doi:10.1002/pro.70888`, Drive sync pending) |
| Zenodo archive deposit v1.0.0 (`DOI:10.5281/zenodo.22096344`, cited in PMC13836300 Data Availability) | — | `metadata.tsv` MD5 `fc94ee780acf6f78c8125b9837e1a1eb` (matches portal copy); plus `hmm_profiles.tar.gz`, `foldseek_monomer_structures.tar.gz` | Zenodo record metadata declares `CC-BY-4.0`; DataCite metadata declares both `CC-BY-4.0` and `MIT`; deposit-level declarations do not clear AlphaFold 3 output terms or per-file third-party sequence/structure redistribution |
| `https://www.ebi.ac.uk/finn-srv/evades/downloads/metadata.tsv` | 249,556 | SHA-256 `ec5dbc72ef88663b51f290c959f0632261d10ba0c241f4dc2447c0b4689f48d8` (MD5 `fc94ee780acf6f78c8125b9837e1a1eb`) | No explicit bulk download license on web portal; NOT committed to git; registered locally with `rights: unknown` (`source:evades:metadata-tsv`, Drive sync pending) |
| `https://www.ebi.ac.uk/finn-srv/evades/downloads/sequences.fasta` | 47,061 | SHA-256 `8b06bb96e9c8f6a81a3ccb97f311a20e334db3c85a720a7344a440e5b69dc26e` | No explicit bulk download license on web portal (not packaged standalone in the Zenodo deposit); NOT committed to git; registered locally with `rights: unknown` (`source:evades:sequences-fasta`, Drive sync pending) |

### Exact Count Reconciliation

- **TSV rows / FASTA sequences:** 268 data rows in `metadata.tsv` matching 268 unique
  protein sequences in `sequences.fasta` 1:1 (reported in `DOI:10.1002/pro.70888` as
  266 non-redundant entries, 268 overall).
- **Multicomponent systems:** 32 rows populate `Multicomponent system`, forming **11**
  connected multicomponent anti-defense systems (`268 - 32 + 11 = 247` anti-defense
  systems, reproducing the article's exact count of 247):
  1. `pnk` + `rna_ligase` (2, `PrrC`) -> covered by `traitmech:000747`
  2. `bgt` + `dcmp_hm` + `dnmp` (3, `RM`) -> covered by `traitmech:000743`, `traitmech:000752`
  3. `dara` + `darb` + `ddra` + `ddrb` + `hdf` + `ulx` (6, `RM`) -> covered by `traitmech:000746`, `traitmech:000752`
  4. `fole` + `quec` + `qued` + `quee` (4, `RM`) -> covered by `traitmech:000743`, `traitmech:000752`
  5. `adps` + `namat` (2, NARP1: `Thoeris;DSR;SIR2-HerA;SEFIR`) -> covered by `traitmech:000748`, `traitmech:000754`, `traitmech:000762`
  6. `nampt` + `nmnat` (2, NARP2: `Thoeris;DSR;SIR2-HerA;SEFIR`) -> covered by `traitmech:000748`, `traitmech:000754`, `traitmech:000762`
  7. `vcrx091` + `vcrx092` + `vcrx093` (3, `CRISPR-Cas`) -> covered by `traitmech:000751`
  8. `vcrx089` + `vcrx090` (2, `RM`) -> covered by `traitmech:000752`
  9. `arda` + `ardc` + `ardk` + `ardr` (4, `RM`) -> covered by `traitmech:000752`
  10. `dap1` + `dap2` (2, `Lon-mediated antiviral defence`) -> covered by `traitmech:000740`, `traitmech:000763`
  11. `anti_rerI1` + `anti_rerI2` (2, `TerI`) -> deferred (single study; see Section 5)
- **MoA category distribution across 268 rows:**
  - `unknown`: 108
  - `binds and inhibits host defence system`: 82 (+ 20 `putative` = 102)
  - `degrades or sequesters molecules utilised by host defence systems`: 17
  - `modifies phage molecules to avoid recognition`: 15
  - `synthesises and restores essential molecules depleted by bacterial defence`: 9 (+ 1 `putative` = 10)
  - `adds a post-translational modification and deactivates bacterial defence`: 6
  - `uncategorised`: 6
  - `binds and protects the component targeted by the host defence`: 4

## 2. Scope Boundary (Microbiology Traits vs Individual Proteins)

Issue #2109 notes that EVADES catalogs individual anti-defense proteins and AlphaFold 3
structures (protein-centric records belong in ProteinTraitsMech, not TraitMech). Per
TraitMech's `add-trait` contract, individual proteins, ORFs, domains, and database rows
are **not** admitted as `TraitRecord` YAMLs. Instead, every EVADES defense family,
mechanistic strategy, and multicomponent pathway was audited to admit only reusable,
microbiology-domain traits backed by **>=2 independent peer-reviewed publications**
with verbatim contiguous source quotes. Single-study, preprint-only, and
uncharacterized unknown-MoA EVADES entries are deferred; the one admitted class
whose EVADES rows carry `MoA category = unknown` is `anti-RexAB system`
(`traitmech:000764`), which is backed by classical multi-study peer-reviewed
genetic counter-exclusion evidence (`DOI:10.1128/jvi.61.12.3790-3794.1987`,
`DOI:10.1093/genetics/134.1.25`) showing that phage T4 `rIIA`/`rIIB` overcome
prophage lambda RexAB exclusion even though the precise biochemical mechanism
remains unresolved.

## 3. Admitted New Traits (32 Records: `traitmech:000736`–`traitmech:000767`)

Written via `scripts/add_evades_traits.py --apply` and lifted in
[proposals/metpo_traitmech_v612/proposal.md](../proposals/metpo_traitmech_v612/proposal.md)
(`METPO:1068900`–`METPO:1068931`, subset `metpo_traitmech_2026_12`).

### 3A. Missing Prokaryotic Defense & Genomics Traits (6)

| Local ID | METPO Placeholder | Label | Category | Parent |
|---|---|---|---|---|
| `traitmech:000736` | `METPO:1068900` | toxin-antitoxin system | `GENOMICS` | `METPO:1000188` |
| `traitmech:000737` | `METPO:1068901` | Phd-Doc system | `GENOMICS` | `traitmech:000736` |
| `traitmech:000738` | `METPO:1068902` | LsoAB system | `GENOMICS` | `traitmech:000736` |
| `traitmech:000739` | `METPO:1068903` | O-antigen-mediated phage resistance | `PHYSIOLOGY` | `METPO:1000059` |
| `traitmech:000740` | `METPO:1068904` | Lon-mediated antiviral defense | `PHYSIOLOGY` | `METPO:1000059` |
| `traitmech:000741` | `METPO:1068905` | RecBCD-mediated phage defense | `PHYSIOLOGY` | `METPO:1000059` |

### 3B. Viral & MGE Anti-Defense Umbrella And Strategy Classes (9)

| Local ID | METPO Placeholder | Label | Category | Parent |
|---|---|---|---|---|
| `traitmech:000742` | `METPO:1068906` | anti-defense system | `GENOMICS` | `METPO:1000188` |
| `traitmech:000743` | `METPO:1068907` | phage DNA modification anti-defense | `GENOMICS` | `traitmech:000742` |
| `traitmech:000744` | `METPO:1068908` | host-defense signaling-molecule depletion or sequestration anti-defense | `GENOMICS` | `traitmech:000742` |
| `traitmech:000745` | `METPO:1068909` | host-defense post-translational inactivation anti-defense | `GENOMICS` | `traitmech:000742` |
| `traitmech:000746` | `METPO:1068910` | co-injected DNA-shielding anti-defense | `GENOMICS` | `traitmech:000742` |
| `traitmech:000747` | `METPO:1068911` | anti-PrrC tRNA repair system | `GENOMICS` | `traitmech:000742` |
| `traitmech:000748` | `METPO:1068912` | NAD+ reconstitution anti-defense system | `GENOMICS` | `traitmech:000742` |
| `traitmech:000749` | `METPO:1068913` | phage tRNA replenishment anti-defense | `GENOMICS` | `traitmech:000742` |
| `traitmech:000750` | `METPO:1068914` | broad-spectrum anti-defense system | `GENOMICS` | `traitmech:000742` |

### 3C. Target-Family Anti-Defense Classes (17)

| Local ID | METPO Placeholder | Label | Target Host Defense Trait |
|---|---|---|---|
| `traitmech:000751` | `METPO:1068915` | anti-CRISPR system | `traitmech:000094` (CRISPR-Cas system) |
| `traitmech:000752` | `METPO:1068916` | anti-restriction-modification system | `traitmech:000095` (restriction-modification system) |
| `traitmech:000753` | `METPO:1068917` | anti-CBASS system | `traitmech:000212` (CBASS system) |
| `traitmech:000754` | `METPO:1068918` | anti-Thoeris system | `traitmech:000216` (Thoeris system) |
| `traitmech:000755` | `METPO:1068919` | anti-toxin-antitoxin system | `traitmech:000736` (toxin-antitoxin system) |
| `traitmech:000756` | `METPO:1068920` | anti-BREX system | `traitmech:000210` (BREX system) |
| `traitmech:000757` | `METPO:1068921` | anti-Gabija system | `traitmech:000215` (Gabija system) |
| `traitmech:000758` | `METPO:1068922` | anti-Retron system | `traitmech:000235` (Retron system) |
| `traitmech:000759` | `METPO:1068923` | anti-RecBCD system | `traitmech:000741` (RecBCD-mediated phage defense) |
| `traitmech:000760` | `METPO:1068924` | anti-SOS response system | `traitmech:000207` (SOS response) |
| `traitmech:000761` | `METPO:1068925` | anti-Pycsar system | `traitmech:000236` (Pycsar system) |
| `traitmech:000762` | `METPO:1068926` | anti-DSR system | `traitmech:000280` (Dsr system) |
| `traitmech:000763` | `METPO:1068927` | anti-Lon counter-defense system | `traitmech:000740` (Lon-mediated antiviral defense) |
| `traitmech:000764` | `METPO:1068928` | anti-RexAB system | `traitmech:000324` (RexAB system) |
| `traitmech:000765` | `METPO:1068929` | anti-dGTPase system | `traitmech:000276` (dGTPase system) |
| `traitmech:000766` | `METPO:1068930` | anti-SpbK system | `traitmech:000325` (SpbK system) |
| `traitmech:000767` | `METPO:1068931` | anti-OLD exonuclease system | `traitmech:000399` (Old exonuclease system) |

## 4. Complete Reconciliation Of All 45 Raw EVADES Defense Tokens

Splitting `metadata.tsv`'s `Defences` column on `;` yields **45** raw tokens (**43**
distinct families after merging the three spelling variants `SIR2-HerA`, `SIR2+HerA`,
and `Sir2+HerA`):

| EVADES Token | Rows | Host Defense Record In TraitMech | Anti-Defense Disposition |
|---|---:|---|---|
| `CRISPR-Cas` | 135 | `traitmech:000094` (existing) | Admitted: `traitmech:000751` |
| `RM` | 36 | `traitmech:000095` (existing) | Admitted: `traitmech:000752`, `traitmech:000743`, `traitmech:000746` |
| `Thoeris` | 16 | `traitmech:000216` (existing) | Admitted: `traitmech:000754`, `traitmech:000744`, `traitmech:000748` |
| `TA` | 12 | **Added:** `traitmech:000736`, `000737`, `000738` (plus existing MazEF/DarTG/RnlAB/ToxIN/SanaTA/CapRel/ShosTA) | Admitted: `traitmech:000755` |
| `CBASS` | 10 | `traitmech:000212` (existing) | Admitted: `traitmech:000753`, `traitmech:000744` |
| `Avs` | 6 | `traitmech:000239` / `000534`–`000538` (existing) | **Deferred:** 4 unknown MoA + 2 putative; relies on 2024 preprints |
| `BREX` | 5 | `traitmech:000210` (existing) | Admitted: `traitmech:000756` |
| `DSR` | 5 | `traitmech:000280` (existing) | Admitted: `traitmech:000762`, `traitmech:000748` |
| `Retron` | 5 | `traitmech:000235` (existing) | Admitted: `traitmech:000758`, `traitmech:000749` |
| `Druantia` | 4 | `traitmech:000234` / `000560` / `000578`–`000579` (existing) | **Deferred:** `DadIII-1` (1 peer-reviewed paper, MoA unknown) + `Druad1` (2024 preprint); `Bdi1/2` covered by `traitmech:000750` |
| `RecBCD` | 4 | **Added:** `traitmech:000741` | Admitted: `traitmech:000759` |
| `SEFIR` | 4 | `traitmech:000259` (existing) | Covered via `traitmech:000748` (NARP1/NARP2 only; no SEFIR-specific inhibitor) |
| `SIR2-HerA` / `SIR2+HerA` / `Sir2+HerA` | 4 / 1 / 1 | `traitmech:000362` (Gao-Her-SIR, existing) | Covered via `traitmech:000748` (NARP1/NARP2) & `traitmech:000745` (`JSS1_004`); `orf58` is preprint-only |
| `Dnd` | 3 | `traitmech:000221` (existing) | **Deferred as standalone target class:** `JSS1_004` covered by `traitmech:000745` & `000750`; `p0020`/`p0021` have unknown MoA |
| `O-antigen-based barrier` | 3 | **Added:** `traitmech:000739` | **Deferred:** `gnarl1`–`gnarl3` are preprint-only (`10.1101/2023.04.06.535777`, MoA unknown) |
| `SOS stress response` | 3 | `traitmech:000207` (existing) | Admitted: `traitmech:000760` |
| `Zorya` | 3 | `traitmech:000217` / `000552` / `000554` / `000576` (existing) | **Deferred:** single peer-reviewed paper (`ZadI-1` MoA unknown); `Bdi1/2` covered by `traitmech:000750` |
| `AbiH` | 2 | `traitmech:000304` (existing) | **Deferred:** preprint-only (`10.1101/2024.06.14.598830`, MoA unknown) |
| `Broad-spectrum counter-defense` | 2 | Not a host defense system | Concept admitted via peer-reviewed `traitmech:000750`; preprint `orf126`/`orf148` excluded |
| `DRT` | 2 | `traitmech:000279` / `000539`–`000547` (existing) | **Deferred:** preprint-only (`10.1101/2024.06.14.598830`, MoA unknown) |
| `DUF4297+HerA` | 2 | `traitmech:000361` (Gao-Her-DUF, existing) | Covered via `traitmech:000745` (`JSS1_004`); `orf58` is preprint-only |
| `Gabija` | 2 | `traitmech:000215` (existing) | Admitted: `traitmech:000757` |
| `Hypnos` | 2 | `traitmech:000309` (existing) | Covered via `traitmech:000750` (`Bdi1`/`Bdi2` only) |
| `Lon-mediated antiviral defence` | 2 | **Added:** `traitmech:000740` | Admitted: `traitmech:000763` |
| `PrrC` | 2 | `traitmech:000364` (existing) | Admitted: `traitmech:000747` (and `traitmech:000749` for T1/T7 tRNA-Lys) |
| `RADAR` | 2 | `traitmech:000238` (existing) | Covered via `traitmech:000750` (`Bdi1`/`Bdi2` only) |
| `RexAB` | 2 | `traitmech:000324` (existing) | Admitted: `traitmech:000764` (EVADES marks `rIIA`/`rIIB` MoA as `unknown`, admitted via classical multi-study genetic counter-exclusion evidence) |
| `Septu` | 2 | `traitmech:000233` (existing) | **Deferred:** preprint-only (`anhur`/`svarog`, MoA unknown) |
| `TerI` | 2 | **Deferred:** single study (`DOI:10.1038/s41467-026-78609-3`, preprint `10.1101/2025.02.27.640495`) | **Deferred:** single study (`anti_rerI1`/`anti_rerI2`) |
| `gp29/gp30` | 2 | `traitmech:000296`, `traitmech:000297` (existing) | Covered via `traitmech:000744` (`Atd1` (p)ppGpp depletion); `gp54` MoA unknown |
| `AbiU` | 1 | `traitmech:000321` (existing) | **Deferred:** single preprint (`surt`, MoA unknown) |
| `DNA repair` | 1 | Housekeeping uracil-DNA glycosylase (not a specialized phage defense) | **Rejected/Deferred:** single-phage Ugi (`10.1016/S0021-9258(19)70472-4`) |
| `Gasdermin` | 1 | `traitmech:000336` / `000555` (existing) | **Deferred:** single paywalled paper (`10.1038/s41586-024-08498-3`, abstract lacks anti-Gasdermin quote) |
| `Hachiman` | 1 | `traitmech:000219` / `000574`–`000575` (existing) | **Deferred:** single peer-reviewed paper (`Had1`, MoA unknown) |
| `Kiwa` | 1 | `traitmech:000231` (existing) | Covered via `traitmech:000759` (`Gam` dual RecBCD/Kiwa) |
| `NLR/bNACHT` | 1 | `traitmech:000408` (existing) | **Deferred:** single paper (`t5_orf015`, MoA unknown) |
| `Old exonuclease` | 1 | `traitmech:000399` (existing) | Admitted: `traitmech:000767` (upgraded `Oad1` to NAR 2025 `10.1093/nar/gkaf728` + independent NAR 2025 `10.1093/nar/gkaf874`) |
| `Pycsar` | 1 | `traitmech:000236` (existing) | Admitted: `traitmech:000761` |
| `QatABCD` | 1 | `traitmech:000359` (`Gao-Qat system`, existing) | Covered via `traitmech:000745` & `000750` (`JSS1_004` only) |
| `SpbK` | 1 | `traitmech:000325` (existing) | Admitted: `traitmech:000766` |
| `Tmn` | 1 | `traitmech:000357` (existing) | **Deferred:** single paper (`orf35`, MoA unknown) |
| `dGTPase` | 1 | `traitmech:000276` (existing) | Admitted: `traitmech:000765` |
| `hhe` | 1 | `traitmech:000353` (existing) | **Deferred:** single preprint (`orf65`, MoA unknown) |

## 5. Observed Upstream EVADES Metadata Anomalies

Auditing `metadata.tsv` directly surfaced four upstream curation inconsistencies
(documented here so downstream consumers do not inherit them):

1. **Duplicate defense-family spelling variants:** `SIR2-HerA` (4 rows), `SIR2+HerA`
   (1 row), and `Sir2+HerA` (1 row) inflate the raw token count from 43 distinct
   families to 45.
2. **Mislinked `aca1`–`aca13` defense URLs:** All 13 anti-CRISPR-associated
   transcriptional regulator rows (`aca1`–`aca13`, `Defences = CRISPR-Cas`) carry
   `Defence links = https://defensefinder.mdmlab.fr/wiki/defense-systems/avs` instead
   of a Cas link.
3. **Misassigned `apyc1` defense subtype:** `apyc1` (`Defences = Pycsar`) carries
   `Defence subtype = E. coli KTE188 type III CBASS`.
4. **Misassigned `vcrx089` / `vcrx090` defense subtype:** Both rows carry
   `Defences = RM` alongside `Defence subtype = Vibrio cholerae type I CRISPR-Cas`.

Additionally, four EVADES preprints have since been published in peer-reviewed
journals and were upgraded in TraitMech citations (`10.1101/2024.12.20.629319` ->
`DOI:10.1038/s41586-026-10934-5`, `10.1101/2025.03.13.642734` ->
`DOI:10.1038/s44318-026-00740-0`, `10.1101/2025.01.06.631583` ->
`DOI:10.1093/nar/gkaf728`, and deferred `10.1101/2025.02.27.640495` ->
`DOI:10.1038/s41467-026-78609-3`).
