#!/usr/bin/env bash
#
# asterwise-python SDK regeneration script.
#
# Source spec: https://api.asterwise.com/openapi-sdk.json
#   (NOT the full /openapi.json — the SDK consumes the curated
#    contract spec; see asterwise-api/_docs/SDK_CONTRACT.md)
#
# Generator: openapi-generator-cli JAR 7.21.0 (pinned in
# openapitools.json). npm wrapper @openapitools/openapi-generator-cli
# is pinned separately (see ASTERWISE_GENERATOR_VERSION below).
#
# Usage:
#   bash scripts/generate.sh           # regenerate in place
#   bash scripts/generate.sh --check   # dry-run, report intended diff
#
# Requirements:
#   - Node.js and npx (openapi-generator-cli npm wrapper)
#   - Java 11+ (openapi-generator JAR runtime)
#
# Environment:
#   ASTERWISE_SDK_SPEC_URL          — override spec URL
#   ASTERWISE_GENERATOR_VERSION     — override npm wrapper version (default 2.17.0)
#
# The npm wrapper reads openapitools.json on first run and downloads
# the pinned JAR version, so regen is deterministic from the spec.

set -euo pipefail

# ============================================================
# Preflight: Java runtime required for openapi-generator JAR
# ============================================================
if ! command -v java > /dev/null 2>&1; then
    cat >&2 <<'EOF'
ERR: Java runtime not found.

The openapi-generator JAR (v7.21.0 per openapitools.json) requires
Java 11+ to run.

To install:
  macOS  — brew install openjdk@17
           echo 'export PATH="/opt/homebrew/opt/openjdk@17/bin:$PATH"' >> ~/.zshrc
  Ubuntu — sudo apt install openjdk-17-jre-headless
  Docker — use the openapitools/openapi-generator-cli image directly

After install, verify with:
  java -version

Then re-run this script.
EOF
    exit 1
fi

if ! java -version 2>&1 | grep -qE 'version "(1[1-9]|[2-9][0-9])'; then
    echo "WARN: Java 11+ recommended. Detected:" >&2
    java -version >&2
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SPEC_URL="${ASTERWISE_SDK_SPEC_URL:-https://api.asterwise.com/openapi-sdk.json}"
GENERATOR="python"
# The package version has one source of truth: pyproject.toml. The generator
# writes it into asterwise/__init__.py (__version__), the User-Agent header
# and the debug report, so bump pyproject.toml first, then regenerate.
PKG_VERSION="$(sed -n 's/^version = "\(.*\)"$/\1/p' "${REPO_ROOT}/pyproject.toml" | head -1)"
if [[ -z "${PKG_VERSION}" ]]; then
    echo "ERR: could not read version from pyproject.toml" >&2
    exit 1
fi
ADDITIONAL_PROPS="packageName=asterwise,projectName=asterwise,packageVersion=${PKG_VERSION},httpUserAgent=asterwise-python/${PKG_VERSION},generateSourceCodeOnly=false,library=urllib3"
# npm wrapper version (JAR version lives in openapitools.json)
ASTERWISE_GENERATOR_VERSION="${ASTERWISE_GENERATOR_VERSION:-2.17.0}"

# API name mapping — restore 0.1.4 acronym handling for KP
# OpenAPI Generator 7.x camelizes the all-caps tag "KP" to
# class KPApi. 0.1.4 shipped KpApi. The CLI has no
# --api-name-mappings flag (7.21.0); we apply the equivalent
# by remapping tag "KP" -> "Kp" in a preprocessed spec copy
# before generation (see prepare_sdk_spec).
#   from asterwise.api.kp_api import KpApi    # still works
#   from asterwise import KpApi               # still works

cd "${REPO_ROOT}"

