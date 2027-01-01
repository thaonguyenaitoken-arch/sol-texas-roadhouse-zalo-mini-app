"""Which config values may be written down, shared by `extract` (reference/config.md) and `check` (domain
pages, reference/_prod-config.md). Owner 2026-10-23: hide only credentials — passwords, keys, tokens and
the like, by the key's name or the value's shape; e-mail addresses, hosts, IPs, user names, account
numbers, client ids, JSON and business values are written as they are."""
import base64
import binascii
import json
import re

HIDDEN = "đã che"
# A key is split into words at `_ - .` and at a lower-to-upper case step; trailing words that name a copy
# (`_2`, `_V2`, `_PROD`, `_OLD`, `_B64`, `_VALUE`, `_CODE`: SUFFIX_RE) are dropped, then a
# word loses trailing digits and a plural `s`. A strong word names a credential wherever it stands (`DB_PASSWORD_PROD`); a weak one
# only as the last word (`PARTNER_AUTH`, `BANK_VA_PRIVATE_KEY`; not `OTP_WORKER_MAX_HOUR`, `TOKEN_TTL`).
STRONG_WORDS = {"password", "passwd", "passcode", "passphrase", "pwd", "pw", "psw", "pswd", "secret",
                "credential", "cred", "creds", "apikey", "accesskey", "privatekey", "privkey", "pkey"}
STRONG_STEMS = ("password", "passwd", "passcode", "passphrase", "secret", "credential", "pwd", "apikey",
                "accesskey", "privatekey")          # held inside a word: DBPASSWORD, clientsecret, SMTPPWD
# two weak words that make a strong one wherever they stand: API_KEY_PROD, ACCESS_TOKEN_V2
STRONG_PAIRS = {"apikey", "accesskey", "privatekey", "secretkey", "signingkey", "masterkey", "encryptionkey", "hmackey",
                "aeskey", "accesstoken", "refreshtoken", "authtoken", "bearertoken", "sessiontoken", "idtoken"}
WEAK_WORDS = {"pass", "token", "key", "auth", "authorization", "cert", "certificate", "pin", "otp", "salt", "seed", "jwt",
              "sig", "signature", "hmac", "checksum", "cookie", "bearer", "symmetric", "encrypted", "dsn", "private",
              "sessionid", "jsessionid", "phpsessid"}
# a last word that names which copy a value is, not what it is: SMTP_PASS_2, API_TOKEN_PROD, JWT_TOKEN_B64,
# HASH_SALT_VALUE, ADMIN_PIN_CODE
SUFFIX_RE = re.compile(r"^(?:\d+|v\d+|b64|base64|prod|production|uat|dev|sit|stg|staging|test|live|old|new|backup|bak|"
                       r"value|val|code)$")
# a qualifier as the last word after a strong word makes a business value, when the value fits it
NUMBER_QUALIFIERS = {"ttl", "timeout", "seconds", "secs", "sec", "ms", "millis", "minutes", "mins", "hours", "hour",
                     "days", "day", "length", "len", "size", "max", "min", "count", "attempts", "retries", "retry",
                     "limit", "interval", "expire", "expires", "expiry", "expiration", "rotation", "duration",
                     "period", "delay", "age", "lifetime"}
FLAG_QUALIFIERS = {"enabled", "enable", "disabled"}
PLACE_QUALIFIERS = {"url", "uri", "endpoint", "host", "hostname", "port", "path", "file", "dir"}
WORD_QUALIFIERS = {"name", "type", "domain", "method", "mode", "algorithm", "alg", "version", "policy", "date",
                   "format", "prefix", "suffix", "header", "region", "site", "title"}
