# Specimen (PMDCo)

Records a **specimen**: a state of a material at one point of its life, for
example a test piece, a powder batch after hydrogen decrepitation or a
sintered magnet. It holds the name, the material it is a state of, where it
came from, and the properties measured on this state (mass, dimensions,
density, particle size, magnetic properties, …). Follows the
[Platform MaterialDigital Core Ontology (PMDCo)](https://w3id.org/pmd/co/) and PROV-O.

<table>
<tr><td><strong>Version</strong></td><td><code>0.7.0</code></td></tr>
<tr><td><strong>Maturity</strong></td><td><code>draft</code></td></tr>
<tr><td><strong>Ontology pattern</strong></td><td>
PMDCo TemporallyQualifiedContinuant and qualities/properties (as in the PMDCo
test pattern "qualities_and_properties"),
<a href="https://www.w3.org/TR/prov-o/">PROV-O wasDerivedFrom</a>
</td></tr>
<tr><td><strong>Extends</strong></td><td>—</td></tr>
<tr><td><strong>Includes</strong></td><td>—</td></tr>
<tr><td><strong>Transformers</strong></td><td>—</td></tr>
</table>

### Material or specimen?

- A process that **adds** other matter, **separates** matter or **changes the
  chemistry on purpose** produces a new **material**.
- A process that only changes the form or the properties (milling, pressing,
  sintering, heat treatment) produces a new **specimen** of the same material.
- Each value is stored once, on the item it was measured on. The
  characterization KItem holds the devices, conditions and raw data. A property
  row only links to it (`measured_in`).
- Chemical composition is a separate KItem (chemical-composition/PMDCo) that
  points to the material or specimen.

---

## Quick start

**The fastest way in:** open the notebook.

```bash
pip install jupyterlab
jupyter lab docs/1_specimen_workflow.ipynb
```

The notebook walks through all steps: fill in your data, convert to RDF,
validate against the SHACL shape, and inspect the result.

### Input fields

Copy [`docs/example.input.json`](docs/example.input.json) and fill in your values:

```json
{
  "label": "Sintered magnet 20250301 batch 1",
  "material": "https://example.materials-data.space/knowledge/material/eol-magnets-2102-0072",
  "material_type": "https://example.materials-data.space/knowledge/material/ndfeb-sintered-magnet",
  "source": ["https://example.materials-data.space/knowledge/specimen/green-compact-20250301-batch-1"],
  "specimen_form": "Bulk",
  "properties": [
    {"type": "Mass",         "value": 9.33, "unit": "g"},
    {"type": "Density",      "value": 7.50, "unit": "g/cm3",
     "measured_in": "https://example.materials-data.space/knowledge/characterization-process/density-batch-1"},
    {"type": "Remanence Br", "value": 1.10, "unit": "T",
     "measured_in": "https://example.materials-data.space/knowledge/characterization-process/magnetic-batch-1"}
  ]
}
```

| Field | Required | Description |
|---|---|---|
| `label` | yes | Name of the specimen |
| `material` | no | IRI of the material KItem this specimen is a state of |
| `material_type` | no | IRI of the material type KItem (e.g. "NdFeB sintered magnet") |
| `source` | no | IRI(s) of the specimen(s) or material(s) this specimen was made from |
| `temporal_start`, `temporal_end` | no | Dates (YYYY-MM-DD) this state started and ended |
| `specimen_form` | no | `Bulk`, `Thin Film`, `Coating on Substrate`, `Cross-section`, `Powder`, `Green Compact`, `Other` |
| `surface_preparation` | no | Free text, e.g. grinding and polishing steps |
| `properties` | no | List of `{type, value, unit, measured_in}`, one per measured property |

Property `type` labels:

| Kind | Labels |
|---|---|
| physical (quality) | `Mass`, `Density`, `Length`, `Width`, `Thickness`, `Diameter`, `Particle Size D10`, `Particle Size D50`, `Particle Size D90`, `Surface Roughness Ra`, `Surface Roughness Rq` |
| behavioral (magnetic) | `Remanence Br`, `Normal Coercivity HcB`, `Intrinsic Coercivity HcJ`, `Maximum Energy Product (BH)max`, `Squareness SQ` |

A class IRI is also accepted as `type`. Short units: `mm`, `um`, `nm`, `g`,
`kg`, `mg`, `g/cm3`, `T`, `kA/m`, `J/m3`, `%`; a QUDT unit IRI is also
accepted. `measured_in` is the IRI of the characterization KItem that measured
the value (optional).

Older inputs still work: `physical_properties` (same rows as `properties`) and
`mass_value` / `mass_unit` (deprecated).

### Convert to RDF (Python)

```bash
pip install semantic-schemas
```

```python
import json
from semantic_schemas import Schema

schema = Schema(".")                      # this folder
simplified = json.load(open("docs/example.input.json"))

oold_doc = schema.transform(simplified)   # simplified input → OO-LD
g = schema.to_graph(simplified, base="https://example.org/")
g.serialize(destination="output_specimen.ttl", format="turtle")

conforms, violations = schema.validate(g)
print("Conforms:", conforms)
```

In DSMS the KItem IRI is used as the base instead of `https://example.org/`.

---

## Files in this folder

| File | Purpose |
|---|---|
| `docs/example.input.json` | Ready-to-edit example (start here) |
| `docs/1_specimen_workflow.ipynb` | Step-by-step notebook |
| `specs/schema.simplified.json` | Input field reference |
| `specs/transform.simplified.jsonata` | Converts your input to OO-LD (specimen, properties, values) |
| `specs/schema.oold.yaml` | Full schema definition (expert reference) |
| `specs/shape.ttl` | SHACL validation rules (specimen, properties, value specifications) |

The material schema (material/PMDCo) uses the same property block; its shape
relies on the property shapes in `specs/shape.ttl`.

---

## For the curious: how this maps to the ontology

<details>
<summary>Show the RDF graph pattern</summary>

```text
Specimen  (pmdco:PMD_0000000 material + pmdco:PMD_0000068 TQC)
  rdfs:label ─────────────────────────────── name string
  dcterms:conformsTo ─────────────────────── schema IRI
  is_state_of (PMD_0000070) ─────────────────► Material KItem  [optional]
  prov:specializationOf ─────────────────────► Material type KItem  [optional]
  prov:wasDerivedFrom ───────────────────────► source specimen(s) / material(s)  [optional]
  exists_at (BFO_0000108) ───────────────────► temporal interval  [optional]

Physical property, e.g. Density (PMD_0000597)
  quality_of (RO_0000080) ───────────────────► Specimen
  specified_by_value (PMD_0000077) ──────────► value specification

Behavioral property, e.g. dchar:Remanence (subclass of PMD_0000005)
  characteristic_of (RO_0000052) ────────────► Specimen
  has_realization (BFO_0000054) ─────────────► Characterization KItem  [optional]
  specified_by_value (PMD_0000077) ──────────► value specification

Value specification (OBI_0001931)
  specifies_value_of (OBI_0001927) ──────────► the property
  has_specified_numeric_value (OBI_0001937) ── xsd:double (> 0)
  qudt:hasUnit ──────────────────────────────► QUDT unit IRI
  is_specified_output_of (OBI_0000312) ──────► Characterization KItem  [optional, physical only]
```

The property rows are written with JSON-LD `@reverse` (`physical_properties`
is the reverse of `quality_of`, `behavioral_properties` the reverse of
`characteristic_of`). The triples point from the property to the specimen, and
no back-reference is needed inside a list row.

</details>

---

## Further reading

- [Material (PMDCo)](../../material/PMDCo/README.md): material identity, type and lot; same property block
- [Chemical Composition (PMDCo)](../../chemical-composition/PMDCo/README.md): composition of a material or specimen
- [Characterization Generic (PMDCo)](../../characterization/generic/PMDCo/README.md): the process that measured the values
- [OO-LD primer](../../../docs/2_oold-primer.md): how the schema format works
- [Schema format reference](../../../docs/3_schema-format.md): for schema authors
