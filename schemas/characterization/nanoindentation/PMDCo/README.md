# Nanoindentation (PMDCo)

Records **one nanoindentation** (one indent, typically one instrument file):
the specimen it was performed on, the scalar results the instrument software
computed for it (hardness, moduli, depths, works, ...) and its
load-displacement data. Results follow the
[PMDCo measurement pattern](https://github.com/materialdigital/core-ontology/tree/main/patterns/measurement),
so they can be queried by property class across specimens.

<table>
<tr><td><strong>Version</strong></td><td><code>0.1.0</code></td></tr>
<tr><td><strong>Maturity</strong></td><td><code>draft</code></td></tr>
<tr><td><strong>Ontology pattern</strong></td><td><a href="https://github.com/materialdigital/core-ontology/tree/main/patterns/measurement">PMDCo measurement pattern</a></td></tr>
<tr><td><strong>Extends</strong></td><td><a href="../../../process-step/PMDCo/README.md">process-step/PMDCo</a></td></tr>
<tr><td><strong>Includes</strong></td><td><a href="../../../dataset/timeseries/CSVW/README.md">dataset/timeseries/CSVW</a> (the load-displacement data)</td></tr>
<tr><td><strong>Transformers</strong></td><td><a href="https://github.com/semantic-dataspace/semantic-transformers/tree/main/src/semantic_transformers/parsers/characterization/nanoindentation/anton_paar_nht"><code>anton_paar_nht</code></a></td></tr>
</table>

---

## When to use this schema

Use it for one indent: the record is the indentation, like a tensile test in
[`characterization/tensile-test/PMDCo`](../../tensile-test/PMDCo/README.md).
Its load-displacement data is part of the record as a dataset that follows
[`dataset/timeseries/CSVW`](../../../dataset/timeseries/CSVW/README.md).
The session (all indents on a specimen) and the parent experiment are linked
as DSMS linked k-items.

---

## Quick start

Copy [`docs/example.input.json`](docs/example.input.json) and fill in your values:

```json
{
  "test_name": "Specimen 1, Indent #001",
  "specimen_iri": "https://example.org/knowledge/specimen/specimen-1",
  "test_date": "2026-02-26T10:15:33Z",
  "indent_index": 1,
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
| `test_name` | yes | Human-readable name of the indentation |
| `specimen_iri` | yes | IRI of the indented specimen |
| `test_id` | no | Node identifier; derived from `test_name` when omitted |
| `description` | no | Free-text description |
| `test_date` | no | Date and time of the indent (ISO 8601) |
| `indent_index` | no | Number of the indent within the session (1-based) |
| `x_position`, `y_position` | no | Stage coordinates in mm; accepted but not yet written to RDF (no agreed PMDCo pattern yet, see semantic-schemas#11) |
| `analysis_warnings` | no | Warnings reported by the instrument software |
| `results[].name` | yes (per result) | Result name, e.g. `Hardness HIT` |
| `results[].value` | yes (per result) | Numeric value |
| `results[].unit` | yes (per result) | Short code (`GPa`, `mN`, `um`, `um2`, `mN/um`, `%`, `-`, `uJ`, ...) or QUDT unit IRI |
| `results[].type_iri` | no | Quality class IRI; default: looked up from `name` (see below) |
| `format` | no | Instrument file format of the data; default `Anton Paar NHT TXT` |
| `source_file` | no | Name of the instrument file |
| `columns[]` | no | Column descriptions of the load-displacement data, as in [dataset/timeseries/CSVW](../../../dataset/timeseries/CSVW/README.md); the dataset is written only when columns are given |

Result names from the
[DSMS nanoindentation vocabulary](../../../vocabulary/dsms-nanoindentation.ttl)
(`Hardness HIT`, `Indentation Modulus EIT`, `Reduced Modulus Er`, ...; the
names follow ISO 14577) are mapped to their class IRIs by the transform.
Other names are passed through as labels; a DSMS instance resolves them via
its vocabulary service.

In practice the semantic-transformers
[Anton Paar NHT parser](https://github.com/semantic-dataspace/semantic-transformers/tree/main/src/semantic_transformers/parsers/characterization/nanoindentation/anton_paar_nht)
produces this JSON from the instrument file: it reads the header block and
the results, and describes the columns with the mapping profile
`nanoindentation/anton_paar_nht_en`. The specimen IRI is passed to
`Transformer.run()`.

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
Indentation  a obo:OBI_0000070 (assay), chameo:Nanoindentation
  rdfs:label, dcterms:date, dcterms:identifier (indent index), rdfs:comment
  obo:BFO_0000055     ─► evaluant role             (realizes)
                         a obo:OBI_0000067
  obo:OBI_0000293     ─► specimen                  (has specified input)
  obo:OBI_0000299     ─► Measurement datum         (has specified output)
                         a obo:IAO_0000109 ; rdfs:label "Hardness HIT"
    obo:IAO_0000221   ─► quality                   (is quality measurement of)
                         a dnano:HardnessHIT ; obo:RO_0000080 (quality of) ─► specimen
    obo:OBI_0001938   ─► Scalar value specification
                         a obo:OBI_0001931
      obo:OBI_0001937    1.45
      obo:IAO_0000039 ─► unit:GigaPA
      obo:OBI_0001927 ─► the same quality          (specifies value of)
  obo:OBI_0000299     ─► Dataset                   (has specified output)
                         a dcat:Dataset, csvw:Table, obo:IAO_0000100
    dcterms:conformsTo   dataset/timeseries/CSVW
    csvw:tableSchema  ─► ...                       (columns, see dataset/timeseries/CSVW)
```

Where each part comes from:

| Part | Source |
|---|---|
| Assay realizing an evaluant role, specimen as input, measurement data and dataset as outputs | PMDCo [measurement](https://github.com/materialdigital/core-ontology/tree/main/patterns/measurement) and [input and output of processes](https://github.com/materialdigital/core-ontology/tree/main/patterns/input%20and%20output%20of%20processes) patterns |
| Datum → `is quality measurement of` → quality; datum → `has value specification` | PMDCo [measurement datum](https://github.com/materialdigital/core-ontology/tree/main/patterns/measurement%20datum) pattern |
| Numeric value, unit, `specifies value of` the same quality | PMDCo [scalar value specification](https://github.com/materialdigital/core-ontology/tree/main/patterns/scalar%20value%20specification) pattern |
| Quality typed with a class, `quality of` the specimen | PMDCo [material property (quality)](https://github.com/materialdigital/core-ontology/tree/main/patterns/material%20property%20(quality)) pattern; classes from the DSMS nanoindentation vocabulary |
| Dataset and columns | [dataset/timeseries/CSVW](../../../dataset/timeseries/CSVW/README.md) (DCAT, CSVW, QUDT) |

The SHACL shape is derived from the PMDCo measurement, measurement datum and
scalar value specification shapes. It checks, among others, that the
indentation realizes an evaluant role and has the specimen as input, that
each datum is the output of exactly one assay, and that the quality it
measures is the one its value specification specifies.

Example query, hardness of all indents on a specimen:

```sparql
PREFIX obo:   <http://purl.obolibrary.org/obo/>
PREFIX dnano: <https://w3id.org/dsms/nanoindentation/>
SELECT ?indent ?value ?unit WHERE {
  ?indent  obo:OBI_0000293 <https://example.org/knowledge/specimen/specimen-1> ;
           obo:OBI_0000299 ?datum .
  ?datum   obo:IAO_0000221 ?quality ;
           obo:OBI_0001938 [ obo:OBI_0001937 ?value ; obo:IAO_0000039 ?unit ] .
  ?quality a dnano:HardnessHIT .
}
```

---

## Further reading

- [Usage guide](../../../../docs/6_usage-guide.md): how to convert `example.input.json` to RDF and validate it with SHACL
- [Schema patterns](../../../../docs/4_schema-patterns.md): inheritance via `allOf` and composition via `$ref` in a property
- [PMDCo patterns](https://github.com/materialdigital/core-ontology/tree/main/patterns)

---

## Related schemas

- [Tensile Test (PMDCo)](../../tensile-test/PMDCo/README.md): the same measurement pattern for a tensile test
- [Timeseries Dataset (CSVW)](../../../dataset/timeseries/CSVW/README.md): the model of the load-displacement data

See [CHANGELOG](CHANGELOG.md) for history.