QUALIFIERS = NUMBER_QUALIFIERS | FLAG_QUALIFIERS | PLACE_QUALIFIERS | WORD_QUALIFIERS
WORD_SPLIT_RE = re.compile(r"[^A-Za-z0-9]+|(?<=[a-z0-9])(?=[A-Z])")
NUMBER_RE = re.compile(r"-?\d+(?:[.,]\d+)*\s*(?:ms|s|m|h|d|%|giây|phút|giờ|ngày)?", re.I)
PLACEHOLDER_VALUE_RE = re.compile(r"\$\{[^}]*\}|\*{3,}|<[^>]{1,40}>")   # ${DB_PASSWORD}, ****, <password>
QUOTE = r"(?:\\?[\"'])"
# `name=value`, `"name": value`, `name: value` inside a value: a connection string (`host=db password=…`),
# a query (`?token=…`), a flag (`--db-password=…`, `-Dx.password=…`), JSON that does not parse. The value is
# read in a lookahead, so a name inside it is found too (`JAVA_OPTS=-Dpassword=x`); `name:` counts only
# before a space or after a quote, so `host:port` is no assignment. Groups: 1 name, 2–5 a quoted value,
# 6 đã che, 7 a bare value.
# A bare value stops at the next `=` (it may start with one: `password==x`), so `a=a=a=…` is read in
# linear time. Spaces after `=` count only when spaces stand before it too (`password = x`), and then only
# for a strong name (assign_problem): `độ dài OTP = 6 chữ số` is prose; `password= user=app` has an empty
# password.
ASSIGN_RE = re.compile(r"(?<![\w.-])-{0,2}([A-Za-z][\w.-]{0,63})(?:" + QUOTE + r"*\s+=\s+|" + QUOTE + r"*\s*=|" + QUOTE +
                       r"+\s*:\s*|\s*:\s+)(?="
                       r"\"\"([^\"]*)\"\"|\\\"([^\"\\]*)\\\"|\"([^\"]*)(?:\"|$)|'([^']*)(?:'|$)"   # CSV-doubled, escaped, ", ' (unclosed: to the end)
                       r"|(đã che)|((?:=(?=[^\s=])|[^\s\"';,=])[^\s;&,'\"}\]\\=]*))")   # `==x` yes, `== x` (a comparison) no
SPACED_RE = re.compile(r"\s=\s")
UNIT_RE = re.compile(r"\s+(?:giây|phút|giờ|ngày|tháng|số|chữ số|ký tự|lần|ms|s|m|h|d|seconds?|secs?|minutes?|mins?|"
                     r"hours?|days?|digits?|chars?|characters?|times?)\b", re.I)
# `name == literal`, `name === literal` (a comparison): checked apart from ASSIGN_RE
COMPARE_RE = re.compile(r"(?<![\w.-])([A-Za-z][\w.-]{0,63})\s*={2,3}\s*([\"']?)([^\s\"';,=)]{1,256})\2")


def raw_words(name: str) -> list:
    """The words of a key as written, copy words kept (`TOKEN_PROD` is two words)."""
    return [w for w in WORD_SPLIT_RE.split(name) if w]
