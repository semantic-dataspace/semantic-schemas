# Characterization Generic (PMDCo)

Records a **single characterization activity** (a measurement, mechanical test, or
analysis) following the
[Platform MaterialDigital Core Ontology (PMDCo)](https://w3id.org/pmd/co/) and
the [OBI Assay](http://purl.obolibrary.org/obo/OBI_0000070) class.

<table>
<tr><td><strong>Version</strong></td><td><code>0.4.0</code></td></tr>
<tr><td><strong>Maturity</strong></td><td><code>draft</code></td></tr>
<tr><td><strong>Ontology pattern</strong></td><td><a href="https://github.com/materialdigital/core-ontology/tree/main/patterns/measurement">PMDCo measurement pattern</a></td></tr>
<tr><td><strong>Extends</strong></td><td>—</td></tr>
<tr><td><strong>Includes</strong></td><td>—</td></tr>
<tr><td><strong>Transformers</strong></td><td>—</td></tr>
</table>
Specialised schemas can extend this one via JSON Schema `$ref` + `allOf` to add
domain-specific result fields.

---

## Quick start

Copy [`docs/example.input.json`](docs/example.input.json) and fill in your values:

```json
{
  "step_name": "Tensile test specimen 1",
  "inputs":    ["https://example.org/specimens/316L-tensile-bar-1"],
  "conditions": [
    { "name": "Test Standard", "unit": "ISO 6892-1" },
    { "name": "Strain Rate",   "value": 0.00025, "unit": "1/s" }
  ]
}
```

| Field | Required | Description |
|---|---|---|
| `step_name` | yes | Human-readable name for this step |
| `description` | no | Free-text description |
| `inputs` | no | IRIs of specimens or materials being characterised |
| `preceded_by` | no | IRIs of steps that come immediately before this one |
| `conditions` | no | Quantitative test conditions (name, value, unit) |
| `step_id` | no | Custom IRI slug; auto-derived from `step_name` if omitted |
| `measurement_device` | no | IRI or list of IRIs of the instrument(s) used (chameo:usesInstrument), e.g. two analysers for O/N/H and C |
| `results` | no | Scalar measurement results (name, value, unit) |
| `outputs` | no | IRIs of datasets or specimens produced |

Measured values of a specimen or material (density, magnetic values, particle
size, …) are stored once, as properties on that specimen or material, with
`measured_in` pointing to this characterization (see `specimen/PMDCo`). This
KItem holds the devices, conditions and raw data. `results` is for values that
belong to the test itself.

---

## Files in this folder

| File | Purpose |
|---|---|
| `docs/example.input.json` | Ready-to-edit example |
| `specs/schema.simplified.json` | Input field reference |
| `specs/transform.simplified.jsonata` | Converts your input to the structured format |
| `specs/schema.oold.yaml` | Full schema definition |
| `specs/shape.ttl` | SHACL validation rules |

For a full worked example with a notebook, see
[`characterization/tensile-test/TTO/`](../tensile-test/TTO/README.md).

---

## For the curious: how this maps to the ontology

```text
Assay  (obi:OBI_0000070)
  rdfs:label ───────────────────────── name string
  rdfs:comment ────────────────────── description string  (optional)
  has_specified_input (OBI_0000293) ► Specimen/Material IRI  [× 0..N]
  chameo:usesInstrument ────────────► Measurement device IRI  [× 0..N]
  preceded_by         (BFO_0000062) ► Assay IRI  [× 0..N]
  has_process_condition (PMD_0000016) ► ProcessCondition (PMD_0000013)  [× 0..N]
    rdfs:label   condition name
    qudt:value   xsd:double
    qudt:hasUnit unit string
```

`obi:Assay` (`OBI_0000070`) is the OBI class for any planned process that
produces a measurement as output. It is the common superclass of tensile tests,
hardness measurements, microscopy sessions, and so on.

---

## Further reading

- [Tensile Test (TTO)](../tensile-test/TTO/README.md): a worked specialisation of this schema
- [OO-LD primer](../../../../docs/2_oold-primer.md): how the schema format works
- [Schema format reference](../../../../docs/3_schema-format.md): folder and naming conventions
