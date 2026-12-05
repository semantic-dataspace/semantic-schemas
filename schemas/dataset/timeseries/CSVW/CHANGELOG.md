# Changelog: Timeseries Dataset (CSVW)

All notable changes to this schema are documented here.
Versions follow [Semantic Versioning](https://semver.org/):

- **MAJOR**: breaking changes (renamed fields, removed properties, incompatible graph structure)
- **MINOR**: backwards-compatible additions (new optional fields)
- **PATCH**: corrections that do not affect the graph structure (typos, description fixes)

---

## [0.2.0] - 2026-12-05

First release on `main`. Moves the column model onto the W3C CSVW metadata
vocabulary and QUDT as published, and links columns to domain ontology
classes the way PMDCo/IAO do.

### Changed

- **Breaking (path):** the schema moves from `dataset/timeseries/generic/` to
  `dataset/timeseries/CSVW/`, following the `<domain>/<specialisation>/<Ontology>/`
  folder convention.
- **Breaking (graph):** columns hang off a `csvw:Schema` node
  (`csvw:Table` → `csvw:tableSchema` → `csvw:Schema` → `csvw:column` →
  `csvw:Column`), as defined by CSVW, instead of directly off the table.
- **Breaking (graph):** the column's ontology class (`property_iri`) is no
  longer written as `csvw:propertyUrl`. The column now points via
  `obo:IAO_0000136` (is about) to a node typed with that class, because a
  column is data *about* a quality, not the quality itself.
- The dataset node is typed `dcat:Dataset`, `csvw:Table` and `obo:IAO_0000100`
  (data set), matching the `timeseries-dataset` k-type and the TTO reference data.
- Column `property_iri` and `unit_iri` are now optional; only `name` is required.
- `x-schema-uri` and the transform's `conformsTo` point to the versioned
  `schema.oold.generated.json` instead of the `kiran` branch.

### Added

- `columns[].quantity_kind`, written as `qudt:hasQuantityKind`. QUDT quantity
  kinds given as `property_iri` (v0.1.0 inputs) are moved here automatically,
  and `https://qudt.org/...` IRIs are normalised to `http://qudt.org/...`.
  The v0.1.0 simplified input therefore still works unchanged.
- Optional `keywords`, `format`, `source_file` (`dcterms:source`) and `created` fields.
- `specs/shape.ttl`: checks `dcterms:conformsTo`, the table schema, column
  name, QUDT unit and quantity kind IRIs, and rejects QUDT quantity kinds used
  as `rdf:type`.
- `README.md` with the sources of the pattern, `CHANGELOG.md`, generated JSON,
  catalog and manifest entries.

### Unchanged

- Units stay on `qudt:hasUnit`, which PMDCo declares a sub-property of
  `obo:IAO_0000039`.

---

## [0.1.0] - 2026-10-22

### Added

- Initial schema by Lukas Morand on branch `dataset-timeseries-generic-v0.1.0`
  (path `dataset/timeseries/generic/`): `dcat:Dataset` with `csvw:column`
  descriptors (`csvw:name`, `csvw:propertyUrl`, `qudt:hasUnit`).