# `db.password:abcd1234`, `redis.auth:x`: a credential name with no space before its value (`host:port`
# names none; nor does a host in a URL, `http://auth:8080`; a port after a weak name, `auth:8080`, and a
# scheme word, `Authorization:Bearer`, are skipped in assign_problem)
COLON_RE = re.compile(r"(?<![\w./@-])([A-Za-z][\w.-]{0,63}):(?!//)([^\s/;,'\"`|=]{1,4096})")
SCHEME_WORDS = {"bearer", "basic", "digest", "token", "none", "null"}
# an Authorization header value: Basic <base64 of user:password>, Bearer <token>; any case
AUTH_HEADER_RE = re.compile(r"(?i)\b(bearer|basic)\s+([A-Za-z0-9+/=._~-]{8,4096})")
# curl -u user:password, a number too (not `docker run -u 1000:1000`: curl must come first)
CURL_USER_RE = re.compile(r"\bcurl\b[^\n|;]{0,300}?\s(?:-u|--user)\s+[^\s:]+:\S+")
FLAG_SPACE_RE = re.compile(r"(?<!\S)--?([A-Za-z][\w.-]{0,63})\s+(?![-\"'])(\S+)")   # --db-password Hunter2
# scheme, user@ (up to the last @ before the host), host, path, query, fragment
URL_RE = re.compile(r"^([a-z][a-z0-9+.-]*)://((?:[^/?#\s]*@)?)([^/?#\s@]*)([^?#\s]*)(\?[^#\s]*)?(#\S*)?$", re.I)
URL_IN_RE = re.compile(r"(?<![a-z0-9+.-])[a-z][a-z0-9+.-]*://[^\s<>`|]*", re.I)   # a URL inside a longer cell
# what stands before an `@`: user:password@host with or without a scheme, scott/tiger@host (Oracle)
AT_RE = re.compile(r"(?:^|(?<=[\s'\"(<,;=`\[{|]))([^\s'\"<>`|@]{0,256})@")
TOKEN_RUN_RE = re.compile(r"[A-Za-z0-9+=_~:.-]{20,}")
HEX_RUN_RE = re.compile(r"(?<![0-9A-Fa-f])[0-9A-Fa-f]{24,}(?![0-9A-Fa-f])")
BOOL_RE = re.compile(r"(true|false|yes|no|on|off)", re.I)
# what follows the name part of an e-mail address; bounded, so the scan stays linear
MAIL_DOMAIN_RE = re.compile(r"@[A-Za-z0-9-]{1,63}(?:\.[A-Za-z0-9-]{1,63}){0,8}\.[A-Za-z]{2,24}(?![\w.-]{0,255}/)")
# a part of a name made of words: letters, then up to 4 digits (`SettlementProcessor2`, `v2`, `KCV`);
# one character class per position, so it runs in linear time
WORDY_RE = re.compile(r"[A-Za-z]*\d{0,4}")


def token_in(value: str) -> bool:
    """A token anywhere in the value, whatever the key: 20 characters or more without a space or `/` that
    mix upper case, lower case and digits (`AbC123dEf456GhI789jKl`, a bot token, base64), or letters and
    digits only with 4 or more of each (`T0A1B2C3D4E5F6G7H8I9J0`), or hex of 24 or more with a letter and
    a digit. Not one: a slug (`orders-lookup-batch-2`), a date-time, `HMAC-SHA256-V2`, `SAVINGS_PLAN_2`, a
    dotted or dashed name made of words (`com.example.wealth.SettlementProcessor2`, `Example-Wealth-Settlement-V2`),
    the name part of an e-mail address (`nguyenvana1990@example.com`; a token as the user of a URL,
    `https://<token>@host`, still is). Linear in the length of the value."""
    for m in TOKEN_RUN_RE.finditer(value):
        s = m.group(0)
        if MAIL_DOMAIN_RE.match(value, m.end()) and not value.endswith("://", 0, m.start()):
            continue
        if all(WORDY_RE.fullmatch(p) for p in re.split(r"[._~:-]+", s)):
            continue
        digits, letters = sum(c.isdigit() for c in s), sum(c.isalpha() for c in s)
        if digits and any(c.islower() for c in s) and any(c.isupper() for c in s):
            return True
        if s.isalnum() and digits >= 4 and letters >= 4:
            return True
    return any(re.search(r"\d", h) and re.search(r"[A-Fa-f]", h) for h in HEX_RUN_RE.findall(value))


def key_words(name: str) -> list:
    """The words of a key, lower case, trailing copy words dropped (`API_TOKEN_PROD` → `api`, `token`),
    trailing digits dropped (`APIKEY1` → `apikey`)."""
    words = [w.lower() for w in WORD_SPLIT_RE.split(name) if w]
    while len(words) > 1 and SUFFIX_RE.match(words[-1]):
        words.pop()
    return [w.rstrip("0123456789") or w for w in words]


def _in(w: str, words: set) -> bool:
    return w in words or (w.endswith("s") and w[:-1] in words)


