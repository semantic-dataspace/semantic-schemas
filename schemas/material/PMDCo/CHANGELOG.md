# Changelog: Material (PMDCo)

All notable changes to this schema are documented here.
Versions follow [Semantic Versioning](https://semver.org/):

- **MAJOR**: breaking changes (renamed fields, removed properties, incompatible graph structure)
- **MINOR**: backwards-compatible additions (new optional fields)
- **PATCH**: corrections that do not affect the graph structure (typos, description fixes)

---

## [Unreleased] - 2026-12-03

### Added

- `material_form` (`dsms:hasMaterialForm`), `quantity` (`dsms:hasQuantity`,
  text such as "several 100 kg") and `origin` (`dsms:hasOrigin`).
- Material types and lots for process routes: `material_type`
  (`prov:specializationOf` → material type KItem) and `derived_from`
  (`prov:wasDerivedFrom` → parent lot(s)). Route steps use types, runs use lots.
- SHACL checks for the new fields.
- Material properties with the same structure as specimen/PMDCo:
  `physical_properties` (`quality_of`, `RO_0000080`) and
  `behavioral_properties` (`characteristic_of`, `RO_0000052`;
  `has_realization`, `BFO_0000054`), values as ScalarValueSpecification
  (`OBI_0001931`, `specifies_value_of` `OBI_0001927`, `OBI_0001937`,
  `qudt:hasUnit`), optional `measured_in` (`OBI_0000312`). Use it for values
  that hold for the whole material (e.g. a supplier datasheet). Values measured
  on one state belong on a specimen.
- Simplified input (`specs/schema.simplified.json`) and transform
  (`specs/transform.simplified.jsonata`). The transform passes all identity
  fields through, so existing OO-LD input still works.
- `derived_from` also accepts specimen KItems.

### Changed

- SHACL: `dcterms:conformsTo` may be a string (material standard) or an IRI
  (schema IRI of a specimen, which is also typed material). Property nodes are
  validated by the specimen shape.

## [0.1.0] - 2026-10-15

### Added

- Initial release.
- `pmdco:PMD_0000000` (Material) root type — the abstract substance identity node
  in the PMDCo duality pattern.
- Core identity fields: `label` (`rdfs:label`), `material_designation` (`dcterms:title`),
  `material_class` enum (Metal / Ceramic / Polymer / Composite / Coating / Other),
  `material_standard` (`dcterms:conformsTo`), `batch_lot` (`dcterms:identifier`),
  `supplier` (`schema:provider`).
- Processing history: `heat_treatment` (`dsms:hasHeatTreatmentDescription`).
- Notes field: `notes` (`rdfs:comment`).
- Supports PMDCo duality: specimens link here via `PMD_0000070` (`is_state_of`);
  chemical compositions link here via `RO_0000080` (`quality_of`).

---
