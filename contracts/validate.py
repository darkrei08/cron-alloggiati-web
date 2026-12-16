from json import load
from pathlib import Path
from xml.etree.ElementTree import fromstring

ROOT = Path(__file__).parent

with (ROOT / "openapi.json").open(encoding="utf-8") as handle:
    openapi = load(handle)
assert openapi["openapi"] == "3.1.0"
assert "/api/v1/jobs" in openapi["paths"]
assert "/api/v1/search" in openapi["paths"]
assert "five calendar years" in openapi["paths"]["/api/v1/archive"]["get"]["description"]
assert "Problem" in openapi["components"]["schemas"]

for name in (
    "job-state.schema.json",
    "archive-manifest.schema.json",
    "worker-dispatch-request.schema.json",
    "worker-dispatch-response.schema.json",
):
    with (ROOT / "schemas" / name).open(encoding="utf-8") as handle:
        schema = load(handle)
    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"

with (ROOT / "fixtures" / "archive-manifest.json").open(encoding="utf-8") as handle:
    manifest = load(handle)
assert manifest["contract_version"] == "0.1.0"
assert len(manifest["sha256"]) == 64

fixtures = sorted((ROOT / "fixtures" / "soap").glob("*.xml"))
assert len(fixtures) == 10
for fixture in fixtures:
    raw = fixture.read_bytes()
    upper = raw.upper()
    for marker in (b"<!DOCTYPE", b"<!ENTITY", b"SYSTEM", b"PUBLIC"):
        assert marker not in upper, f"unsafe XML marker in {fixture.name}"
    fromstring(raw)

print(f"PASS: contracts and {len(fixtures)} SOAP fixtures")
