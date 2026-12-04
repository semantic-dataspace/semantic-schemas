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

Measured values (density, magnetic values, particle size, …) are stored once,
here in `results`. Each result is about a property of the first input: a
quality is `quality_of` the input, a behavioral property (e.g. remanence) is
`characteristic_of` it. The specimen or material page lists this
characterization under "Connected items". `properties` on the specimen or
material hold only values that no characterization measured (dimensions,
datasheet values). Give `type_iri` to set the property class explicitly, e.g.
`https://w3id.org/dsms/characterization#Remanence`.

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
  has_specified_output (OBI_0000299) ► MeasurementDatum (IAO_0000109)  [× 0..N, results]
    is_about (IAO_0000136) ► property node  a <property class>
      quality_of (RO_0000080) or characteristic_of (RO_0000052) ► first input
    has_value_specification (OBI_0001938) ► ScalarValueSpecification (OBI_0001931)
      OBI_0001937 value;  IAO_0000039 unit
```

`obi:Assay` (`OBI_0000070`) is the OBI class for any planned process that
produces a measurement as output. It is the common superclass of tensile tests,
hardness measurements, microscopy sessions, and so on.

---

## Further reading

- [Tensile Test (TTO)](../tensile-test/TTO/README.md): a worked specialisation of this schema
- [OO-LD primer](../../../../docs/2_oold-primer.md): how the schema format works
- [Schema format reference](../../../../docs/3_schema-format.md): folder and naming conventions
