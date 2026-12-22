"""The study bot works with OpenRouter by default and with any OpenAI-compatible server if the student sets one.

The page's own script runs under node through `botAsk`, the function behind the button, with a fake network. No key,
no model and no special hardware: what is checked is where each request goes and what it carries.
"""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

INDEX = Path(__file__).resolve().parent.parent / "teach" / "web" / "index.html"
NODE = shutil.which("node")

HARNESS = r"""
const store = Object.assign({ or_key: 'OPENROUTER-SECRET' }, SETUP.store);
if (SETUP.noKey) delete store.or_key;
const calls = [], els = {};
const el = (v) => Object.assign({ value: '', innerHTML: '', textContent: '', disabled: false, checked: false,
  selectedOptions: [{ dataset: {} }], removeAttribute() {}, insertAdjacentHTML() {} }, v);
Object.assign(els, { bm: el({ value: 'openai/gpt-5-mini' }), bx: el({ value: 'content' }), bc: el({ value: 'cka' }),
  bt: el({ value: SETUP.topic === undefined ? '1.1' : SETUP.topic }), bq: el({ value: SETUP.q || 'where are the password hashes?' }), bh: el({ checked: !!SETUP.history }) });
globalThis.document = { getElementById: (id) => els[id] || (els[id] = el()), querySelector: () => el(), documentElement: {}, addEventListener() {} };
globalThis.window = { scrollTo() {}, addEventListener() {} };
globalThis.location = { origin: 'https://study.example' };
globalThis.localStorage = { getItem: (k) => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = v; }, removeItem: (k) => { delete store[k]; } };
const topic = Array.from({ length: 40 }, (_, i) => `## Part ${i}\n` + 'river mountain forest '.repeat(60)).join('\n')
  + '\n## Accounts\nThe password hashes live in /etc/shadow.\n```bash\n# not a heading\nls\n```\n';
globalThis.fetch = async (url, o = {}) => {
  calls.push({ url: String(url), headers: o.headers || {}, body: o.body ? JSON.parse(o.body) : null });
  const ok = (d) => ({ ok: true, status: 200, json: async () => d });
  if (/chat\/completions$/.test(url)) {
    if (SETUP.down) throw new TypeError('Failed to fetch');
    if (SETUP.http) return { ok: false, status: SETUP.http, json: async () => { throw new Error('not json'); } };
    const asksIds = /JSON array of its ids/.test(calls.at(-1).body.messages[0].content);
    return ok({ choices: [{ message: { content: asksIds ? '["1.1"]' : 'In /etc/shadow.' }, finish_reason: 'stop' }], usage: {} });
  }
  if (/\/models$/.test(url) && !String(url).startsWith('/')) return ok({ data: [{ id: 'local-one' }] });
  if (/\/topics\//.test(url)) return ok({ content: topic, exercises: '', generated_by: {} });
  if (/\/api\/certs\//.test(url)) return ok({ cert: { name: 'CKA' }, topics: [{ id: '1.1', title: 'Accounts', available: true }] });
  return ok({});
};
"""

REPORT = r"""
LANG = 'en'; BOT_MODELS = { tiers: { low: [{ id: 'openai/gpt-5-mini', tools: 'calls' }] } };
(async () => {
  RUN;
  const html = (id) => (els[id] ? els[id].innerHTML || els[id].textContent : '');
  console.log('@@' + JSON.stringify({ calls, out: html('bout'), now: html('bnow'), test: html('ot'), store }));
})();
"""


def ask(**setup) -> dict:
    page = "\n".join(re.findall(r"<script>([\s\S]*?)</script>", INDEX.read_text(encoding="utf-8")))
    page = re.sub(r"\(async \(\) => \{\s*document\.documentElement\.lang[\s\S]*$", "", page)
    run = setup.pop("run", "await botAsk()")
    script = f"const SETUP = {json.dumps(setup)};\n{HARNESS}{page}\n{REPORT.replace('RUN', run)}"
    out = subprocess.run([NODE, "-"], input=script, capture_output=True, text=True, timeout=30)
    if "@@" not in out.stdout:
        raise AssertionError(out.stderr[-1500:])
    return json.loads(out.stdout.split("@@")[1])


def own(**extra) -> dict:
    return {"bot_own": json.dumps({"on": True, "url": "http://localhost:11434/v1/", "model": "local-one", "ctx": 8192, **extra})}


def chats(result: dict) -> list:
    return [c for c in result["calls"] if c["url"].endswith("/chat/completions")]