def strong_word(w: str) -> bool:
    if _in(w, STRONG_WORDS):
        return True
    if any(p in w for p in STRONG_STEMS) and not w.startswith("secretar"):   # not SECRETARY_EMAIL
        return True
    return w.endswith("pass") and len(w) > 4 and not w.endswith("bypass")   # DBPASS, SMTPPASS


def _strong(words: list) -> bool:
    return any(strong_word(w) for w in words) or any(a + b in STRONG_PAIRS for a, b in zip(words, words[1:]))


def weak_word(w: str) -> bool:
    return _in(w, WEAK_WORDS) or (len(w) > 5 and w.endswith(("key", "keys", "token", "tokens")))   # MASTERKEY


def _fits(qualifier: str, value: str) -> bool:
    """The value is what its qualifier says: a number or duration for ttl / length, a boolean for enabled,
    a URL, host or path for url / host / path, a word for name / type."""
    v = value.strip()
    if qualifier in NUMBER_QUALIFIERS:
        return bool(NUMBER_RE.fullmatch(v))
    if qualifier in FLAG_QUALIFIERS:
        return bool(BOOL_RE.fullmatch(v))
    if qualifier == "port":
        return v.isdigit()
    if qualifier in ("url", "uri", "endpoint"):
        return "://" in v or v.startswith("/")
    if qualifier in ("host", "hostname"):
        return "." in v and " " not in v
    if qualifier in ("path", "file", "dir"):
        return bool(re.search(r"[/\\.]", v)) and " " not in v
    if qualifier in ("date", "version"):
        return bool(re.fullmatch(r"[\d./:T -]+Z?|v?\d+(\.\d+)*", v))
    return bool(re.fullmatch(r"[A-Za-z][A-Za-z _./:-]{0,63}", v))   # a word, no digit: wallet-db-secret, HS256 is no


def secret_key(name: str, value=None) -> bool:
    """A key whose value is a credential by its name: a strong word anywhere (`DB_PASSWORD_PROD`), or a
    weak word as the last word (`PARTNER_AUTH`, `BANK_VA_PRIVATE_KEY`). A strong word followed by a
    qualifier is a business value when the value fits it (`PASSWORD_MIN_LENGTH` = `8`; not
    `DB_PASSWORD_URL` = `hunter2x`); without a value to look at, it counts as a business value. A key
    named exactly `KEY` is how a page writes the format, not a credential. The same rule for
    `_prod-config.md`, code defaults, JSON fields and `KEY` = `value` on a page."""
    words = key_words(name)
    if not words or name == "KEY":
        return False
    if _strong(words):
        last = words[-1]
        if last in QUALIFIERS and not strong_word(last):
            return value is not None and not _fits(last, str(value))
        return True
    return weak_word(words[-1])


def strong_name(name: str) -> bool:
    """A name that holds a strong credential word (`db.password`, `clientSecret`)."""
    return _strong(key_words(name))


def secret_name(name: str) -> bool:
    """A name that holds a credential word at all (strong anywhere, weak last), qualifier or not: used for
    JSON fields whose children inherit it and for the Business parameters tab."""
    words = key_words(name)
    return bool(words) and name != "KEY" and (_strong(words) or weak_word(words[-1]))


def client_id(name: str) -> bool:
    """`*_CLIENT_ID`, `*_APP_ID`: an id paired with a secret, not one itself: its value
    is shown even when it looks like a token."""
    words = key_words(name)
    return len(words) >= 2 and words[-1] == "id" and words[-2] in ("client", "app") and not secret_key(name)


def _pairs(pairs):
    """JSON object hook: a repeated field is kept under a new name, so each copy is checked."""
    out = {}
    for k, v in pairs:
        while k in out:
            k = "%s#2" % k
        out[k] = v
    return out


