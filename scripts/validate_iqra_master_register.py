"""Check IQRA master register arithmetic and alignment with data/surahs.json."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REG=ROOT/"data/iqra-master-register.json"; CAT=ROOT/"data/surahs.json"
def validate(register_path=REG,catalogue_path=CAT):
 r=json.loads(register_path.read_text(encoding="utf-8")); c=json.loads(catalogue_path.read_text(encoding="utf-8")); rows=c["surahs"]; errors=[]
 if r.get("initiative")!="IQRA-001":errors.append("initiative must be IQRA-001")
 p=r.get("policy",{})
 if p.get("one_ayah_per_pr") is not False:errors.append("one_ayah_per_pr must be false")
 if p.get("unit_of_work")!="complete_surah":errors.append("unit_of_work must be complete_surah")
 if p.get("growth_unit")!="surahs":errors.append("growth_unit must be surahs")
 if p.get("growth_stages")!=[1,2,4,8,16]:errors.append("growth stages must be 1,2,4,8,16 Surahs")
 if p.get("current_stage_ceiling_surahs") not in p.get("growth_stages",[]):errors.append("current stage ceiling must be one of the declared growth stages")
 actual=r.get("surahs")
 if not isinstance(actual,list) or len(actual)!=114:return errors+["register must contain exactly 114 Surahs"]
 if [x.get("number") for x in actual]!=list(range(1,115)):errors.append("Surah numbers must be contiguous 1..114")
 for expected,item in zip(rows,actual):
  n=expected["number"]
  if item.get("number")!=n or item.get("name")!=expected["name"]:errors.append(f"Surah {n}: identity/name mismatch")
  if item.get("total_ayahs")!=expected["ayah_count"]:errors.append(f"Surah {n}: total_ayahs mismatch")
  merged,verified,remaining=(item.get(k) for k in ("merged_ayahs","verified_ayahs","remaining_ayahs"))
  if any(type(x)is not int for x in (merged,verified,remaining)):errors.append(f"Surah {n}: counters must be integers");continue
  if not 0<=verified<=merged<=expected["ayah_count"]:errors.append(f"Surah {n}: invalid merged/verified counters")
  if remaining!=expected["ayah_count"]-merged:errors.append(f"Surah {n}: remaining_ayahs arithmetic mismatch")
  ready=item.get("ready_ayahs")
  if not isinstance(ready,list) or any(type(a)is not int or not 1<=a<=expected["ayah_count"] for a in ready):errors.append(f"Surah {n}: ready_ayahs must be valid ayah numbers")
  ranges=item.get("remaining_ayah_ranges")
  if not isinstance(ranges,list) or any(not isinstance(x,list) or len(x)!=2 or any(type(v)is not int for v in x) or not 1<=x[0]<=x[1]<=expected["ayah_count"] for x in ranges):errors.append(f"Surah {n}: invalid remaining_ayah_ranges")
  if item.get("next_ayah_number")!= (merged+1 if merged<expected["ayah_count"] else None):errors.append(f"Surah {n}: next_ayah_number mismatch")
 totals=r.get("totals",{})
 expected_totals={"surahs":114,"ayahs":sum(x["ayah_count"] for x in rows),"merged_ayahs":sum(x.get("merged_ayahs",0) for x in actual),"verified_ayahs":sum(x.get("verified_ayahs",0) for x in actual),"remaining_ayahs":sum(x.get("remaining_ayahs",0) for x in actual),"ready_ayahs":sum(len(x.get("ready_ayahs",[])) for x in actual)}
 for key,value in expected_totals.items():
  if totals.get(key)!=value:errors.append(f"totals.{key} mismatch")
 return errors
if __name__=="__main__":
 e=validate()
 if e:print("FAIL: IQRA master register");print("\n".join("- "+x for x in e));raise SystemExit(1)
 print("PASS: 114-Surah register and all counters match source catalogue")
