# Changelog: Nanoindentation Dataset (PMDCo)

All notable changes to this schema are documented here.
Versions follow [Semantic Versioning](https://semver.org/):

- **MAJOR**: breaking changes (renamed fields, removed properties, incompatible graph structure)
- **MINOR**: backwards-compatible additions (new optional fields)
- **PATCH**: corrections that do not affect the graph structure (typos, description fixes)

---

## [0.2.0] - 2026-12-05

Aligns the schema with the PMDCo patterns and the shared time-series column
model. The simplified input stays compatible (only additions), so existing
parser output still works; the RDF output changes.

### Changed

- **Breaking (graph):** per-indent results follow the PMDCo measurement
  pattern. They are now the specified outputs (`obo:OBI_0000299`) of an
  embedded indentation node (`obo:OBI_0000070` assay, `chameo:Nanoindentation`)
  instead of the dataset; the dataset points to that indentation via
  `obo:OBI_0000312` (is specified output of). Previously the dataset itself
  carried `obo:OBI_0000299`, which is only defined for processes.
- **Breaking (graph):** a measurement datum links its quality via
  `obo:IAO_0000221` (is quality measurement of, a sub-property of
  `obo:IAO_0000136`), and the scalar value specification points to the same
  quality via `obo:OBI_0001927` (specifies value of).
- **Breaking (graph):** quality nodes are typed with the DSMS nanoindentation
  class IRI (e.g. `dnano:HardnessHIT`) looked up from the result name, instead
  of the plain label. Unknown names are still passed through for DSMS to
  resolve.
- **Breaking (graph):** extends `dataset/timeseries/CSVW` v0.2.0 instead of
  `dataset/generic/DCAT`, and uses its column model: `csvw:Table` →
  `csvw:tableSchema` → `csvw:Schema` → `csvw:column` → `csvw:Column` with
  `csvw:name`, optional `qudt:hasQuantityKind` and `qudt:hasUnit`. The EMMO
  class of the measured quantity is linked via `obo:IAO_0000136` (is about)
  instead of `csvw:propertyUrl`. The dataset node is typed `dcat:Dataset` and
  `csvw:Table`; `timeseries_pattern: false`.
- `indent_index`, `analysis_warnings`, `x_position` and `y_position` are now
  written to RDF (they had no `@context` mapping in 0.1.0): on the indentation
  as `dcterms:identifier`, `rdfs:comment` and two `pmdco:PMD_0000013`
  parameter specifications (`qudt:value`, `qudt:hasUnit unit:MilliM`).
- `type` values in the transform output are arrays, matching the schema.
- `@context` no longer repeats entries inherited from the base schemas; only
  the intentional `created` → `xsd:dateTime` override remains.
- `$schemaUri` in the transform points to the versioned generated JSON instead
  of the `kiran` branch.

### Added

- Simplified input: `description`, `results[].type_iri`, full QUDT unit IRIs
  as `results[].unit`, `columns[].quantity_kind`; only `columns[].name` is
  required.
- `specs/shape.ttl` (was an empty stub): rules derived from the PMDCo
  measurement, measurement datum and scalar value specification shapes.
- README with quick start, input table, graph pattern and pattern sources;
  catalog entry.

### Removed

- Top-level `indent_index`, `x_position`, `y_position`, `analysis_warnings`
  and `measured_properties` in the OO-LD schema; they moved into
  `produced_by` (the indentation). The simplified input is unchanged.
- The schema's own `timeseries_column`; columns are inherited as `table_schema`.

### Known gaps

- `created` is overridden to `xsd:dateTime` (an indent has a timestamp), but
  the `dataset/generic/DCAT` shape requires `xsd:date`. Validating with all
  three shapes therefore reports one violation. Already the case in 0.1.0.

---

## [0.1.0] - 2026-10-15

### Added

Initial release.

- DCAT-based dataset schema for individual nanoindentation load-displacement files.
- Per-indent scalar results as MeasurementDatum (`IAO_0000109`) +
  ScalarValueSpecification (`OBI_0001931`) nodes via `obi:OBI_0000299`
  (has_specified_output).
- Indent metadata fields:
  - `indent_index` (integer): sequential indent number within the experiment.
  - `x_position`, `y_position` (number, mm): stage coordinates.
  - `timestamp` (date-time): acquisition time of this indent.
- `file_format` field for raw file type (e.g. `.hdf5`, `.xlsx`, `.txt`).
- Links to parent experiment and specimen are expressed via DSMS
  `linked_kitems`, not as schema fields — keeps the schema focused on
  data content.
- `dcat:Dataset` root class with `dcterms:conformsTo` provenance IRI.
