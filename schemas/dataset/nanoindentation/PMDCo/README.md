# Nanoindentation Dataset (PMDCo)

Records **one nanoindentation measurement file** (one indent): the
load-displacement time series, the indentation that produced it, and the
scalar results the instrument software computed for this indent (hardness,
modulus, depths, works, ...). Results follow the
[PMDCo measurement pattern](https://github.com/materialdigital/core-ontology/tree/main/patterns/measurement),
so they can be queried by property class across specimens.

<table>
<tr><td><strong>Version</strong></td><td><code>0.2.0</code></td></tr>
<tr><td><strong>Maturity</strong></td><td><code>draft</code></td></tr>
<tr><td><strong>Ontology pattern</strong></td><td><a href="https://github.com/materialdigital/core-ontology/tree/main/patterns">PMDCo</a> measurement + CSVW columns</td></tr>
<tr><td><strong>Extends</strong></td><td><a href="../../timeseries/CSVW/README.md">dataset/timeseries/CSVW</a></td></tr>
<tr><td><strong>Includes</strong></td><td>—</td></tr>
<tr><td><strong>Transformers</strong></td><td><a href="https://github.com/semantic-dataspace/semantic-transformers/tree/main/src/semantic_transformers/parsers/characterization/nanoindentation/anton_paar_nht"><code>anton_paar_nht</code></a></td></tr>
</table>

---

## When to use this schema

Use it for the dataset k-item of a single indent, typically one file exported
by the instrument per indent. The session as a whole (instrument, test
conditions, mean values over all indents) is recorded with the
[Nanoindentation characterization schema](../../../characterization/nanoindentation/PMDCo/README.md);
parent experiment and specimen are linked as DSMS `linked_kitems`.

---

## Quick start

Copy [`docs/example.input.json`](docs/example.input.json) and fill in your values:

```json
{
  "dataset_name": "Indent 001, AA2618 specimen 1",
  "indent_index": 1,
  "timestamp": "2026-02-26T10:15:33Z",
  "x_position": 0.0,
  "y_position": 0.0,
  "specimen_iri": "https://example.org/knowledge/specimen/aa2618-specimen-1",
  "results": [
    { "name": "Hardness HIT", "value": 1.45, "unit": "GPa" }
  ],
  "columns": [
    {
      "name": "Fn (mN)",
      "quantity_kind": "http://qudt.org/vocab/quantitykind/Force",
      "unit_iri": "http://qudt.org/vocab/unit/MilliN"
    }
  ]
}
```

| Field | Required | Description |
|---|---|---|
| `dataset_name` | yes | Human-readable dataset name |
| `dataset_id` | no | Node identifier; derived from `dataset_name` when omitted |
| `description` | no | Free-text description |
| `indent_index` | no | Number of the indent within the session (1-based) |
| `timestamp` | no | Date and time of the indent (ISO 8601) |
| `x_position`, `y_position` | no | Stage coordinates in mm; accepted but not yet written to RDF (no agreed PMDCo pattern yet, see semantic-schemas#11) |
| `format` | no | Instrument file format; default `Anton Paar NHT TXT` |
| `analysis_warnings` | no | Warnings reported by the instrument software |
| `specimen_iri` | no | IRI of the indented specimen |
| `results[].name` | yes (per result) | Result name, e.g. `Hardness HIT` |
| `results[].value` | yes (per result) | Numeric value |
| `results[].unit` | yes (per result) | Short code (`GPa`, `mN`, `um`, `%`, `-`, `uJ`, ...) or QUDT unit IRI |
| `results[].type_iri` | no | Quality class IRI; default: looked up from `name` (see below) |
| `columns[]` | no | Column descriptions of the load-displacement data, as in [dataset/timeseries/CSVW](../../timeseries/CSVW/README.md) |

Result names from the
[DSMS nanoindentation vocabulary](../../../vocabulary/dsms-nanoindentation.ttl)
(`Hardness HIT`, `Elastic Modulus EIT`, `Maximum Depth hmax`, ...) are mapped
to their class IRIs by the transform. Other names are passed through as
labels; a DSMS instance resolves them via its vocabulary service.

In practice the semantic-transformers
[Anton Paar NHT parser](https://github.com/semantic-dataspace/semantic-transformers/tree/main/src/semantic_transformers/parsers/characterization/nanoindentation/anton_paar_nht)
produces this JSON from the instrument file: it reads the header block and
the results, and describes the columns with the mapping profile
`nanoindentation/anton_paar_nht_en`.

---

## Files in this folder

| File | Purpose |
|---|---|
| `docs/example.input.json` | Ready-to-edit example |
| `docs/example_anton_paar_nht_en.txt` | Synthetic Anton Paar NHT indent file (made-up values) for the parser test in `tests/test_transformer_shacl.py` |
| `specs/schema.simplified.json` | Input field reference |
| `specs/transform.simplified.jsonata` | Converts the input to the OO-LD structure |
| `specs/schema.oold.yaml` | Full OO-LD schema definition |
| `specs/shape.ttl` | SHACL validation rules (load with the `dataset/timeseries/CSVW` and `dataset/generic/DCAT` shapes) |

---

## For the curious: how this maps to the ontology

```text
dcat:Dataset, csvw:Table, obo:IAO_0000100 (data set)
  rdfs:label, dcterms:created, dcterms:format, ...
  csvw:tableSchema ─► ...                          (columns, see dataset/timeseries/CSVW)
  obo:OBI_0000312 ─► Indentation                   (is specified output of)
                     a obo:OBI_0000070 (assay), chameo:Nanoindentation
    dcterms:identifier       indent index
    rdfs:comment             analysis warnings
    obo:OBI_0000293     ─►   specimen               (has specified input)
    obo:OBI_0000299     ─►   Measurement datum      (has specified output)
                             a obo:IAO_0000109 ; rdfs:label "Hardness HIT"
      obo:IAO_0000221   ─►   quality                (is quality measurement of)
                             a dnano:HardnessHIT ; obo:RO_0000080 (quality of) ─► specimen
      obo:OBI_0001938   ─►   Scalar value specification
                             a obo:OBI_0001931
        obo:OBI_0001937      1.45
        obo:IAO_0000039 ─►   unit:GigaPA
        obo:OBI_0001927 ─►   the same quality       (specifies value of)
```

Where each part comes from:

| Part | Source |
|---|---|
| Assay with the dataset and the measurement data as specified outputs | PMDCo [measurement](https://github.com/materialdigital/core-ontology/tree/main/patterns/measurement) and [input and output of processes](https://github.com/materialdigital/core-ontology/tree/main/patterns/input%20and%20output%20of%20processes) patterns |
| Datum → `is quality measurement of` → quality; datum → `has value specification` | PMDCo [measurement datum](https://github.com/materialdigital/core-ontology/tree/main/patterns/measurement%20datum) pattern |
| Numeric value, unit, `specifies value of` the same quality | PMDCo [scalar value specification](https://github.com/materialdigital/core-ontology/tree/main/patterns/scalar%20value%20specification) pattern |
| Quality typed with a class, `quality of` the specimen | PMDCo [material property (quality)](https://github.com/materialdigital/core-ontology/tree/main/patterns/material%20property%20(quality)) pattern; classes from the DSMS nanoindentation vocabulary |
| Columns | [dataset/timeseries/CSVW](../../timeseries/CSVW/README.md) (CSVW + QUDT) |

The SHACL shape is derived from the PMDCo measurement, measurement datum and
scalar value specification shapes. It checks, among others, that each datum
is the output of exactly one assay and that the quality it measures is the
one its value specification specifies.

Example query, hardness of all indents on a specimen:

```sparql
PREFIX obo:   <http://purl.obolibrary.org/obo/>
PREFIX dnano: <https://w3id.org/dsms/nanoindentation/>
SELECT ?dataset ?value ?unit WHERE {
  ?dataset obo:OBI_0000312 ?indent .
  ?indent  obo:OBI_0000299 ?datum .
  ?datum   obo:IAO_0000221 ?quality ;
           obo:OBI_0001938 [ obo:OBI_0001937 ?value ; obo:IAO_0000039 ?unit ] .
  ?quality a dnano:HardnessHIT ;
           obo:RO_0000080 <https://example.org/knowledge/specimen/aa2618-specimen-1> .
}
```

---

## Further reading

- [Usage guide](../../../../docs/6_usage-guide.md): how to convert `example.input.json` to RDF and validate it with SHACL
- [Schema patterns](../../../../docs/4_schema-patterns.md): inheritance via `allOf`
- [PMDCo patterns](https://github.com/materialdigital/core-ontology/tree/main/patterns)

---

## Related schemas

- [Timeseries Dataset (CSVW)](../../timeseries/CSVW/README.md): the base this schema extends
- [Nanoindentation (PMDCo)](../../../characterization/nanoindentation/PMDCo/README.md): the session-level characterization with summary results

See [CHANGELOG](CHANGELOG.md) for history.
