"""tool_mcp_wolfram — MCP-инструмент для теоретической физики.

Один инструмент: `wolfram_to_tex` вычисляет выражение Wolfram Language,
возвращает LaTeX-представление результата и по запросу дописывает
equation-окружение в .tex-файл статьи.

Нужен, когда агент пишет формулы для статьи и должен получить от Wolfram
готовый к вставке фрагмент (интеграл, сумму, решение ДУ, ряд, упрощение).

Зависимости: пакет `mcp` (из окружения учебного агента), стандартная библиотека
и локально установленный `wolframscript` (Wolfram Engine for Developers или
Mathematica — бесплатны для разработчиков).

Проверка без агента и без Wolfram:  python tool/tool_mcp_wolfram.py --selftest
Вызов из командной строки (нужен wolframscript):
    python tool/tool_mcp_wolfram.py --eval "Integrate[x^2 Exp[-a x], {x, 0, Infinity}]" \
        --target paper/equations.tex --label spectral
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

try:                       # пакет mcp 1.x
    from mcp.server.fastmcp import FastMCP
except ImportError:
    try:                   # пакет mcp 2.x
        from mcp.server.mcpserver import MCPServer as FastMCP
    except ImportError:    # без пакета mcp работают режимы --selftest и --eval
        class FastMCP:     # type: ignore[no-redef]
            def __init__(self, name: str) -> None:
                self.name = name

            def tool(self):
                return lambda f: f

            def run(self) -> None:
                sys.exit("нет пакета mcp: запускайте интерпретатором из окружения учебного агента")

if sys.platform == "win32":  # протокол MCP — UTF-8
    for _stream in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except Exception:
            pass

mcp = FastMCP("wolfram-tools")


def run_wolfram(code: str, timeout: float = 30.0) -> str:
    """Выполнить выражение Wolfram Language, вернуть LaTeX-представление результата.

    Запускает `wolframscript -code "ToString[TeXForm[<code>]]"`.
    Бросает RuntimeError при отсутствии wolframscript, ненулевом коде возврата,
    таймауте или пустом ответе.
    """
    script = f"ToString[TeXForm[{code}]]"
    try:
        proc = subprocess.run(["wolframscript", "-code", script], capture_output=True, text=True, encoding="utf-8", timeout=timeout)
    except FileNotFoundError as exc:
        raise RuntimeError("wolframscript не найден: установите Wolfram Engine for Developers или Mathematica и добавьте wolframscript в PATH"
        ) from exc
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError(f"wolframscript не успел за {timeout} с") from exc
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip()
        raise RuntimeError(f"wolframscript вернул {proc.returncode}: {detail or 'без сообщения'}")
    latex = proc.stdout.strip()
    if not latex:
        raise RuntimeError("wolframscript вернул пустой результат")
    return latex


def wrap_equation(tex: str, label: str | None = None) -> str:
    """Обернуть LaTeX-выражение в окружение equation; label даёт \\label{eq:<label>}."""
    body = tex if not label else f"{tex} \\label{{eq:{label}}}"
    return "\\begin{equation}\n  " + body + "\n\\end{equation}"


def _wolfram_to_tex(
    code: str,
    target: str | None,
    label: str | None,
    timeout: float,
) -> str:
    """Реализация инструмента (отделена для тестирования без `mcp` и без Wolfram)."""
    try:
        latex = run_wolfram(code, timeout=timeout)
    except RuntimeError as exc:
        return json.dumps({"error": str(exc)}, ensure_ascii=False)
    equation = wrap_equation(latex, label)
    result: dict[str, object] = {"code": code, "latex": latex, "equation": equation}
    if target:
        snippet = equation + "\n"
        path = Path(target).expanduser()
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as fh:
            fh.write(snippet)
        result["target"] = str(path)
        result["bytes_written"] = len(snippet.encode("utf-8"))
    return json.dumps(result, ensure_ascii=False, indent=1)


@mcp.tool()
def wolfram_to_tex(
    code: str,
    target: str | None = None,
    label: str | None = None,
    timeout: float = 30.0,
) -> str:
    """Вычислить выражение Wolfram Language и вернуть LaTeX-фрагмент для статьи.
    Если задан `target`, дописать equation-окружение в конец .tex-файла.

    Вызывать, когда для статьи по теоретической физике нужен точный символьный
    результат (интеграл, сумма, решение уравнения, упрощение, ряд) и его
    LaTeX-запись.

    code — выражение Wolfram Language, например:
           Integrate[x^2 Exp[-a x], {x, 0, Infinity}]
           DSolve[{y''[t] + w^2 y[t] == 0, y[0] == 1, y'[0] == 0}, y[t], t]
           Series[1/Cos[x], {x, 0, 6}]
    target — путь к .tex-файлу статьи относительно папки проекта; при задании
             результат дописывается в конец файла как окружение equation.
    label — метка уравнения (для \\label{eq:<label>} и \\eqref).
    timeout — лимит времени wolframscript в секундах.

    Возвращает JSON: {code, latex, equation, target?, bytes_written?} или {error}.
    Требует локально установленный wolframscript.
    """
    return _wolfram_to_tex(code, target, label, timeout)


def selftest() -> None:
    # 1. Упаковка LaTeX работает без Wolfram и без `mcp`.
    eq = wrap_equation("\\frac{x^3}{3}", "volume")
    assert eq.startswith("\\begin{equation}") and eq.endswith("\\end{equation}"), eq
    assert "\\label{eq:volume}" in eq, eq
    assert eq.count("\\begin{equation}") == 1 and eq.count("\\end{equation}") == 1
    assert "\\label" not in wrap_equation("E = mc^2"), "без label метки не должно быть"

    # 2. Полный сценарий с записью в .tex-файл — с подменой run_wolfram.
    global run_wolfram
    original = run_wolfram
    try:
        run_wolfram = lambda code, timeout=30.0: "\\frac{x^3}{3}"  # type: ignore[assignment]
        with tempfile.TemporaryDirectory() as d:
            tex = Path(d) / "paper.tex"
            tex.write_text("\\documentclass{article}\n", encoding="utf-8")
            out = json.loads(_wolfram_to_tex("Integrate[x^2, x]", str(tex), "vol", 30.0))
            assert out["latex"] == "\\frac{x^3}{3}", out
            assert "\\label{eq:vol}" in tex.read_text(encoding="utf-8")
            assert out["bytes_written"] > 0
            assert "error" not in out, out

        # 3. Ошибка выполнения честно возвращается как JSON, а не падением.
        run_wolfram = lambda code, timeout=30.0: (_ for _ in ()).throw(  # type: ignore[assignment]
            RuntimeError("синтетическая ошибка")
        )
        err = json.loads(_wolfram_to_tex("Bad[", None, None, 30.0))
        assert "error" in err and "синтетическая" in err["error"], err
    finally:
        run_wolfram = original

    print("wolfram_to_tex: проверки пройдены; пример equation:")
    print(eq)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    elif "--eval" in sys.argv:              # вызов без агента, нужен wolframscript
        i = sys.argv.index("--eval")
        if i + 1 >= len(sys.argv):
            sys.exit("использование: --eval '<выражение>' [--target file.tex] [--label name]")
        code = sys.argv[i + 1]
        target = sys.argv[sys.argv.index("--target") + 1] if "--target" in sys.argv else None
        label  = sys.argv[sys.argv.index("--label")  + 1] if "--label"  in sys.argv else None
        print(_wolfram_to_tex(code, target, label, 30.0))
    else:
        mcp.run()
