"""
Integration tests: full Transformer pipeline → SHACL validation.

test_shacl.py validates the JSONata transform path only (example.input.json →
OO-LD → graph).  These tests cover the path that the notebook exercises:
parser → Transformer → graph, including the csvw:Table timeseries descriptor
that _add_timeseries_nodes() appends via OBI_0000299.

Both semantic_transformers and the example instrument file must be present;
individual tests are skipped otherwise.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import rdflib

SCHEMAS_ROOT     = Path(__file__).parent.parent / "schemas"

TTO_SCHEMA_DIR   = SCHEMAS_ROOT / "characterization" / "tensile-test" / "TTO"
PMDCO_SCHEMA_DIR = SCHEMAS_ROOT / "characterization" / "tensile-test" / "PMDCo"
BASE_SCHEMA_DIR  = SCHEMAS_ROOT / "characterization" / "generic" / "PMDCo"
TTO_CSV_FILE     = TTO_SCHEMA_DIR   / "docs" / "example_tensile_test.TXT"
PMDCO_CSV_FILE   = PMDCO_SCHEMA_DIR / "docs" / "example_tensile_test.TXT"


def _load_shapes(*shape_files: Path) -> rdflib.Graph:
    shapes = rdflib.Graph()
    for f in shape_files:
        shapes.parse(str(f))
    return shapes


def _shacl_violations(report: rdflib.Graph) -> list[str]:
    SH = rdflib.Namespace("http://www.w3.org/ns/shacl#")
    lines = []
    for res in report.subjects(rdflib.RDF.type, SH.ValidationResult):
        msg  = report.value(res, SH.resultMessage)
        path = report.value(res, SH.resultPath)
        prop = str(path).rsplit("/", 1)[-1].rsplit("#", 1)[-1] if path else None
        lines.append(str(msg) + (f"  [{prop}]" if prop else ""))
    return lines


# ---------------------------------------------------------------------------
# TTO schema: TestXpertIII parser
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def tto_transformer_result():
    pytest.importorskip("semantic_transformers")
    if not TTO_CSV_FILE.exists():
        pytest.skip(f"example CSV not found: {TTO_CSV_FILE}")

    from semantic_transformers import Transformer
    from semantic_transformers.parsers.characterization.tensile_test.testxpert_iii import (
        TestXpertIIIParser,
    )

    return Transformer(
        parser=TestXpertIIIParser(),
        semantic_schema=TTO_SCHEMA_DIR,
    ).run(
        TTO_CSV_FILE,
        base="https://example.org/",
        specimen_iri="https://example.org/specimens/example-specimen",
    )


def test_tto_transformer_graph_conforms_to_shacl(tto_transformer_result):
    """Transformer output (parser + timeseries nodes) must pass TTO SHACL."""
    pyshacl = pytest.importorskip("pyshacl")

    shapes = _load_shapes(
        TTO_SCHEMA_DIR  / "specs" / "shape.ttl",
        BASE_SCHEMA_DIR / "specs" / "shape.ttl",
    )
    conforms, report, _ = pyshacl.validate(
        tto_transformer_result.flat_graph,
        shacl_graph=shapes,
        inference="rdfs",
    )

    violations = _shacl_violations(report)
    assert conforms, "SHACL violations in Transformer output:\n" + "\n".join(
        f"  - {v}" for v in violations
    )


def test_tto_transformer_graph_has_specimen(tto_transformer_result):
    """Graph must contain the specimen IRI passed via overrides."""
    OBI = rdflib.Namespace("http://purl.obolibrary.org/obo/OBI_")
    flat = tto_transformer_result.flat_graph
    specimen = rdflib.URIRef("https://example.org/specimens/example-specimen")
    assert (None, OBI["0000293"], specimen) in flat


def test_tto_transformer_graph_has_timeseries_table(tto_transformer_result):
    """Transformer must add a csvw:Table node linked via OBI_0000299."""
    CSVW = rdflib.Namespace("http://www.w3.org/ns/csvw#")
    OBI  = rdflib.Namespace("http://purl.obolibrary.org/obo/OBI_")
    flat = tto_transformer_result.flat_graph
    table_nodes = list(flat.subjects(rdflib.RDF.type, CSVW.Table))
    assert len(table_nodes) == 1, f"expected 1 csvw:Table, got {len(table_nodes)}"
    table = table_nodes[0]
    assert (None, OBI["0000299"], table) in flat


# ---------------------------------------------------------------------------
# PMDCo schema: TestXpertIII parser
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def pmdco_transformer_result():
    pytest.importorskip("semantic_transformers")
    if not PMDCO_CSV_FILE.exists():
        pytest.skip(f"example CSV not found: {PMDCO_CSV_FILE}")

    from semantic_transformers import Transformer
    from semantic_transformers.parsers.characterization.tensile_test.testxpert_iii import (
        TestXpertIIIParser,
    )

    return Transformer(
        parser=TestXpertIIIParser(),
        semantic_schema=PMDCO_SCHEMA_DIR,
    ).run(
        PMDCO_CSV_FILE,
        base="https://example.org/",
        specimen_iri="https://example.org/specimens/example-specimen",
    )


def test_pmdco_transformer_graph_conforms_to_shacl(pmdco_transformer_result):
    """Transformer output (parser + timeseries nodes) must pass PMDCo SHACL."""
    pyshacl = pytest.importorskip("pyshacl")

    shapes = _load_shapes(
        PMDCO_SCHEMA_DIR / "specs" / "shape.ttl",
        BASE_SCHEMA_DIR  / "specs" / "shape.ttl",
    )
    conforms, report, _ = pyshacl.validate(
        pmdco_transformer_result.flat_graph,
        shacl_graph=shapes,
        inference="rdfs",
    )

    violations = _shacl_violations(report)
    assert conforms, "SHACL violations in PMDCo Transformer output:\n" + "\n".join(
        f"  - {v}" for v in violations
    )


def test_pmdco_transformer_graph_has_specimen(pmdco_transformer_result):
    """Graph must contain the specimen IRI passed via overrides."""
    OBI = rdflib.Namespace("http://purl.obolibrary.org/obo/OBI_")
    flat = pmdco_transformer_result.flat_graph
    specimen = rdflib.URIRef("https://example.org/specimens/example-specimen")
    assert (None, OBI["0000293"], specimen) in flat


def test_pmdco_transformer_graph_has_timeseries_table(pmdco_transformer_result):
    """Transformer must add a csvw:Table node linked via OBI_0000299."""
    CSVW = rdflib.Namespace("http://www.w3.org/ns/csvw#")
    OBI  = rdflib.Namespace("http://purl.obolibrary.org/obo/OBI_")
    flat = pmdco_transformer_result.flat_graph
    table_nodes = list(flat.subjects(rdflib.RDF.type, CSVW.Table))
    assert len(table_nodes) == 1, f"expected 1 csvw:Table, got {len(table_nodes)}"
    table = table_nodes[0]
    assert (None, OBI["0000299"], table) in flat


# ---------------------------------------------------------------------------
# dataset/timeseries/CSVW: MappingParser with a built-in mapping profile
# ---------------------------------------------------------------------------

TIMESERIES_SCHEMA_DIR = SCHEMAS_ROOT / "dataset" / "timeseries" / "CSVW"
DCAT_SCHEMA_DIR       = SCHEMAS_ROOT / "dataset" / "generic" / "DCAT"


@pytest.fixture(scope="module")
def timeseries_transformer_result():
    st = pytest.importorskip("semantic_transformers")
    if not hasattr(st, "MappingParser"):
        pytest.skip("installed semantic_transformers has no MappingParser yet")
    if not TTO_CSV_FILE.exists():
        pytest.skip(f"example CSV not found: {TTO_CSV_FILE}")

    return st.Transformer(
        parser=st.MappingParser.from_profile("tensile_test/zwick_testxpert3_de"),
        semantic_schema=TIMESERIES_SCHEMA_DIR,
    ).run(TTO_CSV_FILE, base="https://example.org/")


def test_timeseries_transformer_graph_conforms_to_shacl(timeseries_transformer_result):
    pyshacl = pytest.importorskip("pyshacl")
    shapes = _load_shapes(
        TIMESERIES_SCHEMA_DIR / "specs" / "shape.ttl",
        DCAT_SCHEMA_DIR / "specs" / "shape.ttl",
    )
    conforms, report, _ = pyshacl.validate(
        timeseries_transformer_result.flat_graph, shacl_graph=shapes, inference="rdfs"
    )
    assert conforms, "\n".join(_shacl_violations(report))


def test_timeseries_transformer_graph_has_one_table_with_described_columns(
    timeseries_transformer_result,
):
    """Columns come from the schema transform only; the Transformer adds none."""
    g = timeseries_transformer_result.flat_graph
    CSVW = rdflib.Namespace("http://www.w3.org/ns/csvw#")
    QUDT = rdflib.Namespace("http://qudt.org/schema/qudt/")
    IS_ABOUT = rdflib.URIRef("http://purl.obolibrary.org/obo/IAO_0000136")

    tables = set(g.subjects(rdflib.RDF.type, CSVW.Table))
    assert len(tables) == 1
    schemas = set(g.objects(next(iter(tables)), CSVW.tableSchema))
    assert len(schemas) == 1
    columns = {c: str(g.value(c, CSVW.name)) for c in g.objects(next(iter(schemas)), CSVW.column)}
    assert len(columns) == 6

    by_name = {name: c for c, name in columns.items()}
    force = by_name["Standardkraft"]
    assert g.value(force, QUDT.hasQuantityKind) == rdflib.URIRef(
        "http://qudt.org/vocab/quantitykind/Force"
    )
    assert g.value(force, QUDT.hasUnit) == rdflib.URIRef("http://qudt.org/vocab/unit/N")

    # A column with an ontology class points to a quality node of that class;
    # the column itself is never typed with the class.
    extension = by_name["Standardweg"]
    quality = g.value(extension, IS_ABOUT)
    assert (quality, rdflib.RDF.type, rdflib.URIRef("https://w3id.org/pmd/tto/TTO_0000005")) in g
    assert set(g.objects(extension, rdflib.RDF.type)) == {CSVW.Column}


# ---------------------------------------------------------------------------
# characterization/nanoindentation/PMDCo: Anton Paar NHT indent parser
# ---------------------------------------------------------------------------

NANO_SCHEMA_DIR = SCHEMAS_ROOT / "characterization" / "nanoindentation" / "PMDCo"
NANO_FILE       = NANO_SCHEMA_DIR / "docs" / "example_anton_paar_nht_en.txt"
NANO_PARSER_MODULE = "semantic_transformers.parsers.characterization.nanoindentation.anton_paar_nht"


@pytest.fixture(scope="module")
def nano_transformer_result():
    st = pytest.importorskip("semantic_transformers")
    ap = pytest.importorskip(NANO_PARSER_MODULE)
    if not hasattr(ap, "DEFAULT_PROFILE"):
        pytest.skip("installed semantic_transformers reads the Anton Paar table without a mapping profile")

    return st.Transformer(
        parser=ap.AntonPaarNHTIndentParser(),
        semantic_schema=NANO_SCHEMA_DIR,
    ).run(
        NANO_FILE,
        base="https://example.org/",
        specimen_iri="https://example.org/specimens/specimen-1",
    )


def test_nano_transformer_graph_conforms_to_shacl(nano_transformer_result):
    """Parser + Transformer output must pass the nanoindentation, CSVW and DCAT shapes."""
    pyshacl = pytest.importorskip("pyshacl")
    shapes = _load_shapes(
        NANO_SCHEMA_DIR / "specs" / "shape.ttl",
        TIMESERIES_SCHEMA_DIR / "specs" / "shape.ttl",
        DCAT_SCHEMA_DIR / "specs" / "shape.ttl",
    )
    conforms, report, _ = pyshacl.validate(
        nano_transformer_result.flat_graph, shacl_graph=shapes, inference="rdfs"
    )
    assert conforms, "\n".join(_shacl_violations(report))


def test_nano_transformer_graph_describes_each_column_once(nano_transformer_result):
    """Columns come from the parser's mapping profile via the schema transform only."""
    g = nano_transformer_result.flat_graph
    CSVW = rdflib.Namespace("http://www.w3.org/ns/csvw#")
    QUDT = rdflib.Namespace("http://qudt.org/schema/qudt/")
    IS_ABOUT = rdflib.URIRef("http://purl.obolibrary.org/obo/IAO_0000136")

    tables = set(g.subjects(rdflib.RDF.type, CSVW.Table))
    assert len(tables) == 1
    schemas = set(g.objects(next(iter(tables)), CSVW.tableSchema))
    assert len(schemas) == 1
    columns = {str(g.value(c, CSVW.name)): c for c in g.objects(next(iter(schemas)), CSVW.column)}
    assert set(columns) == {"Time", "Pd", "Fn", "FnRef", "SegmentID"}
    assert len(set(g.subjects(rdflib.RDF.type, CSVW.Column))) == 5

    force = columns["Fn"]
    assert g.value(force, QUDT.hasQuantityKind) == rdflib.URIRef(
        "http://qudt.org/vocab/quantitykind/Force"
    )
    assert g.value(force, QUDT.hasUnit) == rdflib.URIRef("http://qudt.org/vocab/unit/MilliN")

    depth = columns["Pd"]
    quality = g.value(depth, IS_ABOUT)
    assert (quality, rdflib.RDF.type, rdflib.URIRef(
        "https://w3id.org/emmo/domain/nanoindentation#EMMO_ef4c77a5-c561-5edc-8bac-456c20e02ed1"
    )) in g
    assert set(g.objects(depth, rdflib.RDF.type)) == {CSVW.Column}
