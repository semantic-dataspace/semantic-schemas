# Manufacturing Generic (PMDCo)

Records a **manufacturing process step** (its name, description, input and output
materials, position in a process chain, and quantitative conditions) following the
[Platform MaterialDigital Core Ontology (PMDCo)](https://w3id.org/pmd/co/).

<table>
<tr><td><strong>Version</strong></td><td><code>0.3.0</code></td></tr>
<tr><td><strong>Maturity</strong></td><td><code>draft</code></td></tr>
<tr><td><strong>Ontology pattern</strong></td><td>
<a href="https://github.com/materialdigital/core-ontology/tree/main/patterns/input%20and%20output%20of%20processes">PMDCo input and output of processes</a>
</td></tr>
<tr><td><strong>Extends</strong></td><td>—</td></tr>
<tr><td><strong>Includes</strong></td><td>—</td></tr>
<tr><td><strong>Transformers</strong></td><td>—</td></tr>
</table>

## Quick start

**The fastest way in:** open the notebook.

```bash
pip install jupyterlab
jupyter lab docs/1_process_workflow.ipynb
```

The notebook walks through every step: fill in your data, convert to RDF,
validate, and inspect the result, with explanation between each step.

### Input fields

Copy [`docs/example.input.json`](docs/example.input.json) and fill in your values:

```json
{
  "process_name": "Sintering and Annealing batch 1",
  "description":  "Green compacts are heated below the melting point …",
  "inputs":       ["https://example.org/materials/anisotropic-green-compacts-batch-1"],
  "outputs":      ["https://example.org/materials/sintered-magnet-batch-1"],
  "preceded_by":  ["https://example.org/processes/pressing-of-fine-powder-batch-1"],
  "device":       "https://example.org/devices/sintering-furnace",
  "process_attributes": [
    { "name": "Temperature", "value": 1080, "unit": "Degree Celsius (°C)" },
    { "name": "Energy",      "value": 26,   "unit": "Kilowatt-hour (kWh)" }
  ]
}
```

| Field | Required | Description |
|---|---|---|
| `process_name` | yes | Human-readable process name |
| `description` | no | Free-text description of what the process does |
| `inputs` | no | IRIs of input materials or specimens (existing knowledge-graph nodes) |
| `outputs` | no | IRIs of output materials or specimens (existing knowledge-graph nodes) |
| `preceded_by` | no | IRIs of immediately preceding process nodes |
| `device` | no | IRI of the production device used (`schema:instrument`) |
| `process_attributes` | no | List of quantitative process parameters |
| `process_attributes[].name` | yes (per entry) | Parameter name; a process-parameter vocabulary label (e.g. `"Temperature"`, `"Energy"`) resolves to the parameter IRI |
| `process_attributes[].type_iri` | no | Explicit parameter type IRI when the name is not a vocabulary label |
| `process_attributes[].value` | no | Numeric value |
| `process_attributes[].unit` | no | Measurement-unit vocabulary label or full QUDT IRI |
| `process_id` | no | Custom IRI slug (auto-derived from `process_name` if omitted) |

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
conforms, _, _ = pyshacl.validate(g, shacl_graph=shapes)
print("Conforms:", conforms)
```

## Files in this folder

| File | Purpose |
|---|---|
| `docs/example.input.json` | Ready-to-edit example (start here) |
| `docs/1_process_workflow.ipynb` | Step-by-step notebook |
| `specs/schema.simplified.json` | Input field reference |
| `specs/transform.simplified.jsonata` | Converts your input to the structured format |
| `specs/schema.oold.yaml` | Full schema definition (expert reference) |
| `specs/shape.ttl` | SHACL validation rules |

## Design: non-composite

This schema is **non-composite**: input materials, output materials, and preceding
processes are referenced by IRI, not embedded. They are independent knowledge items
with their own schemas (e.g. `specimen/PMDCo`). The process schema only records
the connections between them and any quantitative conditions.

This mirrors the approach of `chemical-composition/PMDCo`: one schema describes one
concept fully; cross-concept links are IRIs pointing to separately managed nodes.

## For the curious: how this maps to the ontology

<details>
<summary>Show the RDF graph pattern</summary>

PMDCo pattern used: **Input and Output of Processes**
<https://github.com/materialdigital/core-ontology/tree/main/patterns/input%20and%20output%20of%20processes>

```text
ManufacturingProcess  (pmdco:PMD_0000029)
  rdfs:label ───────────────────────────── name string
  rdfs:comment ─────────────────────────── description string  (optional)
  has_specified_input  (OBI_0000293) ────► Material / Specimen IRI  [× 0..N]
  has_specified_output (OBI_0000299) ────► Material / Specimen IRI  [× 0..N]
  preceded_by          (BFO_0000062) ────► ManufacturingProcess IRI  [× 0..N]
  schema:instrument ───────────────────► Device IRI  [× 0..1]
  has_process_condition (PMD_0000016) ───► ProcessCondition (PMD_0000013)  [× 0..N]
    rdfs:label ──────── parameter name
    qudt:value ──────── xsd:double
    qudt:hasUnit ─────── unit string
```

Key decisions:

- `has_specified_input` / `has_specified_output` are OBI properties (`OBI_0000293` /
  `OBI_0000299`), as specified by the PMDCo "Input and Output of Processes" pattern.
  These replace the mixed `RO_0002233` / `RO_0002234` and EMMO properties seen in
  earlier data, providing a single canonical ontology reference.
- `preceded_by` (`BFO_0000062`) expresses ordering in the process chain without
  requiring a separate workflow wrapper node.
- `device` uses `schema:instrument` (the object that helped the agent perform the
  action). Use it for production devices; characterization steps keep
  `measurement_device` (`chameo:usesInstrument`).
- Process routes and runs: the same schema describes a route step (type level:
  inputs/outputs are material *types*) and a run of that step (inputs/outputs are
  material *lots* or specimens). See `material/PMDCo` (`material_type`,
  `derived_from`) and `workflow/OBI` for the ordered route.
- Material or specimen as output: a step that adds or separates matter, or
  changes the chemistry on purpose, outputs a new material. A step that only
  changes form or properties outputs a specimen (a new state of the same
  material, `specimen/PMDCo`).
- `ProcessCondition` nodes (`PMD_0000013`) carry quantitative parameters via QUDT
  `value` / `hasUnit`, consistent with QUDT usage already present in PMDCo data.

</details>

## Further reading

- [OO-LD primer](../../../docs/2_oold-primer.md): how the schema format works
- [Schema format reference](../../../docs/3_schema-format.md): for schema authors
- [PMDCo Input and Output of Processes pattern](https://github.com/materialdigital/core-ontology/tree/main/patterns/input%20and%20output%20of%20processes)
- [PMDCo Process Chain pattern](https://github.com/materialdigital/core-ontology/tree/main/patterns/process%20chain): for modelling parallel and serial sub-processes
