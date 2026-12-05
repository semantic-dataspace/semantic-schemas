# Changelog: Dataset — Generic (DCAT)

All notable changes to this schema are documented here.
Versions follow [Semantic Versioning](https://semver.org/):

- **MAJOR**: breaking changes (renamed fields, removed properties, incompatible graph structure)
- **MINOR**: backwards-compatible additions (new optional fields)
- **PATCH**: corrections that do not affect the graph structure (typos, description fixes)

---

## [0.1.2] - 2026-12-05

### Fixed

- `specs/shape.ttl`: `created` and `modified` accept every date datatype
  DCAT 3 allows (`xsd:date`, `xsd:dateTime`, `xsd:gYear`, `xsd:gYearMonth`)
  instead of `xsd:date` only. This schema still writes `xsd:date`; extending
  schemas that record a timestamp (e.g. `dataset/nanoindentation/PMDCo`) no
  longer fail validation. Source:
  [DCAT 3, dcterms:issued / dcterms:modified](https://www.w3.org/TR/vocab-dcat-3/#Property:resource_release_date).

---

## [0.1.1] - 2026-07-21

### Changed

- `x-schema-uri` corrected to reference `schema.oold.generated.json` instead
  of `schema.oold.yaml`; the generated JSON is the canonical versioned artifact.

---

## [0.1.0] - 2026-07-17

### Added

- Initial release.
- `dcat:Dataset` schema with metadata fields: `label`, `description`, `identifier`, `keywords`, `format`, `created`, `modified`, `license`.
- `has_part` field (`dcterms:hasPart`) for linking sub-datasets and documents, with `x-ktype: [dataset, document]`.
