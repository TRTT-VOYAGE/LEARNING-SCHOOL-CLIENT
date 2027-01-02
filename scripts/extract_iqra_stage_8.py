#!/usr/bin/env python3
"""Hash-gated Stage 8 extraction from the official Tanzil Uthmani 1.1 export."""
from __future__ import annotations
import argparse,hashlib,json,pathlib,urllib.request
from datetime import datetime,timezone
from urllib.parse import urlparse
TANZIL_URL="https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&marks=true&sajdah=true&rub=true&tatweel=true&agree=true"
EXPECTED_SHA256="22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc";EXPECTED_BYTES=1396684
EDITION="Tanzil Quran Text — Uthmani";VERSION="1.1"
TRANSLATION={"mode":"runtime","language":"bn","publisher":"QuranEnc.com","translator":"Abu Bakr Zakaria","version":"1.1.1","translation_key":"bengali_zakaria","api_url_template":"https://quranenc.com/api/v1/translation/aya/bengali_zakaria/{surah_number}/{ayah_number}"}
TARGETS={101:("Al-Qari'ah",11),102:("At-Takathur",8),104:("Al-Humazah",9),105:("Al-Fil",5),107:("Al-Ma'un",7),109:("Al-Kafirun",6),111:("Al-Masad",5),114:("An-Nas",6)}
SLUGS={101:"al-qariah",102:"at-takathur",104:"al-humazah",105:"al-fil",107:"al-maun",109:"al-kafirun",111:"al-masad",114:"an-nas"}
class SourceHashMismatch(RuntimeError):pass
def utc_now():return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")
def download_source():
 req=urllib.request.Request(TANZIL_URL,headers={"User-Agent":"TRTT-IQRA-Stage8-Hash-Gate/1.0","Accept":"text/plain"})
 with urllib.request.urlopen(req,timeout=90) as response:
  final=response.geturl()
  if urlparse(final).hostname not in {"tanzil.net","www.tanzil.net"}:raise RuntimeError("Unexpected Tanzil download host")
  raw=response.read()
 if not raw:raise RuntimeError("Tanzil returned an empty source file")
 return raw,final
def verify_source_bytes(raw):
 actual=hashlib.sha256(raw).hexdigest()
 if actual!=EXPECTED_SHA256:raise SourceHashMismatch(f"BLOCKED: Tanzil SHA-256 mismatch; expected={EXPECTED_SHA256}, actual={actual}")
 if len(raw)!=EXPECTED_BYTES:raise SourceHashMismatch(f"BLOCKED: Tanzil byte-size mismatch; expected={EXPECTED_BYTES}, actual={len(raw)}")
 return actual
def parse_tanzil_rows(raw,targets=TARGETS):
 parsed={n:{} for n in targets}
 for line_no,line in enumerate(raw.decode("utf-8-sig").splitlines(),1):
  if not line or line.startswith("#"):continue
  parts=line.split("|",2)
  if len(parts)!=3:raise ValueError(f"Unexpected Tanzil txt-2 row at line {line_no}")
  try:surah,ayah=int(parts[0]),int(parts[1])
  except ValueError as exc:raise ValueError(f"Invalid coordinates at line {line_no}") from exc
  if surah not in targets or ayah==0:continue
  if not parts[2]:raise ValueError(f"Empty Arabic text at {surah}:{ayah}")
  if ayah in parsed[surah]:raise ValueError(f"Duplicate Tanzil row at {surah}:{ayah}")
  parsed[surah][ayah]=parts[2]
 return parsed
def validate_catalogue(catalogue_path, targets=TARGETS):
    catalogue = json.loads(catalogue_path.read_text(encoding="utf-8"))
    rows = catalogue.get("surahs")
    if not isinstance(rows, list):
        raise ValueError("data/surahs.json has no Surah list")
    by_number = {}
    for row in rows:
        number = row.get("number")
        if number in by_number:
            raise ValueError(f"Duplicate Surah catalogue entry: {number}")
        by_number[number] = row
    for number, (name, count) in targets.items():
        row = by_number.get(number)
        if not isinstance(row, dict) or row.get("name") != name or row.get("ayah_count") != count:
            raise ValueError(f"Surah catalogue mismatch for {number}: expected {name}/{count}")


