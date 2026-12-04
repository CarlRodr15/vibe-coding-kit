import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

SKILLS = [
    "auditoria-seguridad",
    "auditoria-ui",
    "auditoria-rendimiento",
    "pre-lanzamiento",
]

GUIAS = [
    "00-setup-entorno-local.md",
    "01-claude-global-y-seguridad.md",
    "02-skills-propios.md",
    "03-plantillas-proyectos.md",
    "04-preparacion-proyectos-reales.md",
    "05-manual-operativo-diario.md",
    "06-checklist-produccion.md",
]

PLANTILLAS = [
    "CLAUDE.md",
    "SPEC.md",
    "PLAN.md",
    ".mcp.json",
    "ci.yml",
]

SECRET_PATTERNS = [
    re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]


def check_no_bom(path: Path):
    raw = path.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM detectado en {path}"


def validar_claude_global():
    cg = REPO / "claude-global"
    claude_md = cg / "CLAUDE.md"
    assert claude_md.exists() and claude_md.stat().st_size > 200, "Falta claude-global/CLAUDE.md"
    check_no_bom(claude_md)

    settings_path = cg / "settings.json"
    assert settings_path.exists(), "Falta claude-global/settings.json"
    check_no_bom(settings_path)
    settings = json.loads(settings_path.read_text(encoding="utf-8"))
    perms = settings.get("permissions", {})
    deny = perms.get("deny", [])
    assert isinstance(deny, list) and len(deny) > 0, "settings.json debe definir reglas permissions.deny"

    for s in SKILLS:
        f = cg / "skills" / s / "SKILL.md"
        assert f.exists() and f.stat().st_size > 200, f"Falta skill global: {f}"
        check_no_bom(f)
        txt = f.read_text(encoding="utf-8")
        assert txt.startswith("---"), f"Frontmatter invalido en {f}"
        assert "disable-model-invocation: true" in txt, f"Falta disable-model-invocation en {f}"

    print("[OK] claude-global (CLAUDE.md, settings.json con escudo deny y 4 skills) verificados.")


def validar_guias_y_plantillas():
    for g in GUIAS:
        f = REPO / "guias" / g
        assert f.exists() and f.stat().st_size > 300, f"Guia invalida o faltante: {f}"
        check_no_bom(f)

    for p in PLANTILLAS:
        f = REPO / "plantillas" / p
        assert f.exists() and f.stat().st_size > 50, f"Plantilla invalida o faltante: {f}"
        check_no_bom(f)

    mcp = json.loads((REPO / "plantillas" / ".mcp.json").read_text(encoding="utf-8"))
    assert isinstance(mcp, dict), "plantillas/.mcp.json debe ser un objeto JSON valido"

    ci_txt = (REPO / "plantillas" / "ci.yml").read_text(encoding="utf-8")
    assert "jobs:" in ci_txt and "on:" in ci_txt, "plantillas/ci.yml no contiene estructura de workflow valida"

    print("[OK] 7 guias y 5 plantillas (incluyendo .mcp.json y ci.yml) verificadas.")


def validar_seguridad_git():
    res = subprocess.run(
        ["git", "ls-files"],
        cwd=str(REPO),
        capture_output=True,
        text=True,
        check=True,
    )
    tracked = [line.strip() for line in res.stdout.splitlines() if line.strip()]
    forbidden_names = {".env", ".env.local", ".env.production", "credentials.json", ".credentials.json"}

    for rel in tracked:
        p = REPO / rel
        name = p.name.lower()
        assert name not in forbidden_names, f"ALERTA: archivo sensible rastreado en Git: {rel}"
        assert not name.endswith((".pem", ".key")), f"ALERTA: llave privada rastreada en Git: {rel}"

        if rel == "scripts/test-kit.py" or not p.exists():
            continue
        try:
            content = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat in SECRET_PATTERNS:
            assert not pat.search(content), f"ALERTA: posible secreto detectado en {rel}"

    print("[OK] Auditoria de seguridad y privacidad Git aprobada (0 secretos o credenciales rastreadas).")


def main():
    validar_claude_global()
    validar_guias_y_plantillas()
    validar_seguridad_git()
    print("\n=== TODAS LAS PRUEBAS DE VIBE-CODING-KIT PASARON CON EXITO ===")


if __name__ == "__main__":
    main()