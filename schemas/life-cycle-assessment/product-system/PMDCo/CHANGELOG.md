# Changelog: LCA Product System (PMDCo)

All notable changes to this schema are documented here.
Versions follow [Semantic Versioning](https://semver.org/):

- **MAJOR**: breaking changes (renamed fields, removed properties, incompatible graph structure)
- **MINOR**: backwards-compatible additions (new optional fields)
- **PATCH**: corrections that do not affect the graph structure (typos, description fixes)

---

## [0.1.0] - 2026-11-13

### Changed (draft, 2026-12-02)

- New optional `route` (`uplci:hasRoute`) → workflow KItem of the process
  route. Inventory order and "supplied by" links follow the route step order.
- Reference unit symbols map to full QUDT IRIs (the SDK resolves vocabulary
  values by full IRI or label, not by CURIE).
- README field table matches the minimal profile.

### Added

- Initial draft, modelled on the ORCHESTER Demo 3 LCI data (LCI template 2023,
  Fraunhofer IWKS) and the MPPM–DSMS interface package.
- Uses the DSMS UPLCI vocabulary (`Orchester/LCA/vocabularies/dsms-uplci.ttl`).
