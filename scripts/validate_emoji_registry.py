#!/usr/bin/env python3
"""Validate the starter Emoji Command Universe JSON registry (stdlib only)."""
import json
import sys
from pathlib import Path
REQUIRED = {"command_id","emoji_sequence","canonical_name","meaning_en","meaning_bn","intent","action_contract","domain","permission_class","preconditions","safety_constraints","verification","source_status","bangla_translation_status","provenance","related_records"}
ALLOWED = {"INFORMATIONAL", "DRAFT-ONLY", "DELEGATED-ACTION", "OWNER-ONLY"}
def validate(path: Path):
    data=json.loads(path.read_text(encoding="utf-8")); errors=[]; records=data.get("records")
    if not isinstance(records,list) or not records: return ["records must be a non-empty array"]
    ids=set(); emojis=set(); names=set()
    for i,rec in enumerate(records,1):
        missing=set(REQUIRED)-rec.keys()
        if missing: errors.append(f"record {i}: missing {sorted(missing)}"); continue
        for key in REQUIRED-{"related_records"}:
            if not isinstance(rec[key],str) or not rec[key].strip(): errors.append(f"record {i}: {key} must be non-empty")
        for key,seen,val in [("command_id",ids,rec["command_id"]),("emoji_sequence",emojis,rec["emoji_sequence"]),("canonical_name",names,rec["canonical_name"].casefold())]:
            if val in seen: errors.append(f"record {i}: duplicate {key}: {val}")
            seen.add(val)
        if rec["permission_class"] not in ALLOWED: errors.append(f"record {i}: invalid permission_class")
        if not isinstance(rec["related_records"],list): errors.append(f"record {i}: related_records must be an array")
        if rec["bangla_translation_status"] not in {"PROPOSED_TRANSLATION","OWNER-APPROVED"}: errors.append(f"record {i}: invalid translation status")
    if data.get("counts",{}).get("records_in_this_file") != len(records): errors.append("record count mismatch")
    gov=data.get("governance",{})
    if gov.get("boss_rule_is_command") is not False: errors.append("BOSS RULE must remain outside command records")
    if gov.get("emoji_grants_authority") is not False: errors.append("emoji must never grant authority")
    if data.get("namespace",{}).get("capacity_is_not_population") is not True: errors.append("capacity is not population")
    return errors
if __name__=="__main__":
    target=Path(sys.argv[1]) if len(sys.argv)>1 else Path("data/emoji-command-registry.json")
    problems=validate(target)
    if problems: print("\\n".join("FAIL: "+p for p in problems)); raise SystemExit(1)
    print(f"PASS: {len(json.loads(target.read_text(encoding='utf-8'))['records'])} records; fields, uniqueness and governance invariants")