def json_value(value: str):
    """The parsed JSON object or list, or None when the value is not one."""
    v = value.strip()
    if not v.startswith(("{", "[")):
        return None
    try:
        obj = json.loads(v, object_pairs_hook=_pairs)
    except (ValueError, RecursionError):
        return None
    return obj if isinstance(obj, (dict, list)) else None


def is_masked(value: str) -> bool:
    """A value written masked (đã che inside it, ***): it is not the real value, so M7 does not compare it."""
    return "***" in value or HIDDEN in value


def mask_url(value: str):
    """A URL as it may be written: no user:password (the user name alone stays), no credential in the
    query or the fragment (`?token=…`, `#access_token=…` are dropped, other parameters stay). None when
    the value is not a URL."""
    m = URL_RE.match(value.strip())
    if not m:
        return None
    user = m.group(2)
    if ":" in user or user.count("@") > 1:
        user = ""

    def clean(part, mark):
        kept = [p for p in (part or "")[1:].split("&")
                if p and not (secret_key(p.split("=", 1)[0]) and _real(p.split("=", 1)[1] if "=" in p else "x"))]
        return mark + "&".join(kept) if kept else ""

    return "%s://%s%s%s%s%s" % (m.group(1), user, m.group(3), m.group(4), clean(m.group(5), "?"), clean(m.group(6), "#"))


def userinfo_problem(value: str):
    """A password before an `@`, with or without a scheme: `postgres://app:pa/ss@db`, `sa:123456@db:6379`,
    `jdbc:oracle:thin:scott/tiger@db`, `scott/tiger@orcl`. A user name alone (`app@db`, `core_bank@10.1.2.3`),
    an e-mail address, `jdbc:oracle:thin:@db` and a port before a path with an `@` in it
    (`x.com:8443/a@b`) stand."""
    for m in AT_RE.finditer(value):
        seg = m.group(1)
        if seg.lower().startswith("mailto:") or seg.endswith(":"):
            continue
        if "://" in seg:
            seg = seg.rsplit("://", 1)[1]
        if seg.lower().startswith("jdbc:"):   # jdbc:oracle:thin:scott/tiger@db: user/password after the last colon
            if "/" in seg.rsplit(":", 1)[1]:
                return "a password before @ (user/password@host): write the host with the user name only"
            continue
        if ":" not in seg:
            if re.fullmatch(r"[\w.-]+/[^/\s]+", seg) and "://" not in m.group(1):   # scott/tiger@orcl
                return "a password before @ (user/password@host): write the host with the user name only"
            continue
        after = seg.split(":", 1)[1]
        if not after or re.match(r"\d{1,5}(?:[/?#]|$)", after):   # a port, then a path, a query or a fragment
            continue
        return "a password before @ (user:password@host): write the host with the user name only"
    return None


def url_problem(value: str):
    """Why a URL in the value may not be written as is, or None (no URL, or only clean ones). The URL
    can sit inside a longer cell (`https://x/cb?sig=1 (PROD)`)."""
    why = userinfo_problem(value)
    if why:
        return why
    for found in URL_IN_RE.finditer(value):
        u = found.group(0).rstrip(".,;)")
        m = URL_RE.match(u)
        if not m:
            continue
        if token_in(m.group(4)):
            return "a token in the URL path"
        if mask_url(u) != u:
            return "a credential in the query: write it as %s" % mask_url(u)
    return None


def _real(v: str) -> bool:
    v = v.strip()
    return (bool(v) and v != HIDDEN and not BOOL_RE.fullmatch(v) and not PLACEHOLDER_VALUE_RE.fullmatch(v)
            and not v.startswith("${"))   # a bare value stops before `}`: `${DB_PASSWORD`


