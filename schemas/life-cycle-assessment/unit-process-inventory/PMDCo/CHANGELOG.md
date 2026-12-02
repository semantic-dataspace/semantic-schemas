# Changelog: Unit Process Inventory (PMDCo)

All notable changes to this schema are documented here.
Versions follow [Semantic Versioning](https://semver.org/):

- **MAJOR**: breaking changes (renamed fields, removed properties, incompatible graph structure)
- **MINOR**: backwards-compatible additions (new optional fields)
- **PATCH**: corrections that do not affect the graph structure (typos, description fixes)

---

## [0.1.0] - 2026-11-13

### Changed (draft, 2026-12-02)

- `describes_process` (`process` in the simplified input) is a list: one
  inventory can describe several process route steps (e.g. "Pressing and
  Alignment"). A single IRI is still accepted in the simplified input and
  wrapped into a list. The SHACL warning no longer limits it to one value.
- `geography` accepts only ISO 3166-1 alpha-2 country codes and ecoinvent
  regions (GLO, RoW, RER, RNA, RLA, RAS, RAF, RME). The form shows a searchable
  list; the SHACL shape and simplified schema check the code format.

### Added

- Initial draft, modelled on the ORCHESTER Demo 3 LCI data (LCI template 2023,
  Fraunhofer IWKS) and the MPPM–DSMS interface package.
- Uses the DSMS UPLCI vocabulary (`Orchester/LCA/vocabularies/dsms-uplci.ttl`).
