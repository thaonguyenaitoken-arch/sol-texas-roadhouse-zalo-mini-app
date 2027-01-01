"""Join the config keys the store names (reference/config.md) with the PROD values the agent recorded
(reference/_prod-config.md): one row per parameter, the mismatches, and what to ask SRE.

M1 a key of config.md has no PROD value (in a file `extract` wrote before 5.0.0: only a key a page names) · M4 the PROD value does not parse as the type the
code reads · M7 a domain page states another value (an error). M2, M3, M5 and M6 of the versions before 5.0.0 needed the
list of every key and route of the code; their numbers are not used again. Reads are matched per repo, over the union of
the repo's deployments (one repo often ships an API and workers that share the code that reads the keys)."""
import re
import unicodedata

import sensitive

STATUS = {"đã che", "đã đặt", "rỗng", "không đặt", "đã che bởi SRE"}
NOT_SET = {"không đặt"}
NO_SCHEDULE = "chưa có"
STATE = "trạng thái"
ASK_KEYS = 20   # keys named in one Ask SRE line
TYPE_RE = {"int": re.compile(r"^-?\d+$"), "float": re.compile(r"^-?\d+(\.\d+)?$"),
           "bool": re.compile(r"^(true|false)$", re.I),
           "duration": re.compile(r"^(\d+(\.\d+)?(ns|us|µs|ms|s|m|h))+$")}
KEY_RE = re.compile(r"`([A-Z][A-Z0-9_]+)`")   # an env-style key; any key config.md declares counts too (named_keys)
CODE_RE = re.compile(r"`([^`\s]+)`")
SPAN_RE = re.compile(r"`([^`\n]+)`")
TOKEN_RE = re.compile(r"[A-Za-z_][\w.\-]*")
# `KEY` = `value`: any key shape (`MAX_AMOUNT`, `role.quan.ly`, `casbin.enableWatcher`), the agent writes the key as config.md does;
# a scope is short and stays in its cell (bounded, so a line of `a`[ never backtracks across the whole line)
CANON_RE = re.compile(r"`([A-Za-z_][\w.\-]*)`(?:\s*\[([^\]|`\n]{1,64})\])?\s*=\s*`([^`]+)`")


def named_keys(text, declared):
    """The config keys a text names in backticks: an env-style key, or a key config.md declares, whatever its shape,
    alone in its span or inside one (`${app.upload.images}/…`, `role.ky.thuat = 151`)."""
    inside = {t.rstrip(".-") for span in SPAN_RE.findall(text) for t in TOKEN_RE.findall(span)}
    return set(KEY_RE.findall(text)) | {k for k in CODE_RE.findall(text) if k in declared} | (inside & set(declared))
UNIT_RE = re.compile(r"\s*(đ|vnđ|vnd|₫|%)$", re.I)
TIME_RE = re.compile(r"^(-?\d+(?:[.,]\d+)?)\s*(ms|s|m|h)$", re.I)
SECONDS = {"ms": 0.001, "s": 1, "m": 60, "h": 3600}
THOUSANDS_RE = re.compile(r"^-?[1-9]\d{0,2}([.,])\d{3}(?:\1\d{3})*$")   # 1.000.000 or 1,000,000; 0.500 is a decimal
ENV_KIND_RE = re.compile(r"\b(configmap|env|environment|secret|helm)\b", re.I)   # not a table named env_setting


# `đã che bởi SRE`: a team named, 1-3 words of letters (12 each, 30 in all); anything longer or with a digit,
# a symbol or a colon may be a value, and the value of a credential key is never written
MASKED_BY_RE = re.compile(r"đã che bởi (?=.{1,30}$)[^\W\d_]{1,12}(?: [^\W\d_]{1,12}){0,2}")


def is_status(v):
    """A fixed status word, or `đã che bởi <who>`: a team name of one to three short words."""
    v = unicodedata.normalize("NFC", (v or "").strip())
    return v in STATUS or bool(MASKED_BY_RE.fullmatch(v))


