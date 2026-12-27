# Reproducibility notes for the website project

The separate private archive Catalunya_Worker_Cooperative_Data.zip contains the raw snapshots, record-level CSV and original analysis script. They are deliberately not included in this web project to avoid publishing unnecessary registered addresses or business identifiers. The website project contains municipality-aggregated data only, the complete map-ready TopoJSON, and a display-simplified topology (scripts/prepare_browser_map.py). Paths in the original research-method notes below refer to the separate data archive.

# Worker ownership in Catalunya — data package

Downloaded 21 December 2026. Prepared for *An Analytical Atlas of Worker Ownership in Catalunya*. This package preserves the official snapshots, the reproducible preparation script, and cleaned/aggregated map-ready data.

## Sources and attribution

1. **Registre General de Cooperatives de la Generalitat de Catalunya**, Departament d'Empresa i Treball, Dades Obertes Catalunya. Dataset euku-fzbx; records last updated 8 December 2026. [Dataset](https://analisi.transparenciacatalunya.cat/Treball/Registre-General-de-Cooperatives-de-la-Generalitat/euku-fzbx/about_data); [API CSV](https://analisi.transparenciacatalunya.cat/resource/euku-fzbx.csv?$limit=10000).
2. **Límits administratius municipals de Catalunya**, Institut Cartogràfic i Geològic de Catalunya (ICGC), Dades Obertes Catalunya. Dataset 5ryy-c5zw; boundary geometry is the July 2023 simplified release. [Dataset](https://analisi.transparenciacatalunya.cat/Urbanisme-infraestructures/L-mits-administratius-municipals-de-Catalunya/5ryy-c5zw). Attachment LIMADM_MUNICIPI_SIMP.json is TopoJSON. [Attachment URL](https://analisi.transparenciacatalunya.cat/api/views/5ryy-c5zw/files/4d1fe5b8-5b23-4132-a3c6-be37761c073a).
3. **Municipis Catalunya Geo**, Catàleg Tècnic de Dades, Institut d'Estadística de Catalunya (IDESCAT), ICGC, Dades Obertes Catalunya. Dataset 9aju-tpwc; updated 29 September 2026. [Dataset](https://analisi.transparenciacatalunya.cat/Urbanisme-infraestructures/Municipis-Catalunya-Geo/9aju-tpwc/about_data); [API CSV](https://analisi.transparenciacatalunya.cat/resource/9aju-tpwc.csv?$limit=2000).

Source metadata retained in raw/. License attribution links in the dataset metadata: https://administraciodigital.gencat.cat/ca/dades/dades-obertes/informacio-practica/llicencies/. Review current portal reuse terms and provide dataset/ICGC attribution before publication.

## What we count

The universe contains 4,904 register records. We include four explicitly classified worker-cooperative categories:

- Treball associat: 3,591
- Ensenyament - Treball associat: 48
- Treball associat - Transports: 14
- Treball associat - Artesans: 1

This gives 3,654 records, including 928 in Barcelona, across 451 municipalities. Thirteen mixed integral consumer/user and worker cooperatives (Integral de Consumidors i Usuaris i Treball Associat) are excluded to maintain a narrowly defined, consistent worker-cooperative population. The choice should be stated in the methodology.

Unit of analysis: **registered record**, not confirmed distinct active enterprise. One selected record has no CIF, and two selected rows share a CIF. Counts use register rows as published; these are not employment counts, an assessment of enterprise operation, or measures of local economic prevalence. Date of registration counts cohorts among records present in the snapshot, not historical time-series totals. Geographic locations are the municipality of registration, not necessarily the worksite.

## Geographical matching

Normalize municipal spelling for case, accents, and punctuation. Use unique official municipal name matching; make six manually documented legacy-name/spelling matches based on municipal reference names and boundary codes (see municipality_name_crosswalk.csv). Use the official six-character municipal identifier to join the 2026 location reference and July 2023 TopoJSON. All selected register records match a boundary. The point dataset contains 949 rows, including two nonmunicipality categories; the boundary dataset has 947 municipalities. Include 496 municipalities with no records in the selected classes with zero count, not null. Changes in comarca nomenclature are preserved in the crosswalk; municipality-level mapping uses municipal identifiers.

Point coordinates are official municipal reference points, **not** cooperative workplace coordinates. The map should use aggregated counts at municipality level, not fabricated business locations.

## Files

- raw/: official register, municipal centroid reference and municipal boundary snapshots, and their dataset metadata. The unmodified register includes public administrative fields such as business address and tax identifiers; do not publish them unnecessarily.
- processed/worker_cooperative_records.csv: filtered record dataset with municipality codes and reference coordinates, without CIF/address fields.
- processed/municipality_counts.csv: 947 municipalities, counts and sector totals.
- processed/worker_cooperatives_municipalities.topojson: official geometry with record and sector counts joined directly into municipal properties.
- processed/municipality_name_crosswalk.csv: reproducible matching audit.
- processed/registration_cohorts.csv, sector_counts.csv, all_cooperative_classes.csv: validated analytical counts.
- processed/validation_summary.json: results of validation checks.
- prepare_data.py: reproducible preparation (Python 3; pandas 2.x).

To reproduce, install pandas and run `python prepare_data.py` from the unzipped folder.

No new or synthetic cooperative entries or municipal locations were created. Data preparation is complete; map rendering and visual evaluation remain separate work.
