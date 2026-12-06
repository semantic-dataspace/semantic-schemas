# Changelog: Nanoindentation (PMDCo)

All notable changes to this schema are documented here.
Versions follow [Semantic Versioning](https://semver.org/):

- **MAJOR**: breaking changes (renamed fields, removed properties, incompatible graph structure)
- **MINOR**: backwards-compatible additions (new optional fields)
- **PATCH**: corrections that do not affect the graph structure (typos, description fixes)

---

## [0.1.0] - 2026-12-05

First release. One indent is recorded as a characterization: the
indentation (assay) is the root, like in `characterization/tensile-test/PMDCo`.

This schema replaces `dataset/nanoindentation/PMDCo`, which was never on
`main` (v0.1.0 by Kiran Kumaraswamy on the `kiran` branch, a 0.2.0 draft in
the same pull request as this schema). There, the record was the dataset and
the indentation was embedded in it.

### Added

- Root: the indentation, typed `obo:OBI_0000070` (assay) and
  `chameo:Nanoindentation`; extends `process-step/PMDCo` (label, date,
  specified input, `x-process-step: characterization`).
- PMDCo measurement pattern: the indentation realizes an evaluant role
  (`obo:BFO_0000055` → `obo:OBI_0000067`); the specimen is its required
  specified input (`obo:OBI_0000293`, `x-ktype: [specimen]`).
- Per-indent results as specified outputs (`obo:OBI_0000299`): measurement
  datum (`obo:IAO_0000109`) → `obo:IAO_0000221` (is quality measurement of)
  → quality typed with a DSMS nanoindentation class and `obo:RO_0000080`
  (quality of) the specimen; scalar value specification (`obo:OBI_0001931`)
  with value, QUDT unit and `obo:OBI_0001927` (specifies value of) the same
  quality. Result names follow ISO 14577.
- The load-displacement data as a further specified output: an embedded
  dataset (`dcat:Dataset`, `csvw:Table`, `obo:IAO_0000100`) that conforms to
  `dataset/timeseries/CSVW` v0.2.0, with one `csvw:Column` per described
  column (`x-schema-dependencies`, property `has_dataset`).
- Indent index (`dcterms:identifier`) and analysis warnings (`rdfs:comment`).
- Simplified input as in tensile-test: `test_name`, `test_id`,
  `specimen_iri` (required), `test_date`, `description`, plus `indent_index`,
  `analysis_warnings`, `results[]`, `format`, `source_file`, `columns[]`.
  `x_position` and `y_position` are accepted but not written to RDF: a stage
  position has no agreed PMDCo pattern yet (semantic-schemas#11).
- Unit codes `MPa`, `nm2`, `nJ`; `mN/um` maps to `unit:KiloN-PER-M`
  (QUDT has no `MilliN-PER-MicroM`).
- `x-transformers: [anton_paar_nht]`: the webform offers an instrument file
  upload for the semantic-transformers Anton Paar NHT parser.
- SHACL shape derived from the PMDCo measurement, measurement datum and
  scalar value specification shapes; loaded with the `dataset/timeseries/CSVW`
  and `dataset/generic/DCAT` shapes.
- `docs/example_anton_paar_nht_en.txt`: synthetic Anton Paar NHT indent file.
  `tests/test_transformer_shacl.py` runs it through the semantic-transformers
  parser and validates the graph against the shapes.
