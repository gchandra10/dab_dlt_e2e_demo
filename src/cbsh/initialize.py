from pathlib import Path
import yaml, re, sys
base=Path(__file__).resolve().parent

## If statement is needed to initialize the consumer conf files only once
source="consumer"
conf_dir=base.parent/"cbsh"/f"{source}"/"conf"

var_dir=base.parent/"cbsh"/"common"/"conf"
vars_yaml=var_dir/"variables_common.yml"

tpl_dir=conf_dir; 
out_dir=conf_dir

vars_map = {}
if vars_yaml.exists():
    print(vars_yaml)
    data = yaml.safe_load(vars_yaml.read_text()) or {}
    for k,v in (data.get("variables") or {}).items():
        vars_map[k] = (v or {}).get("default")

pat = re.compile(r"\{\{\s*([A-Za-z0-9_]+)\s*\}\}")

for tpl in tpl_dir.rglob("*.template"):
    txt = tpl.read_text()
    def repl(m):
        key = m.group(1)
        if key not in vars_map: raise KeyError(f"Missing variable: {key}")
        return str(vars_map[key])
    rendered = pat.sub(repl, txt)
    out_path = out_dir / tpl.with_suffix("").with_suffix(".json").name
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(rendered)
    print(f"Created {out_path}")