prepare_sdk_spec() {
    local dest="$1"
    local raw="${dest}.raw"
    curl -sf -H "User-Agent: asterwise-sdk-gen/1.0" "${SPEC_URL}" -o "${raw}"
    python3 - "${raw}" "${dest}" <<'PY'
import json
import re
import sys

raw_path, dest_path = sys.argv[1], sys.argv[2]
with open(raw_path, encoding="utf-8") as f:
    spec = json.load(f)

patched = 0
for methods in spec.get("paths", {}).values():
    for op in methods.values():
        if isinstance(op, dict) and "tags" in op and "KP" in op["tags"]:
            op["tags"] = ["Kp" if t == "KP" else t for t in op["tags"]]
            patched += 1

# A matching request takes each person as birth details or as a nakshatra and
# pada. The generator wraps such a choice in a new class (Person11, Person21),
# and then BirthInput objects are refused: existing code would break. So it is
# generated as BirthInput, and accept_either_person adds the second way.
either = {"#/components/schemas/BirthInput", "#/components/schemas/NakshatraPersonInput"}
people = 0
for schema in spec["components"]["schemas"].values():
    for prop in schema.get("properties", {}).values():
        if {option.get("$ref") for option in prop.get("anyOf", [])} == either:
            del prop["anyOf"]
            prop["allOf"] = [{"$ref": "#/components/schemas/BirthInput"}]
            people += 1
if "NakshatraPersonInput" in spec["components"]["schemas"]:
    nakshatra = spec["components"]["schemas"]["NakshatraPersonInput"]["properties"]["nakshatra"]
    nakshatra.pop("anyOf")
    nakshatra["type"] = "string"
if people != 8:
    raise SystemExit(f"ERR: {people} fields take birth details or a nakshatra, expected 8 (two people in four requests)")

# Asked for one chart_type, the API answers with that chart and null for the rest.
charts = [p for name, p in spec["components"]["schemas"]["DivisionalResponse"]["properties"].items() if re.fullmatch(r"D\d+", name)]
if len(charts) != 16:
    raise SystemExit(f"ERR: {len(charts)} divisional charts, expected 16")
for chart in charts:
    if "anyOf" not in chart:
        about = {k: chart.pop(k) for k in ("title", "description") if k in chart}
        kept = dict(chart)
        chart.clear()
        chart.update(about, anyOf=[kept, {"type": "null"}])

# With `compact` an answer leaves fields out and does not fit its model: it is
# read into CompactAnswer, the same envelope with `data` as a plain dict.
# answer_in_two_sizes makes the methods choose between the two.
schemas = spec["components"]["schemas"]
envelope = json.loads(json.dumps(schemas["ApiResponse_RangeEventsResponse_"]))
envelope["title"] = "CompactAnswer"
envelope["description"] = "The answer to a request with `compact` set to true. See https://docs.asterwise.com/reference/compact-answers/."
envelope["properties"]["data"] = {
    "type": "object",
    "additionalProperties": True,
    "title": "Data",
    "description": "The short answer, exactly as the API sent it",
}
if "CompactAnswer" in schemas:
    raise SystemExit("ERR: the API has its own CompactAnswer now")
schemas["CompactAnswer"] = envelope

# Synastry and composite took TwoPersonRequest up to 0.24.0. The name of their
# argument stays, so two_person_request=... keeps working.
renamed = 0
for methods in spec["paths"].values():
    for op in methods.values():
        body = op.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema", {})
        if body.get("$ref") == "#/components/schemas/TwoChartsRequest":
            op["x-codegen-request-body-name"] = "two_person_request"
            renamed += 1
if renamed != 2:
    raise SystemExit(f"ERR: {renamed} calls take TwoChartsRequest, expected 2 (synastry and composite)")

with open(dest_path, "w", encoding="utf-8") as f:
    json.dump(spec, f)

print(f"==> SDK spec prepared ({patched} operations: tag KP -> Kp)")
PY
}

echo "==> asterwise-python SDK regeneration"
echo "    Spec URL: ${SPEC_URL}"
echo "    Generator: ${GENERATOR}"
echo "    Package version (from pyproject.toml): ${PKG_VERSION}"
echo "    npm wrapper: @openapitools/openapi-generator-cli@${ASTERWISE_GENERATOR_VERSION}"

# Verify spec is reachable
if ! curl -sf -o /dev/null -H "User-Agent: asterwise-sdk-gen/1.0" "${SPEC_URL}"; then
    echo "ERR: Cannot reach SDK spec at ${SPEC_URL}" >&2
    exit 1
fi

