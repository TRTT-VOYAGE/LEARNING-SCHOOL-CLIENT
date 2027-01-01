"""Fail-closed structural validator for one-ayah IQRA records."""
import argparse,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; CAT=ROOT/"data/surahs.json"; RECORDS=ROOT/"data/iqra-ayahs"
def load_catalogue(path=CAT):
 p=json.loads(path.read_text(encoding="utf-8")); rows=p.get("surahs")
 if p.get("total_surahs")!=114 or not isinstance(rows,list) or len(rows)!=114:raise ValueError("catalogue must contain exactly 114 Surahs")
 out={}
 for r in rows:
  n,c=r.get("number"),r.get("ayah_count")
  if type(n)is not int or type(c)is not int or not 1<=n<=114 or c<1 or n in out:raise ValueError("invalid or duplicate Surah metadata")
  out[n]=c
 if set(out)!=set(range(1,115)):raise ValueError("Surah numbers must be contiguous 1..114")
 return out
def validate_record(r,expected_surah=None,expected_ayah=None,catalogue=None):
 e=[]
 if not isinstance(r,dict):return ["record must be a JSON object"]
 cat=catalogue or load_catalogue()
 keys=("schema_version","id","surah_number","ayah_number","source","text_arabic","translation","question","verification")
 for k in keys:
  if k not in r:e.append("missing required field: "+k)
 if e:return e
 if r["schema_version"]!=1:e.append("schema_version must equal 1")
 s,a=r["surah_number"],r["ayah_number"]
 if type(s)is not int or s not in cat:e.append("surah_number must be an integer from 1 to 114")
 if type(a)is not int or type(s)is not int or s not in cat or not 1<=a<=cat.get(s,0):e.append("ayah_number is outside the selected Surah range")
 if type(s)is int and type(a)is int:
  if r["id"]!=f"iqra-{s:03d}-{a:03d}":e.append(f"id must equal iqra-{s:03d}-{a:03d}")
  if expected_surah is not None and s!=expected_surah:e.append("record Surah does not match filename")
  if expected_ayah is not None and a!=expected_ayah:e.append("record ayah does not match filename")
 src=r["source"]
 if not isinstance(src,dict) or not all(isinstance(src.get(k),str) and src[k].strip() for k in ("edition","url","reference","text_sha256")):e.append("source must include edition, url, reference and text_sha256")
 elif not re.fullmatch(r"[0-9a-f]{64}",src["text_sha256"]):e.append("source.text_sha256 must be a lowercase SHA-256 hex digest")
 if not isinstance(r["text_arabic"],str) or not r["text_arabic"].strip():e.append("text_arabic must be non-empty")
 tr=r["translation"]
 if not isinstance(tr,dict) or not all(isinstance(tr.get(k),str) and tr[k].strip() for k in ("language","edition","text")):e.append("translation must include language, edition and text")
 q=r["question"]
 if not isinstance(q,dict):e.append("question must be an object")
 else:
  o,c=q.get("options"),q.get("correct_option")
  if not isinstance(q.get("prompt"),str) or not q["prompt"].strip():e.append("question.prompt must be non-empty")
  if not isinstance(o,list) or len(o)!=4 or not all(isinstance(x,str) and x.strip() for x in o):e.append("question.options must contain exactly four non-empty strings")
  elif len(set(o))!=4:e.append("question.options must be unique")
  if not isinstance(o,list) or c not in o:e.append("question.correct_option must exactly match one option")
 v=r["verification"]
 if not isinstance(v,dict) or type(v.get("verified"))is not bool:e.append("verification.verified must be a boolean")
 elif v["verified"] and not all(isinstance(v.get(k),str) and v[k].strip() for k in ("reviewed_by","reviewed_at","evidence_url")):e.append("verified=true requires reviewer, timestamp and evidence_url")
 return e
def validate_directory(directory=RECORDS,catalogue_path=CAT):
 cat=load_catalogue(catalogue_path); errors=[]; ids=set(); verses=set()
 if not directory.exists():return []
 for p in sorted(directory.glob("*.json")):
  m=re.fullmatch(r"(\d{3})-(\d{3})\.json",p.name)
  if not m:errors.append(f"{p}: filename must be SSS-AAA.json");continue
  s,a=map(int,m.groups())
  try:r=json.loads(p.read_text(encoding="utf-8"))
  except (OSError,json.JSONDecodeError) as ex:errors.append(f"{p}: invalid JSON: {ex}");continue
  errors.extend(f"{p}: {x}" for x in validate_record(r,s,a,cat))
  if isinstance(r,dict):
   rid=r.get("id")
   if isinstance(rid,str):
    if rid in ids:errors.append(f"{p}: duplicate record id {rid}")
    ids.add(rid)
   if type(r.get("surah_number"))is int and type(r.get("ayah_number"))is int:
    v=(r["surah_number"],r["ayah_number"])
    if v in verses:errors.append(f"{p}: duplicate Surah:ayah {v[0]}:{v[1]}")
    verses.add(v)
 return errors
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--records",type=Path,default=RECORDS);ap.add_argument("--catalogue",type=Path,default=CAT);a=ap.parse_args()
 errors=validate_directory(a.records,a.catalogue)
 if errors:print("FAIL: IQRA ayah validation");print("\n".join("- "+x for x in errors));return 1
 print("PASS: IQRA ayah records satisfy structural and answer-key rules");return 0
if __name__=="__main__":raise SystemExit(main())
