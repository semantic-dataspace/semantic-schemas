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
  prov:specializationOf                   material type KItem
  prov:wasDerivedFrom                     parent material(s) / specimen(s)

  ◄── pmdco:PMD_0000070  Specimen KItems (is_state_of)
  ◄── obo:RO_0000080     ChemicalComposition quality nodes (quality_of)
  ◄── obo:RO_0000052     properties (characteristic_of), e.g. datasheet Density

Property ── specified_by_value (PMD_0000077) ──► value specification (OBI_0001931)
  value specification: specifies_value_of (OBI_0001927) ► property,
  OBI_0001937 number, qudt:hasUnit unit
```

The property block is the same as in [specimen/PMDCo](../../specimen/PMDCo/README.md)
(PMDCo test pattern "qualities_and_properties").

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
| `properties` | `@reverse` `RO_0000052` | Nominal or datasheet values (density, magnetic values, …); measured values go into the characterization results |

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

A lot points to the lot(s) it was made from with `derived_from`.

### Material or specimen?

- A process that **adds** other matter, **separates** matter or **changes the
  chemistry on purpose** produces a new material (lot).
- A process that only changes the form or properties (milling, pressing,
  sintering, heat treatment) produces a new **specimen** (state) of the same
  material, see [specimen/PMDCo](../../specimen/PMDCo/README.md).
- Values are stored once. Measured values go into the `results` of the
  characterization that has the material or specimen as input. Material
  `properties` are for values nobody measured in DSMS, e.g. from a supplier
  datasheet.
- Composition is a separate `chemical-composition` KItem that points to the
  material or specimen.

## Simplified input

[`specs/schema.simplified.json`](specs/schema.simplified.json) and
[`specs/transform.simplified.jsonata`](specs/transform.simplified.jsonata):
all identity fields above are passed through unchanged, so OO-LD input still
works. Properties are one list:

```json
{
  "label": "AA2618 bar stock lot 4711",
  "material_class": "Metal",
  "properties": [
    {"type": "Density", "value": 2.76, "unit": "g/cm3"}
  ]
}
```

Property `type` labels and units are the same as for the specimen. Older
inputs `physical_properties` / `behavioral_properties` are still accepted.