def real(v):
    return bool(v) and not is_status(v) and v not in ("—", "-", NO_SCHEDULE)


def split_repos(cell):
    return [x.strip().strip("`") for x in re.split(r"[,;]", cell or "") if x.strip() and x.strip() != "—"]


def _number(s):
    if THOUSANDS_RE.match(s):
        return float(re.sub(r"[.,]", "", s))
    if re.fullmatch(r"-?\d+(?:[.,]\d+)?", s):
        return float(s.replace(",", "."))
    return None


def _num_text(n):
    return ("%.6f" % (n if n else 0.0)).rstrip("0").rstrip(".")   # -0 is 0


def norm(v):
    """The readings of a value M7 compares: a set, two values match when the sets meet. `1.5` is not
    `15`; `1.000.000` is `1000000`; a duration is read in seconds (`1m` = `60s`, `1m` ≠ `1h`); a bare
    number is itself or seconds (`60` = `1m`); a duration in ms is also its bare number (a key kept
    in ms: `500ms` = `500`)."""
    s = v.strip()
    m = TIME_RE.match(s)
    if m and _number(m.group(1)) is not None:
        n = _number(m.group(1))
        unit = m.group(2).lower()
        return {_num_text(n * SECONDS[unit]) + "s"} | ({_num_text(n)} if unit == "ms" else set())
    n = _number(UNIT_RE.sub("", s))
    return {_num_text(n), _num_text(n) + "s"} if n is not None else {s.lower()}   # `TRUE` = `true`


def _c(v):
    return "—" if v in (None, "") else str(v).replace("|", "\\|")


def _at(r):
    """Where the code reads a key: `file:line`, or the file alone when the Source cites a function."""
    return ("%s:%s" % (r["file"], r["line"]) if r["line"] else r["file"]).replace("`", "")


def _code(v):
    return "—" if v in (None, "", "—") else ("`%s`" % _c(v) if not is_status(v) and v != NO_SCHEDULE else _c(v))


# where SRE finds `command` and `args`: written once after the asks that need it
WHERE_ARGS = ("Chỗ lấy `command` và `args` (các câu trên): ArgoCD › app của Deployment › Live Manifest › "
              "`spec.template.spec.containers[].command` và `args` (bản đang chạy, không lấy từ git vì app có thể "
              "OutOfSync), hoặc dòng log khởi động của pod.")


def cron_format(schedule):
    """`5 trường` or `6 trường, có giây` (robfig/cron with seconds), from the number of fields; '' otherwise."""
    s = (schedule or "").strip().strip("`")
    n = len(s.split()) if s and not s.startswith("@") and not is_status(s) and s != NO_SCHEDULE else 0
    return {5: "cron 5 trường", 6: "cron 6 trường, có giây"}.get(n, "")


def domain_code(rel):
    """`domains/WDR.md` → `WDR`."""
    return re.sub(r"^domains/|\.md$", "", rel)