@unittest.skipIf(NODE is None, "node not installed")
class OwnServerTests(unittest.TestCase):
    def test_without_an_own_server_nothing_changes(self):
        for store in ({}, {"bot_own": json.dumps({"on": False, "url": "http://localhost:1/v1", "model": "x"})}, {"bot_own": "not json"}):
            call, = chats(ask(store=store))
            self.assertEqual(call["url"], "https://openrouter.ai/api/v1/chat/completions")
            self.assertEqual(call["headers"]["Authorization"], "Bearer OPENROUTER-SECRET")
            self.assertEqual((call["body"]["model"], call["body"]["max_tokens"]), ("openai/gpt-5-mini", 2000))
            self.assertIn("Part 39", call["body"]["messages"][0]["content"])   # the whole topic, as before

    def test_no_key_and_no_server_sends_nothing(self):
        result = ask(store={}, noKey=True)
        self.assertEqual(chats(result), [])
        self.assertIn("Add your OpenRouter key", result["out"])

    def test_own_server_needs_no_key_and_never_sees_the_openrouter_one(self):
        self.assertTrue(chats(ask(store=own(), noKey=True)))
        for extra in ({}, {"key": "MINE"}):
            result = ask(store=own(**extra))
            call, = chats(result)
            self.assertEqual(call["url"], "http://localhost:11434/v1/chat/completions")
            self.assertEqual(call["headers"].get("Authorization"), "Bearer MINE" if extra else None)
            self.assertNotIn("OPENROUTER-SECRET", json.dumps(result["calls"]))
            self.assertFalse(any("openrouter" in c["url"] for c in result["calls"]))
            self.assertNotIn("reasoning", call["body"])
            self.assertIn("local-one", result["now"])

    def test_an_own_server_is_not_counted(self):
        self.assertTrue(any(c["url"] == "/api/bot/used" for c in ask(store={})["calls"]))
        self.assertFalse(any(c["url"] == "/api/bot/used" for c in ask(store=own())["calls"]))

    def test_material_fits_the_context_and_keeps_the_answer(self):
        for ctx in (2048, 4096, 8192):
            result = ask(store=own(ctx=ctx))
            call, = chats(result)
            text = call["body"]["messages"][0]["content"]
            self.assertIn("/etc/shadow", text)
            self.assertLessEqual(len(text) / 3 + call["body"]["max_tokens"], ctx)
            self.assertRegex(result["now"], r"topic sections sent: \d+/\d+")
        self.assertNotIn("sections sent", ask(store=own(ctx=65536))["now"])

    def test_a_long_conversation_is_trimmed_to_the_context(self):
        turns = [{"role": r, "content": f"{i}" + "x" * 1200} for i in range(3) for r in ("user", "assistant")]
        run = f"BOT.hist = {json.dumps(turns)}; await botAsk()"
        self.assertEqual(len(chats(ask(store={}, history=True, run=run))[0]["body"]["messages"]), 8)
        self.assertEqual(len(chats(ask(store=own(), history=True, run=run))[0]["body"]["messages"]), 4)   # the last turn fits
        self.assertEqual(len(chats(ask(store=own(ctx=4096), history=True, run=run))[0]["body"]["messages"]), 2)

    def test_whole_certification_works_without_tools(self):
        first, second = chats(ask(store=own(), topic=""))
        self.assertNotIn("tools", first["body"])
        self.assertIn("/etc/shadow", json.dumps(second["body"]["messages"]))
        self.assertLessEqual(sum(len(m["content"]) for m in second["body"]["messages"]) / 3 + second["body"]["max_tokens"], 8192)

    def test_an_incomplete_form_says_so_instead_of_paying_openrouter(self):
        for broken in ({"url": ""}, {"url": "javascript:alert(1)"}, {"url": "localhost:11434"}, {"model": " "}):
            result = ask(store=own(**broken))
            self.assertEqual(chats(result), [], broken)
            self.assertIn("http(s) address and a model", result["out"])

    def test_errors_name_the_own_server(self):
        self.assertIn("CORS", ask(store=own(), down=True)["now"])
        broken = ask(store=own(), http=502)["now"]
        self.assertIn("HTTP 502", broken)
        self.assertNotIn("OpenRouter", broken)

    def test_the_test_button_lists_models_and_fills_the_only_one(self):
        run = "$('oo').checked = true; $('ou').value = 'http://localhost:11434/v1/chat/completions'; await ownTest()"
        result = ask(store={}, run=run)
        self.assertEqual([c["url"] for c in result["calls"] if "11434" in c["url"]], ["http://localhost:11434/v1/models"])
        self.assertIn("local-one", result["test"])
        self.assertEqual(json.loads(result["store"]["bot_own"])["model"], "local-one")

    def test_every_language_has_every_string(self):
        html = INDEX.read_text(encoding="utf-8")
        for key in ("ownTitle", "ownUse", "ownUrl", "ownModel", "ownKey", "ownCtx", "ownTest", "ownOk", "ownNote", "ownErr", "ownNet", "ownBad", "ownFit"):
            self.assertEqual(len(re.findall(rf"\b{key}: '", html)), 7, key)


if __name__ == "__main__":
    unittest.main()
