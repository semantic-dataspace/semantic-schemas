# Timeseries Dataset (CSVW)

Records **one tabular measurement file** (time series, load-displacement
curve, line scan, model output, ...) as a `dcat:Dataset` and describes
**what each column measures and in which unit**, using the
[W3C CSV on the Web (CSVW)](https://www.w3.org/TR/tabular-metadata/) metadata
vocabulary and [QUDT](https://qudt.org/). The numbers themselves stay in the
attached file or dataframe; only the column descriptions go into the knowledge
graph, so the data can be found by quantity ("all datasets with a force column
in kN") without loading it.

<table>
<tr><td><strong>Version</strong></td><td><code>0.2.0</code></td></tr>
<tr><td><strong>Maturity</strong></td><td><code>draft</code></td></tr>
<tr><td><strong>Ontology pattern</strong></td><td><a href="https://www.w3.org/TR/tabular-metadata/">CSVW</a> Table / Schema / Column + QUDT</td></tr>
<tr><td><strong>Extends</strong></td><td><a href="../../generic/DCAT/README.md">dataset/generic/DCAT</a></td></tr>
<tr><td><strong>Includes</strong></td><td>—</td></tr>
<tr><td><strong>Transformers</strong></td><td>—</td></tr>
</table>

---

## When to use this schema

Use it for any dataset k-item that carries tabular data, regardless of the
experiment. Every lab measures different things, so the schema fixes only the
*column model*; the columns themselves come from the file.

| You have ... | Do this |
|---|---|
| A new file layout (new machine, partner, export template) | Write a **mapping profile** for it in semantic-transformers (`MappingParser`). No new schema. |
| A measurement whose data is a table (e.g. a nanoindentation) | Record the measurement with a **characterization schema** that includes a dataset of this schema, like [`characterization/nanoindentation/PMDCo`](../../../characterization/nanoindentation/PMDCo/README.md) (see below). |
| A kind of data file that always needs extra metadata of its own | Write a **use-case dataset schema** that extends this one (see below). |
| Results computed from the data (Young's modulus, Rp0.2, ...) | Record them on the characterization or evaluation k-item, not here. |

---

## Quick start

Copy [`docs/example.input.json`](docs/example.input.json) and fill in your values:

```json
{
  "dataset_name": "tensile_test_001",
  "format": "ZwickRoell testXpert III TXT",
  "source_file": "tensile_test_001.TXT",
  "columns": [
    {
      "name": "Standardkraft",
      "quantity_kind": "http://qudt.org/vocab/quantitykind/Force",
      "unit_iri": "http://qudt.org/vocab/unit/N"
    },
    {
      "name": "Standardweg",
      "property_iri": "https://w3id.org/pmd/tto/TTO_0000005",
      "quantity_kind": "http://qudt.org/vocab/quantitykind/Displacement",
      "unit_iri": "http://qudt.org/vocab/unit/MilliM"
    }
  ]
}
```

| Field | Required | Description |
|---|---|---|
| `dataset_name` | yes | Human-readable dataset name |
| `dataset_id` | no | Node identifier; derived from `dataset_name` when omitted |
| `description` | no | Free-text description |
| `keywords` | no | Terms describing the dataset |
| `format` | no | File format or export template |
| `source_file` | no | Name of the original instrument or export file |
| `created` | no | Recording date, `YYYY-MM-DD` |
| `columns[].name` | yes (per column) | Column header exactly as in the data |
| `columns[].property_iri` | no | Ontology **class** of the quality the column measures (TTO, PMDCo, EMMO, ...) |
| `columns[].quantity_kind` | no | QUDT **quantity kind** (e.g. `quantitykind/Force`) |
| `columns[].unit_iri` | no | QUDT unit of the values |

`property_iri` and `quantity_kind` can be combined. Use `property_iri` when a
domain ontology has a class for the measured quality (e.g. TTO extension), and
`quantity_kind` for the general physical quantity. Columns without an entry
stay in the data but are not described in the graph.

In practice you rarely write this JSON by hand: `MappingParser` in
semantic-transformers reads the instrument file with a mapping profile and
produces it for you.

---

## Files in this folder

| File | Purpose |
|---|---|
| `docs/example.input.json` | Ready-to-edit example |
| `specs/schema.simplified.json` | Input field reference |
| `specs/transform.simplified.jsonata` | Converts the input to the OO-LD structure |
| `specs/schema.oold.yaml` | Full OO-LD schema definition |
| `specs/shape.ttl` | SHACL validation rules (load with the `dataset/generic/DCAT` shape) |

---

## For the curious: how this maps to the ontology

```text
dcat:Dataset, csvw:Table, obo:IAO_0000100 (data set)
  rdfs:label                 dataset name
  dcterms:source             original file name  (optional)
  dcterms:conformsTo         this schema's URI
  csvw:tableSchema ─► csvw:Schema
    csvw:column ─► csvw:Column  [× 0..N]
      csvw:name                  column header
      qudt:hasQuantityKind  ─► QUDT quantity kind  (optional)
      qudt:hasUnit          ─► QUDT unit  (optional)
      obo:IAO_0000136       ─► node typed with the quality class  (optional)
                               (is about)
```

Where each part comes from:

| Part | Source |
|---|---|
| Table → `csvw:tableSchema` → Schema → `csvw:column` → Column, `csvw:name` | [CSVW metadata vocabulary](https://www.w3.org/TR/tabular-metadata/). The TTO reference dataset describes its raw data table the same way ([S355 example](https://github.com/materialdigital/tensile-test-ontology/tree/main/tensile_test_data)). |
| `qudt:hasQuantityKind`, `qudt:hasUnit` | [QUDT](https://qudt.org/). PMDCo declares `qudt:hasUnit` a sub-property of `obo:IAO_0000039` (has measurement unit label), see the [PMDCo QUDT pattern](https://github.com/materialdigital/core-ontology/tree/main/patterns/qudt%20quantity%20value). With PMDCo loaded, the unit is also found via `IAO_0000039`. |
| `obo:IAO_0000100` (data set) on the dataset | [IAO](http://purl.obolibrary.org/obo/IAO_0000100), as in the TTO reference dataset and the `timeseries-dataset` k-type. It places the dataset in the BFO/IAO hierarchy used by PMDCo (an information content entity). |
| `obo:IAO_0000136` (is about) | [IAO](http://purl.obolibrary.org/obo/IAO_0000136), the PMDCo convention for data that is about a quality. The quality node follows the PMDCo [material property (quality)](https://github.com/materialdigital/core-ontology/tree/main/patterns/material%20property%20(quality)) pattern, where a bearer (`quality of`) and a time (`exists at`) are optional. |

Two modelling rules follow from these sources:

- **A column is data *about* a quality, not the quality itself.** A TTO class
  such as crosshead separation is a length (a BFO quality), so the column is
  never typed with it. Instead the column points to a node of that class via
  `IAO_0000136`.
- **QUDT quantity kinds are individuals, not classes.** They are linked with
  `qudt:hasQuantityKind` and never used as `rdf:type`. The shape rejects them
  as types.

Example query, all datasets with a force column and its unit:

```sparql
PREFIX csvw: <http://www.w3.org/ns/csvw#>
PREFIX qudt: <http://qudt.org/schema/qudt/>
SELECT ?dataset ?name ?unit WHERE {
  ?dataset csvw:tableSchema/csvw:column ?col .
  ?col csvw:name ?name ;
       qudt:hasQuantityKind <http://qudt.org/vocab/quantitykind/Force> .
  OPTIONAL { ?col qudt:hasUnit ?unit }
}
```

For inputs written against v0.1.0, the transform moves a quantity kind given
as `property_iri` to `quantity_kind` automatically and normalises
`https://qudt.org/...` to the canonical `http://qudt.org/...`.

---

## Using it in other schemas

**In a measurement (composition).** A characterization schema records the
measurement as the root and the data file as one of its specified outputs.
The property points to this schema with `$ref`, and its transform writes the
dataset node with `conforms_to` set to this schema's `x-schema-uri`, so this
schema's shape validates it:

```yaml
# schemas/characterization/nanoindentation/PMDCo/specs/schema.oold.yaml
"@context":
  has_dataset:             # obo:OBI_0000299 (has specified output)
    "@id": "http://purl.obolibrary.org/obo/OBI_0000299"
  table_schema: ...        # mirror the column-model terms of this schema
properties:
  has_dataset:
    $ref: "../../../../dataset/timeseries/CSVW/specs/schema.oold.yaml"
```

Declare the dependency in `x-schema-dependencies` and load this schema's
shape (and the DCAT shape) together with the measurement's shape. JSON-LD
does not follow a `$ref` inside a property, so the measurement schema repeats
the `@context` terms of the column model it uses.

**As a dataset with extra metadata (inheritance).** A use-case dataset schema
extends this one with `allOf` and adds only its own fields; it inherits the
column model unchanged:

```yaml
# schemas/dataset/<use-case>/<Ontology>/specs/schema.oold.yaml
allOf:
  - $ref: "../../../timeseries/CSVW/specs/schema.oold.yaml"
```

In both cases the transform emits `table_schema` with the same structure as
this schema's transform, so the columns validate against this schema's
shape. Do not redefine `table_schema`, `column`, `col_name`, `quantity_kind`,
`unit` or `is_about`.

---

## Further reading

- [Usage guide](../../../../docs/6_usage-guide.md): how to convert `example.input.json` to RDF and validate it with SHACL
- [Schema patterns](../../../../docs/4_schema-patterns.md): inheritance via `allOf` and composition via `$ref` in a property
- [CSV on the Web metadata vocabulary](https://www.w3.org/TR/tabular-metadata/)
- [QUDT](https://qudt.org/) and the [PMDCo QUDT pattern](https://github.com/materialdigital/core-ontology/tree/main/patterns/qudt%20quantity%20value)

---

## Related schemas

- [Dataset (DCAT)](../../generic/DCAT/README.md): the base this schema extends
- [Dataset Catalog (DCAT)](../../catalog/DCAT/README.md): groups datasets, e.g. one measurement series
- [Nanoindentation (PMDCo)](../../../characterization/nanoindentation/PMDCo/README.md):
  a measurement that includes its load-displacement data as a dataset of this schema
- [Tensile Test (TTO)](../../../characterization/tensile-test/TTO/README.md):
  process-level schema. The time-series descriptors that the semantic-transformers
  `Transformer` attaches to it still use an older column pattern (`csvw:column`
  directly on the table, unit via `obo:IAO_0000039`).
