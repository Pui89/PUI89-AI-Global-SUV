#!/usr/bin/env python3
"""Offline rights gate, SHA-256 verification and local perception runner; no network/dependencies."""
import argparse, hashlib, json, shlex, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; MF=ROOT/"real-image-evidence/manifest.json"
ALLOWED={"CC0-1.0","CC-BY-4.0","CC-BY-2.0","PUBLIC-DOMAIN"}
def digest(p):
 h=hashlib.sha256()
 with p.open("rb") as f:
  for b in iter(lambda:f.read(1048576),b""): h.update(b)
 return h.hexdigest()
def main():
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument("--write-hashes",action="store_true")
 a.add_argument("--predict-command",help='local command; include {image}, optionally {id}; shell disabled')
 a.add_argument("--output",default="real-image-evidence/runs/predictions.jsonl")
 x=a.parse_args(); d=json.loads(MF.read_text(encoding="utf-8")); imgs=d.get("images",[])
 if not imgs: print("BLOCKED: zero accepted real images; no perception result."); return 2
 errs=[]
 for i in imgs:
  k=i.get("id","<no-id>")
  for f in ("source_page_url","source_file_url","creator","license_id","license_url","rights_evidence_path","sha256"):
   if not i.get(f): errs.append(f"{k}: missing {f}")
  if i.get("license_id") not in ALLOWED: errs.append(f"{k}: license not allowlisted")
  if i.get("commercial_use_verified") is not True: errs.append(f"{k}: commercial rights not human-verified")
  if i.get("third_party_rights_review")!="clear": errs.append(f"{k}: third-party rights review not clear")
  if i.get("attribution_required") and not i.get("attribution"): errs.append(f"{k}: attribution missing")
  p=(ROOT/i.get("path","")).resolve()
  if ROOT.resolve() not in p.parents: errs.append(f"{k}: path escapes repo")
  elif not p.is_file(): errs.append(f"{k}: file missing")
  elif i.get("sha256") and digest(p)!=i["sha256"].lower(): errs.append(f"{k}: SHA-256 mismatch")
  elif not i.get("sha256") and not x.write_hashes: errs.append(f"{k}: hash missing")
 if errs: print("BLOCKED:\n"+"\n".join(" - "+e for e in errs)); return 2
 if x.write_hashes:
  for i in imgs: i["sha256"]=digest((ROOT/i["path"]).resolve())
  MF.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
  print("Hashes recorded:",len(imgs)); return 0
 print("PASS: rights fields and SHA-256 verified:",len(imgs))
 if not x.predict_command: print("Inference not run; provide an installed local model command."); return 0
 cmd0=shlex.split(x.predict_command); out=(ROOT/x.output).resolve()
 if ROOT.resolve() not in out.parents: print("Output path must remain in repository"); return 2
 if not any("{image}" in s for s in cmd0): print("Predictor command must contain {image}"); return 2
 out.parent.mkdir(parents=True,exist_ok=True)
 with out.open("w",encoding="utf-8") as f:
  for i in imgs:
   cmd=[s.replace("{image}",str((ROOT/i["path"]).resolve())).replace("{id}",i["id"]) for s in cmd0]
   r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,check=False)
   f.write(json.dumps({"id":i["id"],"sha256":i["sha256"],"command":cmd,"returncode":r.returncode,"stdout":r.stdout,"stderr":r.stderr,"utc":datetime.now(timezone.utc).isoformat()},ensure_ascii=False)+"\n")
   if r.returncode: return r.returncode
 print("Results:",out.relative_to(ROOT)); return 0
if __name__=="__main__": sys.exit(main())
