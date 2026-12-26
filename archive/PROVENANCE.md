# Provenance

`lc_lci_r2_q-wages.tsv.gz` (sha256 c3e903b14d1fa87134b789de41c32398822dec988a3d7cb50c7e988e0cb1b985): first of two Eurostat tables, both taken from its API on 27 December 2026 with User-Agent `DataHub (+https://datahub.io)`:

- `lc_lci_r2_q-wages.tsv.gz`: Labour cost index, quarterly (lc_lci_r2_q, https://doi.org/10.2908/LC_LCI_R2_Q), wages and salaries (D11), industry, construction and services (B-S), adjusted for season and working days, 2020 = 100, to the third quarter of 2026.
- `prc_hicp_minr-total.tsv.gz`: Harmonised index of consumer prices, monthly (prc_hicp_minr, https://doi.org/10.2908/PRC_HICP_MINR), all items (TOTAL), 2015 = 100, to November 2026.

They are snapshots; the scheduled job updates `data/` only.

Licence: Eurostat allows reuse, commercial or not, with credit (https://ec.europa.eu/eurostat/help/copyright-notice). This dataset is CC BY 4.0. Eurostat is not responsible for the result.

Changes made: the two joined into one row per country and quarter; prices averaged over the quarter's three months; wages divided by prices and set to 100 for the average of 2019; averages of four quarters worked out; older make-ups of the EU and euro area left out; Greece coded GR. No figure altered.