def params_md(res, product):
    """views/params.md: the System parameters page as Markdown (for AI and readers of the Markdown)."""
    out = ["# System parameters — %s" % product, "",
           "Generated by `ctx.py build` from `reference/config.md` (the keys the code reads that a rule or page depends on) and `reference/_prod-config.md` "
           "(the PROD values recorded from what SRE sent). Never edit this file. Only passwords, keys, tokens and other "
           "credentials are hidden (đã che).", "",
           "## All parameters", "",
           "| Deployment or table | Scope | Key | Kind | Type | Default | PROD value | Note | Source | Read at | Mismatch |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for p in res["params"]:
        out.append("| %s | %s | `%s` | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            _c(p["where"]), _c(p["scope"]), p["key"], _c(p["kind"]), _c(p["type"]), _code(p["default"]), _code(p["prod_value"]),
            _c(p["note"]), _c(p["source"]),", ".join("`%s`" % r for r in p["reads"]) or "—", ", ".join(p["flags"]) or "—"))
    out += ["", "## Business parameters", "",
            "Tham số mà rule hoặc trang domain nhắc tới: đổi giá trị là đổi hành vi nghiệp vụ.", ""]
    biz = sorted((p for p in res["params"] if p.get("domains") and not p.get("credential")), key=lambda p: p["key"])
    if biz:
        out += ["| Key | Domain | Deployment or table | Scope | Kind | PROD value | Mismatch |", "|---|---|---|---|---|---|---|"]
        out += ["| `%s` | %s | %s | %s | %s | %s | %s |" % (
            p["key"], ", ".join(domain_code(d) for d in p["domains"]), _c(p["where"]), _c(p["scope"]), _c(p["kind"]),
            _code(p["prod_value"]), ", ".join(p["flags"]) or "—") for p in biz]
    else:
        out.append("No domain page names a parameter yet.")
    out += ["", "## Jobs", ""]
    if res["jobs"]:
        out += ["| Job | Kind | Deployment | Schedule | Time zone | Suspend | Calls | Headers | Body keys | Source |",
                "|---|---|---|---|---|---|---|---|---|---|"]
        out += ["| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            _c(j["job"]), _c(j["kind"]), _c(j["deployment"]), _code(j["schedule"]) + (" (%s)" % j["schedule_format"] if j.get("schedule_format") else ""), _c(j["time_zone"]), _c(j["suspend"]),
            _code(j["calls"]), _c(j["headers"]), _c(j["body_keys"]), _c(j["source"])) for j in res["jobs"]]
    else:
        out.append("No job recorded.")
    out += ["", "## Mismatches", "",
            "M1 a key the store depends on, no PROD value · M4 the value does not parse as the type the code reads · M7 a domain "
            "page states another value (a `check` error).", ""]
    rows = [("M7", e.split(": ")[0], "", e.split(": ", 1)[-1]) for e in res["errors"]] + \
           [(m["id"], m["where"], m["key"], m["detail"]) for m in sorted(res["mismatches"], key=lambda x: (x["id"], x["where"], x["key"]))]
    if rows:
        out += ["| ID | Where | Key | Detail |", "|---|---|---|---|"]
        out += ["| %s | %s | %s | %s |" % (i, _c(w), ("`%s`" % k) if k else "—", _c(d)) for i, w, k, d in rows]
    else:
        out.append("No mismatch.")
    out += ["", "## Ask SRE", ""]
    out += ["- " + a for a in res["ask"]] or ["Nothing to ask."]
    return "\n".join(out) + "\n"


