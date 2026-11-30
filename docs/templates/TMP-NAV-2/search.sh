#!/usr/bin/env bash
set -e
package_dir=$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
exec python3 - "$package_dir" "$@" <<'PY'
import argparse
import functools
import json
import math
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    print("search.sh: Python package 'jsonschema' is required", file=sys.stderr)
    sys.exit(2)


class QueryError(ValueError):
    pass


def load_json(text):
    def reject_constant(value):
        raise ValueError(f"invalid JSON constant: {value}")
    def finite_float(value):
        number = float(value)
        if not math.isfinite(number):
            raise ValueError(f"number outside supported range: {value}")
        return number
    return json.loads(text, parse_constant=reject_constant, parse_float=finite_float)


def kind(value):
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return "null"


def field_type(schema, field):
    properties = schema.get("properties", {})
    if field not in properties:
        raise QueryError(f"unknown field: {field}")
    definition = properties[field]
    if not isinstance(definition, dict):
        raise QueryError(f"field {field}: expected a typed property schema")
    field_kind = definition.get("type")
    if field_kind == "array":
        items = definition.get("items", {})
        item_kind = items.get("type") if isinstance(items, dict) else None
        if item_kind not in ("string", "number", "integer", "boolean"):
            raise QueryError(f"field {field}: expected a scalar array item type")
        return "array", "number" if item_kind == "integer" else item_kind
    if field_kind not in ("string", "number", "integer", "boolean"):
        raise QueryError(f"field {field}: expected a scalar or scalar-array type")
    return ("number" if field_kind == "integer" else field_kind), None


def compile_filter(value, schema):
    if not isinstance(value, dict) or not value:
        raise QueryError("a filter must be a non-empty object")
    clauses = []
    for field, condition in value.items():
        if field in ("and", "or"):
            if not isinstance(condition, list) or not condition:
                raise QueryError(f"{field} requires a non-empty array of filters")
            clauses.append((field, [compile_filter(child, schema) for child in condition]))
            continue
        field_kind, item_kind = field_type(schema, field)
        target_kind = item_kind if field_kind == "array" else field_kind
        if isinstance(condition, dict):
            if len(condition) != 1:
                raise QueryError(f"field {field}: expected exactly one operator")
            op, operand = next(iter(condition.items()))
        else:
            op, operand = "eq", condition
        if op in ("empty", "nonempty"):
            if operand is not True:
                raise QueryError(f"field {field}: {op} requires true")
        elif op == "eq":
            if kind(operand) != target_kind:
                raise QueryError(f"field {field}: incompatible equality value")
        elif op == "contains":
            if target_kind != "string" or kind(operand) != "string":
                raise QueryError(f"field {field}: contains requires text")
        elif op in ("lt", "lte", "gt", "gte"):
            if target_kind != "number" or kind(operand) != "number":
                raise QueryError(f"field {field}: {op} requires numbers")
        else:
            raise QueryError(f"field {field}: unknown operator {op}")
        clauses.append(("field", (field, field_kind, item_kind, op, operand)))
    return clauses


def checked_value(entry, field, field_kind, item_kind):
    value = entry.get(field)
    if value is None:
        return None
    if kind(value) != field_kind:
        raise ValueError(f"field {field}: expected {field_kind}, got {kind(value)}")
    if field_kind == "array":
        value = [item for item in value if item is not None]
        if any(kind(item) != item_kind for item in value):
            raise ValueError(f"field {field}: expected {item_kind} array elements")
    return value


def evaluate(clauses, entry):
    results = []
    for clause, payload in clauses:
        if clause in ("and", "or"):
            values = [evaluate(child, entry) for child in payload]
            results.append(all(values) if clause == "and" else any(values))
            continue
        field, field_kind, item_kind, op, operand = payload
        value = checked_value(entry, field, field_kind, item_kind)
        if op in ("empty", "nonempty"):
            empty = value is None or value == "" or value == []
            results.append(empty if op == "empty" else not empty)
            continue
        if value is None:
            results.append(False)
            continue
        values = value if field_kind == "array" else [value]
        def matches(item):
            if op in ("eq", "contains") and isinstance(item, str):
                left, right = item.casefold(), operand.casefold()
                return right in left if op == "contains" and field_kind != "array" else left == right
            if op == "eq":
                return item == operand
            return {"lt": lambda: item < operand, "lte": lambda: item <= operand,
                    "gt": lambda: item > operand, "gte": lambda: item >= operand}[op]()
        results.append(any(matches(item) for item in values))
    return all(results)


def check_entry_values(value, definition, path="entry"):
    if value is None:
        raise ValueError(f"{path}: null is not permitted")
    if isinstance(value, str) and value != value.strip() and not definition.get("x-allow-untrimmed", False):
        raise ValueError(f"{path}: leading or trailing whitespace")
    if isinstance(value, dict):
        properties = definition.get("properties", {})
        for key, child in value.items():
            child_schema = properties.get(key, definition.get("additionalProperties", {}))
            check_entry_values(child, child_schema if isinstance(child_schema, dict) else {}, f"{path}.{key}")
    if isinstance(value, list):
        items = definition.get("items", {})
        for index, child in enumerate(value):
            check_entry_values(child, items if isinstance(items, dict) else {}, f"{path}[{index}]")


