from pathlib import Path
import importlib.util
p=Path(__file__).resolve().parent;root=p.parent.parent
s=importlib.util.spec_from_file_location('renderer',p/'renderer-snapshot.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);m.ROOT=root/'render';m.render(p/'render-plan.json',root/'outputs/local-V1.mp4')