def analyze(cfgref, prod, domain_texts, other_texts=()):
    """domain_texts: {page: text}; other_texts: the Contracts and the screens, whose keys need a PROD value too."""
    reads = (cfgref or {"repos": {}})["repos"]
    prod = prod or {"sources": [], "env": [], "db": [], "jobs": []}
    out = {"params": [], "jobs": [], "mismatches": [], "ask": [], "warnings": [], "errors": []}
    mis = out["mismatches"]
    env_src_ids = {r["source"] for r in prod["env"]}
    # dep_repos ties any source's deployment (a CronJob too) to its repos; the env deployments of a repo
    # are those of its env sources only — a DB export ("DB Wallet") is not where a repo runs
    repo_deps, dep_repos, env_by_dep, reads_by_key = {}, {}, {}, {}
    for s in prod["sources"]:
        for repo in split_repos(s.get("repo")):
            dep_repos.setdefault(s["deployment"], set()).add(repo)
            if s["id"] in env_src_ids or ENV_KIND_RE.search(s.get("kind", "")):
                repo_deps.setdefault(repo, set()).add(s["deployment"])
    for r in prod["env"]:
        env_by_dep.setdefault(r["deployment"], []).append(r)
    for rs in reads.values():
        for r in rs:
            reads_by_key.setdefault(r["key"], []).append(r)

    declared = {r["key"] for rs in reads.values() for r in rs}
    named = {}
    for rel, text in domain_texts.items():
        for k in named_keys(text, declared):
            named.setdefault(k, []).append(rel)
    wanted = set(named).union(*(named_keys(t, declared) for t in other_texts))
    if (cfgref or {}).get("own"):   # a list written by `extract` before 5.0.0 holds every key of the code; this one only those that matter
        wanted |= {r["key"] for rs in reads.values() for r in rs}

    # ---- M1 per repo: the keys the store depends on
    for repo, rs in sorted(reads.items()):
        first = {}
        for r in rs:
            if r["kind"] == "env" and r["key"] in wanted:
                first.setdefault(r["key"], r)
        if not first:
            continue
        if repo not in repo_deps:
            out["ask"].append("Repo `%s`: chưa có nguồn env nào của PROD — hỏi SRE ConfigMap/Secret của các deployment chạy repo này." % repo)
            continue
        rows = {r["key"]: r["prod_value"] for d in sorted(repo_deps[repo]) for r in env_by_dep.get(d, [])
                if r["prod_value"] not in NOT_SET}
        answered = {r["key"] for d in repo_deps[repo] for r in env_by_dep.get(d, [])}
        for k in sorted(set(first) - set(rows)):
            said = "PROD không đặt" if k in answered else "chưa có giá trị PROD"
            mis.append(dict(id="M1", where=repo, key=k, detail="code đọc (%s), %s" % (_at(first[k]), said),
                            file=first[k]["file"], line=first[k]["line"]))
        unknown = sorted(set(first) - answered)
        if unknown:
            out["ask"].append("Repo `%s` (%s): xin giá trị PROD, hoặc xác nhận không đặt, của %s%s." % (
                repo, ", ".join("`%s`" % d for d in sorted(repo_deps[repo])), ", ".join("`%s`" % k for k in unknown[:ASK_KEYS]),
                " và %d key khác (tab Mismatches, M1)" % (len(unknown) - ASK_KEYS) if len(unknown) > ASK_KEYS else ""))

    # ---- M4 type
    def check_type(where, key, value, line, typ):
        rx = TYPE_RE.get(typ)
        if rx and real(value) and not rx.match(value.strip()):
            mis.append(dict(id="M4", where=where, key=key, detail="giá trị `%s` không đọc được theo kiểu %s" % (value, typ),
                            file=None, line=line))

    for r in prod["env"]:
        for t in sorted({x["type"] for repo in dep_repos.get(r["deployment"], ()) for x in reads.get(repo, []) if x["key"] == r["key"]}):
            check_type(r["deployment"], r["key"], r["prod_value"], r["line"], t)
    for r in prod["db"]:
        for t in sorted({x["type"] for x in reads_by_key.get(r["key"], []) if x["kind"] == "db"}):
            check_type(r["table"], r["key"], r["prod_value"], r["line"], t)

    # ---- jobs whose schedule nobody sent yet
    late = [j for j in prod["jobs"] if j["schedule"] == NO_SCHEDULE]
    out["ask"] += ["Job `%s` (Deployment `%s`): lịch chạy trên PROD là gì? Gửi `command` và `args` của container."
                   % (j["job"], j["deployment"]) for j in late]
    if late:
        out["ask"].append(WHERE_ARGS)

    # ---- M7 domain pages
    values = {}
    for r in prod["env"] + prod["db"]:
        if r["note"] != STATE:
            values.setdefault(r["key"], []).append(r["prod_value"])
    if values:
        key_alt = re.compile(r"(?<![\w`])`?(" + "|".join(re.escape(k) for k in sorted(values, key=len, reverse=True)) + r")`?(?![\w])")
        for rel, text in sorted(domain_texts.items()):
            for ln, line in enumerate(text.splitlines(), 1):
                spans = []
                for m in CANON_RE.finditer(line):
                    spans.append(m.span())
                    k, v = m.group(1), m.group(3)
                    shown = [x for x in values.get(k, []) if real(x) and not sensitive.is_masked(x)]  # spec §6.1
                    if not shown:
                        continue
                    if not any(norm(v) & norm(x) for x in shown):
                        out["errors"].append("%s:%d: M7 `%s` = `%s` here, `_prod-config.md` has %s"
                                             % (rel, ln, k, v, ", ".join("`%s`" % x for x in shown)))
                for m in key_alt.finditer(line):
                    if any(a <= m.start() < b for a, b in spans):
                        continue
                    tail = line[m.end():m.end() + 40]
                    if re.match(r"^[^=`|]*=\s*[^`\s]", tail):
                        out["warnings"].append("%s:%d: Running value of `%s` không ở dạng chuẩn (`` `KEY` = `value` ``), "
                                               "M7 không so được" % (rel, ln, m.group(1)))

    # ---- one row per parameter (for the page)
    def flags(key, *where):
        """The mismatch ids of one row: same key, and the mismatch is about this row's repo, deployment or
        table — not the same key in another deployment."""
        places = {w for x in where for w in (x or "").split(", ") if w}
        return sorted({m["id"] for m in mis if m["key"] == key and m["where"] in places})
    in_db = {r["key"] for r in prod["db"]}
    for repo, all_reads in sorted(reads.items()):
        deps = sorted(repo_deps.get(repo, set()))
        for k in sorted({r["key"] for r in all_reads}):
            rs = [r for r in all_reads if r["key"] == k]
            if k in in_db and all(r["kind"] == "db" for r in rs):
                continue   # its rows of the table, below, say the same with the value: two rows read as two settings
            prow = next((r for d in deps for r in env_by_dep.get(d, []) if r["key"] == k), None)
            out["params"].append(dict(where=", ".join(deps) or repo, scope="", key=k, kind=rs[0]["kind"], type=rs[0]["type"],
                                      default=rs[0]["default"], prod_value=prow["prod_value"] if prow else "—",
                                      source=prow["source"] if prow else "", reads=[_at(r) for r in rs],
                                      repo=repo, note=prow["note"] if prow else "", flags=flags(k, repo, *deps), domains=sorted(named.get(k, []))))
    for r in prod["env"]:
        if any(r["key"] == p["key"] and r["deployment"] in p["where"].split(", ") for p in out["params"]):
            continue
        out["params"].append(dict(where=r["deployment"], scope="", key=r["key"], kind="env", type="", default=None,
                                  prod_value=r["prod_value"], source=r["source"], reads=[], repo="", note=r["note"],
                                  flags=flags(r["key"], r["deployment"]), domains=sorted(named.get(r["key"], []))))
    repo_of = {}
    for repo, rs in reads.items():
        for r in rs:
            repo_of[r["key"]] = repo if repo_of.get(r["key"], repo) == repo else ""   # two repos: name neither
    for r in prod["db"]:
        rs = reads_by_key.get(r["key"], [])
        out["params"].append(dict(where=r["table"], scope=r["scope"], key=r["key"], kind="db", type=rs[0]["type"] if rs else "",
                                  default=rs[0]["default"] if rs else None, prod_value=r["prod_value"], source=r["source"],
                                  reads=[_at(x) for x in rs], repo=repo_of.get(r["key"], ""), note=r["note"],
                                  flags=flags(r["key"], r["table"]), domains=sorted(named.get(r["key"], []))))
    for p in out["params"]:   # a credential is no business parameter, even when a page names it
        p["credential"] = sensitive.secret_key(p["key"])
    out["jobs"] = [dict(j, schedule_format=cron_format(j["schedule"])) for j in prod["jobs"]]
    out["sources"] = [dict(s) for s in prod["sources"]]
    return out