def auth_header(value: str) -> bool:
    """A Basic value that decodes to `user:password`, or a Bearer token (a JWT, a token shape, or 16+
    characters mixing letters and digits). Prose stands: `Basic authentication`, `Bearer JWT-HS256`."""
    for m in AUTH_HEADER_RE.finditer(value):
        tok = m.group(2).rstrip("._~-")   # the end of a sentence: `Basic dXNlcjpwYXNz.`
        if m.group(1).lower() == "basic":
            try:
                raw = base64.b64decode(tok + "=" * (-len(tok) % 4), validate=True)
            except (ValueError, binascii.Error):
                continue
            # `user:password` in printable ASCII; `Basic Operations.` decodes to bytes that start with `:`
            if raw.find(b":") > 0 and all(32 <= c < 127 for c in raw):
                return True
        elif tok.startswith("eyJ") or token_in(tok) or (len(tok) >= 16 and re.search(r"\d", tok)
                                                         and re.search(r"[A-Za-z]", tok)):
            return True
    return False


def assign_problem(value: str):
    """A credential in `name=value`, `name: value` or `--name value` inside the value (`host=db password=…`,
    `--db-password=…`, `"pwd": "x"`), or None. An empty value, a placeholder (`${DB_PASSWORD}`, `****`)
    and a boolean are no credential; an unclosed quote runs to the end of the value."""
    for m in ASSIGN_RE.finditer(value):
        name = m.group(1)
        v = next((g for g in m.groups()[1:5] if g is not None), None)
        v = v if v is not None else (m.group(6) or m.group(7) or "")
        if name.lower() == "key" and "=" not in m.group(0):
            continue   # `theo key: hai bảng` is prose; `?key=…` is a credential
        if v.lower() in SCHEME_WORDS:
            continue   # `Authorization: Bearer <token>`, `auth: basic` name a scheme (auth_header reads the token)
        if SPACED_RE.search(m.group(0)) and not strong_name(name):
            # prose: `độ dài OTP = 6 chữ số`, `salt = per-user` (a one-word name, counted before copy words are
            # dropped, so `TOKEN_PROD = x` is no prose), `JWT_TOKEN = 900 giây` (a number and its unit)
            if len(raw_words(name)) == 1 or (NUMBER_RE.fullmatch(v) and UNIT_RE.match(value, m.end(7) if m.group(7) else m.end())):
                continue
        if secret_key(name, v) and _real(v):
            return "a credential in %s=…: write %s=%s" % (name, name, HIDDEN)
    for m in COMPARE_RE.finditer(value):
        # `password == "Hunter2x"`, `DB_PASSWORD == Hunter2x`: a literal compared with a strong name;
        # `password == confirmPassword` compares two names
        name, quoted, v = m.group(1), m.group(2), m.group(3)
        if strong_name(name) and (quoted or re.search(r"\d", v)) and _real(v) and v.lower() not in ("null", "nil", "none"):
            return "a credential compared in %s == …: write %s == %s" % (name, name, HIDDEN)
    for m in COLON_RE.finditer(value):
        name, v = m.group(1), m.group(2)
        if name.lower() == "key" or v.lower() in SCHEME_WORDS:
            continue   # `Authorization:Bearer`, `auth:basic` name a scheme, not a credential
        if v.isdigit() and len(v) <= 5 and not strong_name(name) and key_words(name)[-1:] not in (["pin"], ["otp"], ["pass"], ["token"]):
            continue   # a port: `auth:8080`; `db.password:123456`, `pin:1234` are credentials
        if secret_key(name, v) and _real(v):
            return "a credential in %s:…: write %s: %s" % (name, name, HIDDEN)
    for m in FLAG_SPACE_RE.finditer(value):
        if secret_key(m.group(1), m.group(2)) and _real(m.group(2)):
            return "a credential after --%s: write --%s %s" % (m.group(1), m.group(1), HIDDEN)
    if auth_header(value):
        return "an Authorization header value (Bearer / Basic): write %s" % HIDDEN
    if CURL_USER_RE.search(value):
        return "a password after -u user: write the user name only"
    return None


def _label_name(name: str) -> bool:
    # a JSON field `key` names something (`{"key": "orders"}`); its value still passes the token rule
    return name.lower() == "key" or (not secret_name(name) and
                                     name.lower().endswith(("name", "key", "param", "parameter", "code", "field")))