def main():
    package = Path(sys.argv[1])
    parser = argparse.ArgumentParser(description="Search a NAV package")
    parser.add_argument("--schema", action="store_true", help="print the entry schema")
    parser.add_argument("--term", help="case-insensitive substring search across text fields")
    parser.add_argument("--id", help="exact, case-sensitive identifier")
    parser.add_argument("--filter", action="append", default=[], metavar="JSON")
    parser.add_argument("--filter-file", action="append", default=[], metavar="PATH")
    parser.add_argument("--combine", choices=("and", "or"))
    parser.add_argument("--order", action="append", default=[], metavar="FIELD[:asc|desc]")
    parser.add_argument("--no-validate", action="store_true")
    parser.add_argument("--fail-fast", action="store_true")
    parser.add_argument("--no-results-on-error", action="store_true")
    args = parser.parse_args(sys.argv[2:])
    try:
        schema = load_json((package / "schema.json").read_text(encoding="utf-8"))
        validator_class = jsonschema.validators.validator_for(schema)
        validator_class.check_schema(schema)
        validator = validator_class(schema)
        if args.schema:
            if any([args.term is not None, args.id is not None, args.filter, args.filter_file,
                    args.combine, args.order, args.no_validate, args.fail_fast, args.no_results_on_error]):
                raise QueryError("--schema cannot be combined with search options")
            print(json.dumps(schema, ensure_ascii=False, indent=2))
            return 0
        if args.filter and args.filter_file and not args.combine:
            raise QueryError("--combine is required with both --filter and --filter-file")
        if args.combine and not (args.filter and args.filter_file):
            raise QueryError("--combine requires both --filter and --filter-file")
        arg_filters = [compile_filter(load_json(raw), schema) for raw in args.filter]
        file_filters = [compile_filter(load_json(Path(path).read_text(encoding="utf-8")), schema)
                        for path in args.filter_file]
        orders = []
        for spec in args.order:
            field, sep, direction = spec.partition(":")
            if sep and direction not in ("asc", "desc"):
                raise QueryError(f"invalid order direction: {direction}")
            field_kind, item_kind = field_type(schema, field)
            if field_kind == "array":
                raise QueryError(f"field {field}: cannot order by an array")
            orders.append((field, field_kind, item_kind, direction == "desc"))
        text_fields = []
        if args.term is not None:
            for name, definition in schema.get("properties", {}).items():
                if isinstance(definition, dict) and (definition.get("type") == "string" or
                        definition.get("type") == "array" and isinstance(definition.get("items"), dict)
                        and definition["items"].get("type") == "string"):
                    text_fields.append((name, *field_type(schema, name)))
        if args.id is not None and field_type(schema, "id")[0] != "string":
            raise QueryError("id must be a string field")
        results, errors, seen_ids = [], False, set()
        with (package / "entries.jsonl").open(encoding="utf-8") as source:
            for line_number, line in enumerate(source, 1):
                try:
                    entry = load_json(line)
                    if not isinstance(entry, dict):
                        raise ValueError("entry must be an object")
                    if not args.no_validate:
                        problems = sorted(validator.iter_errors(entry), key=lambda error: list(map(str, error.absolute_path)))
                        if problems:
                            raise ValueError(problems[0].message)
                        check_entry_values(entry, schema)
                        identifier = entry.get("id")
                        if identifier in seen_ids:
                            raise ValueError(f"duplicate id: {identifier}")
                        seen_ids.add(identifier)
                    arg_matches = [evaluate(query, entry) for query in arg_filters]
                    file_matches = [evaluate(query, entry) for query in file_filters]
                    if arg_filters and file_filters:
                        filter_match = (all(arg_matches) and all(file_matches)) if args.combine == "and" else (all(arg_matches) or all(file_matches))
                    else:
                        filter_match = all(arg_matches + file_matches)
                    term_match = True
                    if args.term is not None:
                        matches = []
                        for name, field_kind, item_kind in text_fields:
                            value = checked_value(entry, name, field_kind, item_kind)
                            values = value if field_kind == "array" and value is not None else [value]
                            matches.append(any(v is not None and args.term.casefold() in v.casefold() for v in values))
                        term_match = any(matches)
                    id_match = args.id is None or checked_value(entry, "id", "string", None) == args.id
                    if filter_match and term_match and id_match:
                        for field, field_kind, item_kind, _ in orders:
                            checked_value(entry, field, field_kind, item_kind)
                        results.append(entry)
                except (ValueError, json.JSONDecodeError) as error:
                    errors = True
                    print(f"entries.jsonl:{line_number}: {error}", file=sys.stderr)
                    if args.fail_fast:
                        break
        def compare(left, right):
            for field, field_kind, _, descending in orders:
                a, b = left.get(field), right.get(field)
                if a is None or b is None:
                    comparison = (a is None) - (b is None)
                else:
                    if field_kind == "string":
                        def text_key(text):
                            case = tuple(0 if char.isupper() else 1 if char.islower() else 2
                                         for char in text)
                            return text.casefold(), case, text
                        a, b = text_key(a), text_key(b)
                    comparison = (a > b) - (a < b)
                    if descending:
                        comparison = -comparison
                if comparison:
                    return comparison
            return 0
        results.sort(key=functools.cmp_to_key(compare))
        if not (errors and args.no_results_on_error):
            print(json.dumps(results, ensure_ascii=False, indent=2))
        return 1 if errors else 0
    except (OSError, UnicodeError, ValueError, jsonschema.exceptions.SchemaError) as error:
        print(f"search.sh: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
PY