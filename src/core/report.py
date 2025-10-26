from jinja2 import Environment, FileSystemLoader
from pathlib import Path

def render_markdown(template_dir: str, template_name: str, context: dict, out_md_path: str):
    env = Environment(loader=FileSystemLoader(template_dir), autoescape=False, trim_blocks=True, lstrip_blocks=True)
    tmpl = env.get_template(template_name)
    md = tmpl.render(**context)
    out = Path(out_md_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8")
    return str(out)