run_generator() {
    local out_dir="$1"
    local spec_file
    spec_file="$(mktemp "${TMPDIR:-/tmp}/asterwise-openapi-sdk.XXXXXX.json")"
    trap 'rm -f "${spec_file}" "${spec_file}.raw" 2>/dev/null' RETURN
    prepare_sdk_spec "${spec_file}"
    # How many calls have `compact`, in the body or in the address: answer_in_two_sizes must change them all.
    COMPACT_CALLS="$(python3 - "${spec_file}" <<'PY5'
import json
import sys

with open(sys.argv[1], encoding="utf-8") as f:
    spec = json.load(f)
calls = 0
for methods in spec["paths"].values():
    for op in methods.values():
        body = op.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema", {})
        refs = [option["$ref"] for option in [body, *body.get("anyOf", []), *body.get("allOf", [])] if "$ref" in option]
        fields = {field for ref in refs for field in spec["components"]["schemas"][ref.split("/")[-1]].get("properties", {})}
        fields |= set(body.get("properties", {})) | {parameter.get("name") for parameter in op.get("parameters", [])}
        calls += "compact" in fields
print(calls)
PY5
)"
    npx -y -p "@openapitools/openapi-generator-cli@${ASTERWISE_GENERATOR_VERSION}" \
        openapi-generator-cli generate \
        -i "${spec_file}" \
        -g "${GENERATOR}" \
        -o "${out_dir}" \
        --additional-properties="${ADDITIONAL_PROPS}" \
        --skip-validate-spec
}


# Hand-written UsageApi (asterwise/usage_api.py): the SDK spec leaves out the
# /v1/keys/ account routes, so re-export it from the package root after
# every regeneration.
export_usage_api() {
    python3 - "${REPO_ROOT}/asterwise/__init__.py" <<'PY2'
import sys
from pathlib import Path

init = Path(sys.argv[1])
text = init.read_text(encoding="utf-8")
if "from asterwise.usage_api import" not in text:
    text = text.replace("__all__ = [\n", '__all__ = [\n    "UsageApi",\n', 1)
    text = text.rstrip("\n") + "\n\n# Hand-written (see asterwise/usage_api.py)\nfrom asterwise.usage_api import UsageApi as UsageApi\n"
    init.write_text(text, encoding="utf-8")
    print("==> UsageApi re-exported from asterwise/__init__.py")
PY2
}

# The second way to send a person (see prepare_sdk_spec): the type and the rule
# which way a dict is are hand-written in asterwise/person.py.
accept_either_person() {
    python3 - "${REPO_ROOT}/asterwise/models" <<'PY3'
import re
import sys
from pathlib import Path

models = Path(sys.argv[1])


def change(text, pattern, new, count):
    text, found = re.subn(pattern, new, text)
    if found != count:
        raise SystemExit(f"ERR: {pattern!r} found {found} times, expected {count}")
    return text


text_of = {path: path.read_text(encoding="utf-8") for path in models.glob("*_request.py")}
requests = [path for path, text in text_of.items() if re.search(r"(?m)^    person1: BirthInput = Field\(.*`nakshatra_pada`", text)]
if len(requests) != 4:
    raise SystemExit(f"ERR: expected 4 matching requests, found {sorted(p.stem for p in requests)}")
for path in requests:
    text = text_of[path]
    text = change(
        text,
        r"(?m)^    (person[12]): BirthInput = Field\(",
        r"    \1: EitherPerson = Field(",
        2,
    )
    text = change(
        text,
        r"BirthInput\.from_dict\(obj\[\"(person[12])\"\]\)",
        r'person_from_dict(obj["\1"])',
        2,
    )
    text = change(
        text,
        r"(?m)^from asterwise\.models\.birth_input import BirthInput$",
        "from asterwise.person import EitherPerson, person_from_dict",
        1,
    )
    path.write_text(text, encoding="utf-8")

    name = re.search(r"(?m)^class (\w+)\(", text)[1]
    page = models.parent.parent / "docs" / f"{name}.md"
    page.write_text(
        change(
            page.read_text(encoding="utf-8"),
            r"(?m)^(\*\*person[12]\*\* \| \[\*\*BirthInput\*\*\]\(BirthInput\.md\))",
            r"\1 or [**NakshatraPersonInput**](NakshatraPersonInput.md)",
            2,
        ),
        encoding="utf-8",
    )

path = models / "nakshatra_person_input.py"
text = path.read_text(encoding="utf-8")
text = change(text, r"(?m)^    nakshatra: StrictStr = ", "    nakshatra: Union[StrictInt, StrictStr] = ", 1)
text = change(text, r"(?m)^from typing import Optional, Set$", "from typing import Optional, Set, Union", 1)
text = change(text, r"(?m)^(from pydantic import .*)\bStrictStr$", r"\1StrictInt, StrictStr", 1)
path.write_text(text, encoding="utf-8")
page = models.parent.parent / "docs" / "NakshatraPersonInput.md"
page.write_text(
    change(page.read_text(encoding="utf-8"), r"(?m)^(\*\*nakshatra\*\* \| )\*\*str\*\*", r"\1**int** or **str**", 1),
    encoding="utf-8",
)
print("==> Matching requests take a person as birth details or as a nakshatra")
PY3
}

