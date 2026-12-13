import argparse,json,hashlib,shutil,os
from pathlib import Path
p=argparse.ArgumentParser(description="Restore local-only project assets from an authorized local backup; never downloads or overwrites.")
p.add_argument("--source-root",type=Path,required=True)
p.add_argument("--apply",action="store_true",help="Copy verified files; default is dry run.")
args=p.parse_args()
root=Path(__file__).resolve().parents[1];source=args.source_root.expanduser().resolve()
manifest=json.loads((root/"docs/asset-manifest.json").read_text())
def sha(path):
 h=hashlib.sha256()
 with path.open("rb") as f:
  for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
 return h.hexdigest()
counts={"restored":0,"available":0,"missing":0,"mismatch":0,"existing_different":0,"skipped_links":0}
for e in manifest:
 if e["status"]=="local-link":counts["skipped_links"]+=1;continue
 rel=Path(e["path"]);dest=root/rel;src=source/rel
 if rel.is_absolute() or ".." in rel.parts:raise ValueError(rel)
 if dest.exists():
  counts["available" if dest.is_file() and sha(dest)==e["sha256"] else "existing_different"]+=1
  continue
 if not src.is_file():counts["missing"]+=1;continue
 if sha(src)!=e["sha256"]:counts["mismatch"]+=1;continue
 if args.apply:dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
 counts["restored"]+=1
print(json.dumps(counts,ensure_ascii=False,indent=2))
print("Applied." if args.apply else "Dry run only. Pass --apply to copy verified missing files.")
print("Symbolic links and runtime tools need separate configuration.")

