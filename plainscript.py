#!/usr/bin/env python3
"""PlainScript: a tiny English-like, line-oriented programming language."""
from __future__ import annotations
import argparse, re, sys
from dataclasses import dataclass
from typing import Any, Callable

class PlainScriptError(Exception):
    def __init__(self, message: str, line: int | None = None):
        super().__init__(f"Line {line}: {message}" if line else message)
        self.message, self.line = message, line

@dataclass
class Function:
    name: str
    params: list[str]
    body: list[tuple[int, str]]

class Interpreter:
    def __init__(self, input_fn: Callable[[str], str] = input, output_fn: Callable[[str], None] = print):
        self.globals: dict[str, Any] = {}
        self.functions: dict[str, Function] = {}
        self.input_fn, self.output_fn = input_fn, output_fn
        self.call_stack: list[dict[str, Any]] = []

    @property
    def env(self):
        return self.call_stack[-1] if self.call_stack else self.globals

    def run(self, source: str):
        lines = [(i + 1, x.strip()) for i, x in enumerate(source.splitlines())
                 if x.strip() and not x.strip().lower().startswith("note,")]
        self._collect_functions(lines)
        try:
            self._execute(lines)
        except ReturnSignal:
            raise PlainScriptError("Return is only valid inside a function.")

    def _collect_functions(self, lines):
        i = 0
        while i < len(lines):
            n, s = lines[i]; low = s.lower()
            if low.startswith("define function "):
                head = s.rstrip(".")
                m = re.fullmatch(r"Define function ([a-zA-Z_]\w*)(?: using (.+))?", head, re.I)
                if not m: raise PlainScriptError("The function definition is not written correctly.", n)
                params = [p.strip().lower() for p in re.split(r"\s+and\s+|\s*,\s*", m.group(2) or "") if p.strip()]
                body, i = [], i + 1
                while i < len(lines) and lines[i][1].lower() != "end function.":
                    body.append(lines[i]); i += 1
                if i == len(lines): raise PlainScriptError("Expected End function.", n)
                key = m.group(1).lower()
                if key in self.functions: raise PlainScriptError(f"The function {m.group(1)} is already defined.", n)
                self.functions[key] = Function(m.group(1), params, body)
            i += 1

    def _execute(self, lines):
        i = 0
        while i < len(lines):
            n, s = lines[i]; low = s.lower()
            if low.startswith(("define function ", "end function.")):
                i = self._skip_block(lines, i, "end function."); continue
            if low.startswith("if "):
                i = self._run_if(lines, i); continue
            if low.startswith("repeat "):
                i = self._run_repeat(lines, i); continue
            self._statement(s, n)
            i += 1

    def _skip_block(self, lines, i, end):
        depth, i = 1, i + 1
        while i < len(lines):
            if lines[i][1].lower().startswith(end.replace(".", "")): return i + 1
            i += 1
        return i

    def _find_end(self, lines, start, end_words):
        depth = 0
        for i in range(start + 1, len(lines)):
            low = lines[i][1].lower()
            if low.startswith(("if ", "repeat ")): depth += 1
            elif low in end_words and depth == 0: return i
            elif low.startswith(("end condition.", "end repeat.")): depth -= 1
        raise PlainScriptError(f"Expected {', '.join(end_words)}.", lines[start][0])

    def _run_if(self, lines, i):
        n, s = lines[i]; comma = s.rstrip().endswith(",")
        if not comma: raise PlainScriptError("An If statement must end with a comma.", n)
        end = self._find_end(lines, i, {"otherwise,", "end condition."})
        otherwise = end if lines[end][1].lower() == "otherwise," else None
        final = self._find_end(lines, end, {"end condition."}) if otherwise is not None else end
        condition = self._condition(s[3:-1], n)
        chosen = lines[i+1:(otherwise or final)] if condition else (lines[otherwise+1:final] if otherwise is not None else [])
        self._execute(chosen)
        return final + 1

    def _run_repeat(self, lines, i):
        n, s = lines[i]; head = s.rstrip(".")
        end = self._find_end(lines, i, {"end repeat."}); body = lines[i+1:end]
        m = re.fullmatch(r"Repeat (\d+) times,", head, re.I)
        if m:
            for _ in range(int(m.group(1))): self._execute(body)
        else:
            m = re.fullmatch(r"Repeat while (.+),", head, re.I)
            if not m: raise PlainScriptError("The repeat statement is not written correctly.", n)
            guard = 0
            while self._condition(m.group(1), n):
                self._execute(body); guard += 1
                if guard > 100000: raise PlainScriptError("The loop ran too many times.", n)
        return end + 1

    def _statement(self, s, line):
        text = s.rstrip("."); low = text.lower()
        m = re.fullmatch(r"Create variable ([a-zA-Z_]\w*) with value (.+)", text, re.I)
        if m: self.env[m.group(1).lower()] = self._value(m.group(2)); return
        m = re.fullmatch(r"Change ([a-zA-Z_]\w*) to (.+)", text, re.I)
        if m: self._set(m.group(1), self._value(m.group(2)), line); return
        m = re.fullmatch(r"Show (.+)", text, re.I)
        if m: self.output_fn(self._format(self._value(m.group(1)))); return
        m = re.fullmatch(r"Ask for ([a-zA-Z_]\w*)", text, re.I)
        if m: self.env["__answer__"] = self.input_fn(f"{m.group(1)}: "); return
        m = re.fullmatch(r"Store answer in ([a-zA-Z_]\w*)", text, re.I)
        if m: self.env[m.group(1).lower()] = self.env.pop("__answer__", ""); return
        m = re.fullmatch(r"Create list ([a-zA-Z_]\w*)", text, re.I)
        if m: self.env[m.group(1).lower()] = []; return
        m = re.fullmatch(r"Add (.+) to ([a-zA-Z_]\w*)", text, re.I)
        if m:
            target = self._get(m.group(2), line)
            if not isinstance(target, list): raise PlainScriptError("Expected a list but found another value.", line)
            target.append(self._value(m.group(1))); return
        m = re.fullmatch(r"Call ([a-zA-Z_]\w*)(?: using (.+))?", text, re.I)
        if m: self._call(m.group(1), m.group(2), line); return
        m = re.fullmatch(r"Store result of ([a-zA-Z_]\w*) using (.+) in ([a-zA-Z_]\w*)", text, re.I)
        if m: self.env[m.group(3).lower()] = self._call(m.group(1), m.group(2), line); return
        if low.startswith("return "): raise ReturnSignal(self._value(text[7:], line))
        if low.startswith("return"): raise ReturnSignal(None)
        if low.startswith(("end condition", "end repeat", "otherwise")): return
        raise PlainScriptError("I do not understand this instruction.", line)

    def _value(self, raw, line=None):
        raw = raw.strip()
        if re.fullmatch(r"-?\d+(?:\.\d+)?", raw): return float(raw) if "." in raw else int(raw)
        if raw.lower() in ("true", "false"): return raw.lower() == "true"
        # Natural-language arithmetic used by the required function example.
        m = re.fullmatch(r"(.+?) plus (.+)", raw, re.I)
        if m: return self._number(self._value(m.group(1), line), line) + self._number(self._value(m.group(2), line), line)
        if re.fullmatch(r"[a-zA-Z_]\w*", raw):
            key = raw.lower()
            if key in self.env or key in self.globals:
                return self._get(raw, line)
            if raw[:1].islower() or raw[:1] == "_":
                return self._get(raw, line)
            return raw
        return raw

    def _condition(self, raw, line):
        for phrase, op in [("is greater than or equal to", lambda a,b:a>=b),("is less than or equal to",lambda a,b:a<=b),("is not equal to",lambda a,b:a!=b),("is greater than",lambda a,b:a>b),("is less than",lambda a,b:a<b),("is equal to",lambda a,b:a==b)]:
            if phrase in raw.lower():
                left, right = re.split(re.escape(phrase), raw, maxsplit=1, flags=re.I)
                try: return op(self._value(left, line), self._value(right, line))
                except TypeError: raise PlainScriptError("The values cannot be compared.", line)
        raise PlainScriptError("I do not understand this condition.", line)

    def _get(self, name, line=None):
        key = name.lower()
        if key in self.env: return self.env[key]
        if key in self.globals: return self.globals[key]
        raise PlainScriptError(f"I do not know the variable {name}.", line)
    def _set(self, name, value, line):
        key = name.lower()
        if key not in self.env and key not in self.globals: raise PlainScriptError(f"I do not know the variable {name}.", line)
        (self.env if key in self.env else self.globals)[key] = value
    def _number(self, x, line):
        if isinstance(x, bool) or not isinstance(x, (int,float)): raise PlainScriptError("Expected a number but received text.", line)
        return x
    def _format(self, x):
        if isinstance(x, bool): return "True" if x else "False"
        if isinstance(x, list): return ", ".join(self._format(v) for v in x)
        return str(x)
    def _call(self, name, raw_args, line):
        fn = self.functions.get(name.lower())
        if not fn: raise PlainScriptError(f"The function {name} does not exist.", line)
        args = [] if not raw_args else [self._value(x.strip(), line) for x in re.split(r"\s+and\s+|\s*,\s*", raw_args)]
        if len(args) != len(fn.params): raise PlainScriptError(f"The function {name} expects {len(fn.params)} argument(s).", line)
        self.call_stack.append(dict(zip(fn.params, args)))
        try: self._execute(fn.body)
        except ReturnSignal as r: return r.value
        finally: self.call_stack.pop()
        return None

class ReturnSignal(Exception):
    def __init__(self, value): self.value = value

def main():
    p = argparse.ArgumentParser(prog="plainscript", description="Run PlainScript English-like programs")
    p.add_argument("file", nargs="?", help="a .plain file; omit it to read standard input")
    args = p.parse_args()
    try:
        source = open(args.file, encoding="utf-8").read() if args.file else sys.stdin.read()
        Interpreter().run(source)
    except (OSError, PlainScriptError) as e:
        print(e, file=sys.stderr); return 1
    return 0
if __name__ == "__main__": raise SystemExit(main())
