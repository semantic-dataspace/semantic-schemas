# Chemical Composition (PMDCo)

Records the **chemical composition of a material or specimen** (which
elements it contains and in what proportions) following the
[Platform MaterialDigital Core Ontology (PMDCo)](https://w3id.org/pmd/co/).

<table>
<tr><td><strong>Version</strong></td><td><code>0.3.0</code></td></tr>
<tr><td><strong>Maturity</strong></td><td><code>draft</code></td></tr>
<tr><td><strong>Ontology pattern</strong></td><td>—</td></tr>
<tr><td><strong>Extends</strong></td><td>—</td></tr>
<tr><td><strong>Includes</strong></td><td>—</td></tr>
<tr><td><strong>Transformers</strong></td><td>—</td></tr>
</table>
---

## Quick start

**The fastest way in:** open the notebook.

```bash
pip install jupyterlab
jupyter lab docs/1_chemical_composition_workflow.ipynb
```

The notebook walks you through every step: fill in your data, convert to RDF,
and validate, with explanation between each step.

### Input fields

Copy [`docs/example.input.json`](docs/example.input.json) and fill in your values:

```json
{
  "material_name": "316L Stainless Steel",
  "material_uri": "https://dsms.example.com/knowledge/abc123/mat-316l-stainless-steel",
  "elements": [
    { "symbol": "Fe", "value": 65.345, "unit": "mass%" },
    { "symbol": "Cr", "value": 17.0,   "unit": "mass%" },
    { "symbol": "Ni", "value": 12.0,   "unit": "mass%" },
    { "symbol": "Mo", "value": 2.5,    "unit": "mass%" }
  ]
}
```

| Field | Required | Description |
|---|---|---|
| `material_name` | yes | Human-readable name for the material |
| `material_uri` | no | Full kitem IRI of the material **or specimen** in the knowledge graph. Provide this when the item already exists as a kitem so `quality_of` and every mass proportion link to the real node. If omitted, a slug-based local IRI is derived from `material_name` for standalone RDF use. |
| `elements` | yes | List of element fractions, one entry per element |
| `elements[].symbol` | yes | IUPAC element symbol (e.g. `"Fe"`, `"Cr"`) |
| `elements[].value` | yes | Fraction value, 0–100 |
| `elements[].unit` | yes | `"mass%"`, `"vol%"`, or `"mol%"` (same for all elements) |
| `comp_id` | no | Custom ID for the composition node (auto-derived from `material_name` if omitted) |

72 PMDCo-mapped elements are supported.
See [`specs/schema.simplified.json`](specs/schema.simplified.json) for the full list.

### Convert to RDF (Python)

```bash
pip install jsonata-python rdflib pyyaml pyshacl
```

```python
import jsonata, json, yaml, rdflib, pyshacl

# Transform your input → structured JSON
expr = open("specs/transform.simplified.jsonata").read()
data = json.load(open("docs/example.input.json"))
oold = jsonata.Jsonata(expr).evaluate(data)

# Convert to RDF
context = yaml.safe_load(open("specs/schema.oold.yaml"))["@context"]
g = rdflib.Dataset()
g.parse(data=json.dumps({"@context": context, **oold}), format="json-ld")
g.serialize(destination="output.ttl", format="turtle")

# Validate
shapes = rdflib.Graph().parse("specs/shape.ttl")
conforms, _, _ = pyshacl.validate(g, shacl_graph=shapes, inference="rdfs")
print("Conforms:", conforms)
```

---

## Files in this folder

| File | Purpose |
|---|---|
| `docs/example.input.json` | Ready-to-edit example (start here) |
| `docs/1_chemical_composition_workflow.ipynb` | Step-by-step notebook |
| `docs/example.oold.json` | Fully converted OO-LD example (reference) |
| `specs/schema.simplified.json` | Input field reference |
| `specs/transform.simplified.jsonata` | Converts your input to the structured format |
| `specs/schema.oold.yaml` | Full schema definition (expert reference) |
| `specs/shape.ttl` | SHACL validation rules |

---

## Supported units

| Input label | Meaning |
|---|---|
| `mass%` | mass percentage — UO_0000163 (w/w) |
| `vol%` | volume percentage — UO_0000165 (v/v) |

---

## For the curious: how this maps to the ontology

<details>
<summary>Show the RDF graph pattern</summary>

Original PMDCo pattern:
<https://github.com/materialdigital/core-ontology/tree/main/patterns/chemical%20composition>

```text
ChemicalComposition (PMD_0000551)
  quality_of ──────────────────► <material or specimen kitem IRI>  (ro:0000080)
  is_subject_of ───────────────► ChemicalCompositionSpecification (PMD_0025002)
    has_member ──────────────────► FractionValueSpecification (PMD_0025997)  [× N]
      value                         xsd:double, range 0–100
      unit                          UO IRI  (mass% · vol% · mol%)
      element ─────────────────────► PortionOfChemicalElement  (rdf:type = element IRI)
        part_of ──────────────────► <material or specimen kitem IRI>  (same as quality_of above)
        has_relational_quality ───► MassProportion (PMD_0020102)   (@reverse of towards)
          towards (RO_0002503) ───► PortionOfChemicalElement
          relational_quality_of ──► <material or specimen kitem IRI>  (PMD_0025999)
          specified_by_value ─────► FractionValueSpecification  (back-ref)
```

The mass proportion follows the PMDCo test pattern "qualities_and_properties":
it is a relational quality *of* the material (or specimen) *towards* the
element portion. `has_relational_quality` on the element is written with
JSON-LD `@reverse`, so the triple is `proportion towards element`.

v0.3.0: `quality_of` now points to a material kitem IRI rather than an inline blank node with a label.
Provide `material_uri` in your input to link to the real material kitem.

Key decisions:

- Element identity is encoded in the `rdf:type` of the `PortionOfChemicalElement`
  node (e.g. `pmdco:PMD_0020026` for Iron), not as a string literal.
- `MassProportion` links each element portion back to its fraction value via
  `specified_by_value`.
- SHACL validation requires `inference="rdfs"` because some shapes target
  superclasses (`Proportion`, `PortionOfSingleChemicalElement`) and rely on
  subclass reasoning to match the specific subtypes used in the data.

</details>

---

## Further reading

- [Step-by-step guide](../../../docs/simplified-input-guide.md): fill in data → convert → validate
- [OO-LD primer](../../../docs/2_oold-primer.md): how the schema format works
- [Schema format reference](../../../docs/3_schema-format.md): for schema authors