def build_records(raw,targets=TARGETS):
 parsed=parse_tanzil_rows(raw,targets);records={}
 for surah,(name,count) in targets.items():
  expected=set(range(1,count+1));actual=set(parsed[surah])
  if actual!=expected:raise ValueError(f"Incomplete Surah {surah} ({name}); missing={sorted(expected-actual)}, extra={sorted(actual-expected)}")
  for ayah in range(1,count+1):
   arabic=parsed[surah][ayah];key=f"{surah:03d}:{ayah:03d}"
   record={"schema_version":1,"id":f"iqra-{surah:03d}-{ayah:03d}","verse_key":key,"surah_number":surah,"ayah_number":ayah,
   "source":{"publisher":"Tanzil Project","edition":EDITION,"version":VERSION,"url":TANZIL_URL,"reference":key,"text_sha256":hashlib.sha256(arabic.encode("utf-8")).hexdigest(),"artifact_sha256":EXPECTED_SHA256,"cross_check_publisher":"Quran.com","cross_check_url":f"https://quran.com/en/{SLUGS[surah]}","cross_check":"Quran.com Uthmani reference recorded; human review pending."},
   "text_arabic":arabic,"translation":TRANSLATION,"verification":{"verified":False,"reviewed_by":"","reviewed_at":"","evidence_url":""},"evidence_ledger_paths":["LOOP-STATE.md","docs/PR-MERGE-AUTHORITY-AND-EVIDENCE-LEDGER.md"]}
   records[f"{surah:03d}-{ayah:03d}.json"]=json.dumps(record,ensure_ascii=False,indent=2)+"\n"
 expected_total=sum(count for _,count in targets.values())
 if len(records)!=expected_total:raise ValueError(f"Expected {expected_total} ayah records, built {len(records)}")
 return records
def write_records(records,output_dir):
 output_dir.mkdir(parents=True,exist_ok=True)
 for name,content in records.items():
  path=output_dir/name
  if path.exists() and path.read_text(encoding="utf-8")!=content:raise RuntimeError(f"Existing record differs from pinned runner output: {path}")
 written=[]
 for name,content in records.items():
  path=output_dir/name
  if not path.exists():path.write_text(content,encoding="utf-8",newline="\n");written.append(str(path))
 return written
def main():
 parser=argparse.ArgumentParser();parser.add_argument("--output-dir",type=pathlib.Path,default=pathlib.Path("data/iqra-ayahs"));parser.add_argument("--evidence",type=pathlib.Path,default=pathlib.Path("iqra-stage8-source-evidence.json"));args=parser.parse_args()
 ev={"schema":"trtt-iqra-stage8-runner-extraction/v1","timestamp_utc":utc_now(),"source_url":TANZIL_URL,"source_edition":f"Uthmani {VERSION}","expected_sha256":EXPECTED_SHA256,"expected_byte_size":EXPECTED_BYTES,"status":"BLOCKED","extraction_performed":False,"records_written":0}
 try:
  raw,final=download_source();actual=hashlib.sha256(raw).hexdigest();ev.update({"final_url":final,"actual_sha256":actual,"actual_byte_size":len(raw)})
  # Fail closed: parsing is unreachable until pinned hash and byte size match.
  verify_source_bytes(raw);validate_catalogue(pathlib.Path('data/surahs.json'));records=build_records(raw);written=write_records(records,args.output_dir)
  ev.update({"status":"VERIFIED","extraction_performed":True,"surahs":{str(n):{"name":name,"ayahs":count} for n,(name,count) in TARGETS.items()},"expected_ayah_count":57,"records_generated":len(records),"records_written":len(written),"record_filenames":sorted(records),"raw_source_committed":False,"verification_default":False,"quiz_questions":"NOT_CREATED"})
 except Exception as exc:ev.update({"error":f"{type(exc).__name__}: {exc}","status":"BLOCKED","extraction_performed":False,"records_written":0})
 args.evidence.parent.mkdir(parents=True,exist_ok=True);args.evidence.write_text(json.dumps(ev,ensure_ascii=False,indent=2)+"\n",encoding="utf-8");print(json.dumps(ev,ensure_ascii=False,indent=2))
 return 0 if ev["status"]=="VERIFIED" else 1
if __name__=="__main__":raise SystemExit(main())