def json_problem(obj, path="", inherited=False):
    """Why a JSON value may not be written as is, or None. A field named like a credential holds đã che,
    nothing or a boolean — and so does everything below it (`{"credentials": {"admin": "x"}}`), where a
    qualifier exempts only a number or a boolean (`{"token": {"ttl": 3600}}`); a `*value` field next to a
    `*name` / `*key` / `param` field that names a credential (`[{"name": "DB_PASSWORD", "value": "x"}]`)
    is one too; every string passes value_problem."""
    def leaf_problem(here, x, sec):
        if sec and not isinstance(x, bool) and x is not None and _real(str(x)):
            return "field %s holds a credential: write %s" % (here, HIDDEN)
        why = value_problem(x) if isinstance(x, str) else None
        return why and "field %s holds %s" % (here, why)

    if isinstance(obj, list):
        for i, x in enumerate(obj):
            here = "%s[%d]" % (path, i)
            why = json_problem(x, here, inherited) if isinstance(x, (dict, list)) else leaf_problem(here, x, inherited)
            if why:
                return why
        return None
    if not isinstance(obj, dict):
        return leaf_problem(path, obj, inherited)
    labels = set() if inherited else {k for k, x in obj.items() if _label_name(str(k)) and isinstance(x, str)}
    named_secret = any(secret_name(obj[k]) for k in labels)
    for k, x in obj.items():
        name = str(k)
        here = "%s.%s" % (path, name) if path else name
        if name in labels:   # a label names the value; it is no credential itself
            why = leaf_problem(here, x, False)
            if why:
                return why
            continue
        if inherited and key_words(name)[-1:] and key_words(name)[-1] in QUALIFIERS:
            sec = not (isinstance(x, bool) or (isinstance(x, (int, float)) and not isinstance(x, bool))
                       or BOOL_RE.fullmatch(str(x)) or NUMBER_RE.fullmatch(str(x)))
        else:
            sec = inherited or (secret_name(name) if isinstance(x, (dict, list)) else secret_key(name, x)) or \
                (named_secret and name.lower().endswith(("value", "val")))
        why = json_problem(x, here, sec) if isinstance(x, (dict, list)) else leaf_problem(here, x, sec)
        if why:
            return why
    return None


def value_problem(value: str, shape_rule: bool = True):
    """Why a value may not be written whatever its key, or None. Refused: a PEM key or certificate, a
    token (unless shape_rule is off, for a client id), a password in a URL or a connection string
    (`password=…`, `?token=…`, `user:pw@host`), a JSON field named like a credential. Written as they
    are: e-mail addresses, hosts and IPs, user names, JSON."""
    v = value.strip()
    if "-----begin" in v.lower():
        return "a PEM key or certificate: write %s" % HIDDEN
    obj = json_value(v)
    if obj is not None:
        return json_problem(obj)
    why = url_problem(v) or assign_problem(v)
    if why:
        return why
    if shape_rule and token_in(v):
        return "a token-shaped value: write %s" % HIDDEN
    return None


def page_problem(key: str, value: str):
    """Why `KEY` = `value` may not stand in a store file, or None: the same rule as a PROD value
    (value_allowed)."""
    v = value.strip()
    if secret_key(key, v) and not BOOL_RE.fullmatch(v):
        return "a value of a credential key: write %s" % HIDDEN
    return value_problem(v, shape_rule=not client_id(key))


def value_allowed(kind: str, key: str, value: str) -> bool:
    """May a PROD value (or a code default) be written as is? The same rule for env, db and code
    defaults (kind is kept for the callers): no value of a credential key (secret_key), a boolean
    excepted; then value_problem — without the token-shape rule for a client id."""
    v = value.strip()
    if secret_key(key, v) and not BOOL_RE.fullmatch(v):
        return False
    return value_problem(v, shape_rule=not client_id(key)) is None
