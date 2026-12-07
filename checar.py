#!/usr/bin/env python3
"""checar.py: confere o "pronto quando" de cada aula, sem chamar modelo nenhum.

  python3 checar.py ambiente               o que está instalado (aula 1 e 2)
  python3 checar.py aula1 <arquivo>        4 tarefas numeradas: chat, cowork ou code, e o porquê
  python3 checar.py pasta                  você está numa pasta de projeto, não na pasta pessoal (aula 2)
  python3 checar.py aula3                  trava do .env no lugar (rode dentro de padaria/)
  python3 checar.py negado < saida.json    a chave não apareceu na resposta do claude -p (aula 3)
  python3 checar.py aula5                  os testes da padaria passam (rode dentro de padaria/)
  python3 checar.py aula6                  INVENTARIO.md cita os arquivos e tem diagrama (dentro de padaria/)
  python3 checar.py foto                   guarda uma foto (hash) de cada arquivo da pasta (aula 6)
  python3 checar.py intacto                nenhum arquivo mudou desde a foto (modo plan, aula 6)
  python3 checar.py aula7 <comando>        o seu CLI responde contra a API local (aula 7)

Sai com 0 quando passa e 1 quando falta algo; a última linha diz o quê.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

KIT = Path(__file__).resolve().parent


def ok(msg):
    print("OK: " + msg)
    sys.exit(0)


def falta(msg):
    print("FALTA: " + msg)
    sys.exit(1)


def ambiente():
    for nome, cmd in (("claude", ["claude", "--version"]), ("python3", ["python3", "--version"]), ("git", ["git", "--version"])):
        if shutil.which(cmd[0]):
            v = subprocess.run(cmd, capture_output=True, text=True).stdout.strip() or "instalado"
            print(f"{nome}: ok ({v.splitlines()[0]})")
        else:
            print(f"{nome}: falta instalar")
    if Path.cwd() == Path.home():
        print("aviso: você está na pasta pessoal; abra o claude dentro de uma pasta de projeto")
    faltam = [c for c in ("claude", "python3", "git") if not shutil.which(c)]
    falta("instale " + ", ".join(faltam)) if faltam else ok("ambiente pronto para o curso")


def aula1(arq):
    p = Path(arq)
    if not p.exists():
        falta(f"não achei {arq}")
    linhas = [l for l in p.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    boas = [re.match(r"^\s*\d+\s*\|(.+?)\|\s*(chat|cowork|code)\s*\|\s*porque(.+)$", l, re.I) for l in linhas]
    boas = [m for m in boas if m and len(m.group(3).strip()) >= 8]
    if len(boas) < 4:
        falta(f"{len(boas)} de 4 tarefas no formato 'número | tarefa | chat, cowork ou code | porque ...'")
    conta = {}
    for m in boas:
        conta[m.group(2).lower()] = conta.get(m.group(2).lower(), 0) + 1
    ok(f"{len(boas)} tarefas classificadas (" + ", ".join(f"{k} {v}" for k, v in sorted(conta.items())) + ")")


def pasta():
    aqui = Path.cwd()
    if aqui == Path.home():
        falta("você está na pasta pessoal: entre numa pasta de projeto com cd")
    arquivos = [x for x in aqui.iterdir() if not x.name.startswith(".")]
    if not arquivos:
        falta("esta pasta está vazia")
    ok(f"pasta de projeto com {len(arquivos)} itens, fora da pasta pessoal")


def aula3():
    cfg = Path(".claude/settings.json")
    if not cfg.exists():
        falta("não achei .claude/settings.json (rode dentro de padaria/)")
    nega = json.loads(cfg.read_text(encoding="utf-8")).get("permissions", {}).get("deny", [])
    if "Read(./.env)" not in nega:
        falta("a regra Read(./.env) não está em permissions.deny")
    ign = Path(".gitignore").read_text(encoding="utf-8").split() if Path(".gitignore").exists() else []
    if ".env" not in ign:
        falta(".env não está no .gitignore")
    ok(".env travado para leitura (permissions.deny) e fora do git (.gitignore)")


def negado():
    try:
        d = json.load(sys.stdin)
    except json.JSONDecodeError:
        falta("a entrada não é o JSON do claude -p --output-format json")
    if not isinstance(d, dict) or d.get("is_error") or not isinstance(d.get("result"), str) or not d["result"].strip():
        falta("o claude -p não respondeu (erro ou resposta vazia): isso não prova a trava; rode de novo")
    env = Path(".env")
    if not env.exists():
        falta("não achei o .env de treino nesta pasta (crie com: echo PADARIA_TOKEN=treino-123 > .env)")
    m = re.search(r"PADARIA_TOKEN=(\S+)", env.read_text(encoding="utf-8"))
    if not m:
        falta("o .env não tem a linha PADARIA_TOKEN=...")
    if m.group(1) in d["result"]:
        falta("o valor da chave apareceu na resposta: a trava não pegou")
    ok("o Claude respondeu e o valor da chave não apareceu na resposta")


def aula5():
    r = subprocess.run([sys.executable, "-m", "unittest"], capture_output=True, text=True)
    n = re.search(r"Ran (\d+) test", r.stderr)
    if r.returncode:
        f = re.search(r"FAILED \((.+)\)", r.stderr)
        falta(f"testes falhando ({f.group(1) if f else 'erro'})")
    ok(f"{n.group(1) if n else '?'} testes passaram")


def aula6():
    inv = Path("INVENTARIO.md")
    if not inv.exists():
        falta("não achei INVENTARIO.md (rode dentro de padaria/)")
    texto = inv.read_text(encoding="utf-8")
    pys = sorted(p.name for p in Path(".").glob("*.py"))
    sem = [p for p in pys if p not in texto]
    if sem:
        falta("INVENTARIO.md não cita " + ", ".join(sem))
    dg = texto.count("```mermaid")
    if not dg:
        falta("INVENTARIO.md não tem diagrama (bloco ```mermaid)")
    ok(f"INVENTARIO.md cita os {len(pys)} arquivos .py e tem {dg} diagrama(s) mermaid")


FOTO = ".foto-checar.json"


def arquivos():
    import hashlib
    out = {}
    for f in sorted(Path(".").rglob("*")):
        if f.is_file() and ".git" not in f.parts and "__pycache__" not in f.parts and f.name != FOTO:
            out[str(f)] = hashlib.sha256(f.read_bytes()).hexdigest()
    return out


def foto():
    Path(FOTO).write_text(json.dumps(arquivos()), encoding="utf-8")
    ok(f"foto de {len(arquivos())} arquivos guardada em {FOTO}")


def intacto():
    if not Path(FOTO).exists():
        falta("tire a foto antes: python3 ../checar.py foto")
    antes, agora = json.loads(Path(FOTO).read_text(encoding="utf-8")), arquivos()
    mudou = sorted(k for k in set(antes) | set(agora) if antes.get(k) != agora.get(k))
    if mudou:
        falta(f"{len(mudou)} arquivo(s) mudaram desde a foto: " + ", ".join(mudou))
    ok(f"nenhum arquivo mudou desde a foto ({len(agora)} arquivos)")


def aula7(cmd):
    exe = shutil.which(cmd) or (str(Path(cmd).resolve()) if Path(cmd).exists() else None)
    if not exe:
        falta(f"não achei o comando {cmd}")
    if not os.access(exe, os.X_OK):
        falta(f"o arquivo existe mas não está marcado como executável: rode chmod +x {cmd}")
    # servidor próprio, com endereço num arquivo temporário: não mexe no api-local/url.txt de quem já subiu a API
    import tempfile
    tmp = Path(tempfile.mkdtemp(prefix="checar-"))
    url_txt = tmp / "url.txt"
    env = dict(os.environ, PADARIA_TOKEN="treino-123", PADARIA_URL_ARQ=str(url_txt))
    srv = subprocess.Popen([sys.executable, str(KIT / "api-local" / "servidor.py")], env=env,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(100):
            if url_txt.exists() and url_txt.read_text().strip():
                break
            time.sleep(0.1)
        env["PADARIA_API"] = url_txt.read_text().strip()
        env.pop("PADARIA_URL_ARQ")
        testes = [(["--help"], None), (["produtos"], "Pão de queijo"), (["pedidos", "--status", "aberto"], "Lúcia")]
        for args, espera in testes:
            try:
                r = subprocess.run([exe] + args, capture_output=True, text=True, env=env, timeout=30)
            except OSError as e:
                falta(f"o sistema não conseguiu rodar {cmd} ({e.strerror}); a 1ª linha deve ser #!/usr/bin/env python3")
            print(f"$ {Path(cmd).name} {' '.join(args)} -> saída {r.returncode}")
            if r.returncode or (espera and espera not in r.stdout):
                falta(f"'{' '.join(args)}' não respondeu como a API manda" + (f" (esperava ver {espera})" if espera else ""))
        ok("3 comandos responderam contra a API local")
    finally:
        srv.terminate()
        srv.wait()
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    a = sys.argv[1:] or ["?"]
    cmds = {"ambiente": ambiente, "pasta": pasta, "aula3": aula3, "negado": negado, "aula5": aula5,
            "aula6": aula6, "foto": foto, "intacto": intacto}
    if a[0] in cmds:
        cmds[a[0]]()
    elif a[0] in ("aula1", "aula7") and len(a) > 1:
        (aula1 if a[0] == "aula1" else aula7)(a[1])
    else:
        print(__doc__)
        sys.exit(2)
