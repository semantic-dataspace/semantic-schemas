# Material (PMDCo)

OO-LD schema for the abstract material identity node in the
[PMDCo duality pattern](https://github.com/materialdigital/core-ontology/tree/main/patterns/duality%20object%20material).

A **Material** KItem is the persistent, abstract identity of a substance — independent
of any specific specimen state or batch. Specimens link to it via `is_state_of`
(`PMD_0000070`); chemical compositions link to it via `quality_of` (`RO_0000080`).

## Graph pattern

```text
Material  (pmdco:PMD_0000000)
  rdfs:label                              name
  dcterms:title                           normative designation (e.g. AA2618-T6)
  dsms:hasMaterialClass                   Metal | Ceramic | Polymer | …
  dcterms:conformsTo                      material standard (e.g. EN 573-3)
  dcterms:identifier                      batch / lot ID
  schema:provider                         supplier name
  dsms:hasHeatTreatmentDescription        thermal processing history text
  rdfs:comment                            notes

  ◄── pmdco:PMD_0000070  Specimen KItems (is_state_of)
  ◄── obo:RO_0000080     ChemicalComposition quality nodes (quality_of)
```

## Key fields

| Field | Predicate | Notes |
|---|---|---|
| `label` | `rdfs:label` | Required |
| `material_designation` | `dcterms:title` | Normative name, e.g. `316L`, `AA2618` |
| `material_class` | `dsms:hasMaterialClass` | Enum: Metal / Ceramic / Polymer / Composite / Coating / Other |
| `material_standard` | `dcterms:conformsTo` | e.g. `EN 573-3`, `ASTM B209` |
| `batch_lot` | `dcterms:identifier` | Supplier batch/lot number |
| `supplier` | `schema:provider` | Supplier name |
| `heat_treatment` | `dsms:hasHeatTreatmentDescription` | Thermal processing history |
| `material_form` | `dsms:hasMaterialForm` | e.g. powder, sintered blocks, green compact |
| `quantity` | `dsms:hasQuantity` | Amount as stated by the source (text: `250 kg`, `several 100 kg`) |
| `origin` | `dsms:hasOrigin` | EoL product or site the material comes from |
| `material_type` | `prov:specializationOf` | Lot → its material type (material KItem) |
| `derived_from` | `prov:wasDerivedFrom` | Lot → parent lot(s) (material KItems) |
| `notes` | `rdfs:comment` | Free text |

<table>
<tr><td><strong>Version</strong></td><td><code>0.1.0</code></td></tr>
<tr><td><strong>Maturity</strong></td><td><code>draft</code></td></tr>
</table>

See [CHANGELOG](CHANGELOG.md) for history.

## Namespaces

| Prefix | IRI |
|---|---|
| `pmdco:` | `https://w3id.org/pmd/co/` |
| `dcterms:` | `http://purl.org/dc/terms/` |
| `schema:` | `https://schema.org/` |
| `dsms:` | `https://w3id.org/dsms/material#` |
| `prov:` | `http://www.w3.org/ns/prov#` |
| `obo:` | `http://purl.obolibrary.org/obo/` |

## Material types and lots

Process routes need two levels:

| Level | Example | Used by |
|---|---|---|
| Material **type** | "HD powder" | route steps (inputs/outputs of the type-level `manufacturing-process`) |
| Material **lot** | "HD powder 20250301" (`material_type` → "HD powder") | runs, characterizations, LCA exchanges |

A lot points to the lot(s) it was made from with `derived_from`. Properties
measured on a lot (magnetic values, density, composition) are not fields of
this schema: they are characterization KItems (`characterization/generic`)
with the lot or a specimen as input, and `chemical-composition` KItems.