# Calls that can give a short answer (see prepare_sdk_spec): every method whose
# request has a `compact` field picks the model of its answer with
# asterwise/compact.py. Synastry and composite also take the TwoPersonRequest
# objects of earlier versions. Only objects (InstanceOf): a dict is always read
# as TwoChartsRequest, so a wrong max_orb in it is refused and never dropped.
answer_in_two_sizes() {
    python3 - "${REPO_ROOT}/asterwise" "${COMPACT_CALLS}" <<'PY4'
import re
import sys
from pathlib import Path

package = Path(sys.argv[1])
short = {
    re.search(r"(?m)^class (\w+)\(", text)[1]
    for text in (path.read_text(encoding="utf-8") for path in (package / "models").glob("*.py"))
    if re.search(r"(?m)^    compact: ", text)
}
changed = 0
for path in (package / "api").glob("*_api.py"):
    parts = re.split(r"(?m)^(?=    def )", path.read_text(encoding="utf-8"))
    for i, part in enumerate(parts):
        argument = re.search(r"(?m)^        (\w+): (\w+),$", part)
        if not argument or argument[2] not in short or "_response_types_map" not in part:
            continue
        name, model = argument.groups()
        part, answers = re.subn(r"(?m)^(            '200': )(\"ApiResponse\w+\"),$", rf"\1answer_model({name}, \2),", part)
        # The raw form (_without_preload_content) never reads the answer.
        raw = "_without_preload_content(" in part.split("\n", 1)[0]
        part, returns = re.subn(
            r"(?m)^        :return: Returns the result object\.$",
            "        :return: Returns the result object." if raw else "        :return: Returns the result object. With compact=True it is a\n"
            "                 CompactAnswer, and its data is a plain dict.",
            part,
        )
        if (answers, returns) != (1, 1):
            raise SystemExit(f"ERR: {path.name}, {name}: {answers} answer models and {returns} return lines, expected 1 and 1")
        if model == "TwoChartsRequest":
            part = part.replace(f"{name}: {model},", f"{name}: Union[{model}, InstanceOf[TwoPersonRequest]],", 1)
            part = part.replace(f":type {name}: {model}", f":type {name}: {model} or TwoPersonRequest", 1)
        parts[i] = part
        changed += 1
    text = "".join(parts)
    if "answer_model(" in text:
        first = re.search(r"(?m)^from asterwise\.models\.", text).start()
        needed = "from asterwise.compact import answer_model\n"
        if "InstanceOf[" in text:
            needed = "from pydantic import InstanceOf\n" + needed
        text = text[:first] + needed + text[first:]
        path.write_text(text, encoding="utf-8")
expected = int(sys.argv[2])
if not expected or changed != 3 * expected:
    raise SystemExit(f"ERR: {expected} calls have compact, {changed} methods changed, expected three forms of each call")
print(f"==> {changed // 3} calls read a short answer into CompactAnswer")
PY4
}

# Optional dry-run mode
if [[ "${1:-}" == "--check" ]]; then
    echo "==> Dry-run mode: regenerating to /tmp/asterwise-py-check and diffing"
    OUT="/tmp/asterwise-py-check-$$"
    trap "rm -rf '${OUT}'" EXIT
    run_generator "${OUT}"
    echo ""
    echo "==> Diff against committed source (high-level):"
    diff -rq asterwise/ "${OUT}/asterwise/" 2>&1 | head -50 || true
    echo ""
    echo "==> Test directory diff:"
    diff -rq test/ "${OUT}/test/" 2>&1 | head -30 || true
    echo ""
    echo "==> Dry-run complete. Re-run without --check to apply."
    exit 0
fi

# In-place regeneration
echo "==> Regenerating in place..."
run_generator .
export_usage_api
accept_either_person
answer_in_two_sizes

echo ""
echo "==> Regeneration complete."
echo "==> Next steps:"
echo "    1. Review the diff: git status && git diff"
echo "    2. Version ${PKG_VERSION} was written from pyproject.toml (bump it there, then regenerate)"
echo "    3. Update CHANGELOG.md"
echo "    4. Smoke test: pip install -e . && python -c 'import asterwise; print(asterwise.__version__)'"
echo "    5. Build + publish: python -m build && twine upload dist/*"
