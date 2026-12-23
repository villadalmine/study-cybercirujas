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
Object.assign(els, { bm: el({ value: 'openai/gpt-5-mini', selectedOptions: [{ dataset: { t: 'effort' } }] }), be: el({ value: 'low' }), bx: el({ value: 'content' }), bc: el({ value: 'cka' }),
  bt: el({ value: SETUP.topic === undefined ? '1.1' : SETUP.topic }), bq: el({ value: SETUP.q || 'where are the password hashes?' }), bh: el({ checked: !!SETUP.history }) });
globalThis.document = { getElementById: (id) => els[id] || (els[id] = el()), querySelector: () => el(), documentElement: {}, addEventListener() {} };
globalThis.window = { scrollTo() {}, addEventListener() {} };
globalThis.location = { origin: 'https://study.example' };
globalThis.localStorage = { getItem: (k) => (k in store ? store[k] : null), setItem: (k, v) => { if (SETUP.noStore) throw new Error('blocked'); store[k] = v; }, removeItem: (k) => { delete store[k]; } };
const filler = SETUP.text || Array.from({ length: 40 }, (_, i) => `## Part ${i}\n` + 'river mountain forest '.repeat(60)).join('\n')
  + '\n## Accounts\nThe password hashes live in /etc/shadow.\n```bash\n# not a heading\nls\n```\n';
const topic = filler;
const ids = SETUP.ids || ['1.1'];
globalThis.fetch = async (url, o = {}) => {
  calls.push({ url: String(url), headers: o.headers || {}, body: o.body ? JSON.parse(o.body) : null });
  const ok = (d) => ({ ok: true, status: 200, json: async () => d });
  if (/chat\/completions$/.test(url)) {
    if (SETUP.onChat) eval(SETUP.onChat);
    if (SETUP.empty) return ok({ choices: [] });
    if (SETUP.down) throw new TypeError('Failed to fetch');
    if (SETUP.http) return { ok: false, status: SETUP.http, json: async () => { if (SETUP.why) return { error: { message: SETUP.why } }; throw new Error('not json'); } };
    const asksIds = /JSON array of its ids/.test(calls.at(-1).body.messages[0].content);
    return ok({ choices: [{ message: { content: asksIds ? JSON.stringify(ids) : SETUP.reply || 'In /etc/shadow.' }, finish_reason: 'stop' }], usage: {} });
  }
  if (/\/models$/.test(url) && !String(url).startsWith('/')) return ok({ data: (SETUP.models || ['local-one']).map((id) => ({ id })) });
  if (SETUP.siteDown && /\/api\/certs/.test(url)) throw new TypeError('Failed to fetch');
  if (/\/api\/paths/.test(url)) return ok({ road: { name: 'Road', steps: [['cka'], ['ckad'], ['cks']] } });
  if (/\/topics\//.test(url)) return ok({ content: topic, exercises: '', generated_by: {} });
  if (/\/api\/certs\//.test(url)) return ok({ cert: { name: 'CKA' }, topics: ids.map((id) => ({ id, title: 'Accounts', available: true })) });
  return ok({});
};
"""

REPORT = r"""
LANG = 'en'; BOT_MODELS = { tiers: { low: [{ id: 'openai/gpt-5-mini', tools: 'calls' }] } };
(async () => {
  RUN;
  const html = (id) => (els[id] ? els[id].innerHTML || els[id].textContent : '');
  console.log('@@' + JSON.stringify({ calls, extra: typeof EXTRA === 'undefined' ? null : EXTRA, off: Object.fromEntries(['bk', 'bm', 'be'].map((i) => [i, !!(els[i] && els[i].disabled)])), out: html('bout'), now: html('bnow'), test: html('ot'), store }));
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
            self.assertEqual(call["body"]["reasoning"], {"effort": "low"})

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
        run = f"BOT.hist = {json.dumps(turns)}.map((m) => Object.assign(m, {{ to: botPlace(botOwn()) }})); await botAsk()"
        self.assertEqual(len(chats(ask(store={}, history=True, run=run))[0]["body"]["messages"]), 8)
        for ctx, messages in ((8192, 6), (4096, 4), (2048, 4)):   # two turns, one, one shortened
            result = ask(store=own(ctx=ctx), history=True, run=run)
            call, = chats(result)
            self.assertEqual(len(call["body"]["messages"]), messages)
            self.fits(call, ctx)
            self.assertIn("conversation was shortened", result["now"])

    def test_an_ordinary_long_answer_is_remembered_whole(self):
        run = "await botAsk(); $('bq').value = 'and the second one?'; await botAsk()"
        for reply in ("a" * 4000, "\u7532" * 1500):
            for topic in ("1.1", ""):
                result = ask(store=own(), history=True, reply=reply, run=run, topic=topic)
                self.assertIn(reply, json.dumps(chats(result)[-1]["body"]["messages"][1:3], ensure_ascii=False))
                self.assertNotIn("shortened", result["now"])
                self.fits(chats(result)[-1], 8192)
        short = ask(store=own(ctx=4096), history=True, reply="a" * 6000, run=run)
        self.assertIn("a" * 1000, chats(short)[-1]["body"]["messages"][2]["content"])
        self.assertIn("conversation was shortened", short["now"])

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
        self.assertNotIn("OPENROUTER-SECRET", json.dumps(result["calls"]))
        headers = [c["headers"] for c in ask(store={}, run="$('ok').value = 'MINE'; " + run)["calls"] if "11434" in c["url"]]
        self.assertEqual([h.get("Authorization") for h in headers], ["Bearer MINE"])
        self.assertNotIn("Authorization", [c for c in result["calls"] if "11434" in c["url"]][0]["headers"])
        self.assertIn('<option value="local-one">', ask(store={}, run=run + "; globalThis.EXTRA = $('oml').innerHTML")["extra"])
        self.assertEqual(json.loads(result["store"]["bot_own"])["model"], "local-one")

    # --- what the review of #366 broke without a test noticing

    def fits(self, call, ctx):
        size = "ownTokens(" + json.dumps("".join(m["content"] for m in call["body"]["messages"])) + ")"
        tokens = ask(store={}, run=f"globalThis.EXTRA = {size}")["extra"]
        self.assertLessEqual(tokens + call["body"]["max_tokens"], ctx)

    def test_the_own_key_never_reaches_openrouter(self):
        off = {"bot_own": json.dumps({"on": False, "url": "http://localhost:1/v1", "model": "x", "key": "MINE"})}
        self.assertNotIn("MINE", json.dumps(ask(store=off)["calls"]))

    def test_a_conversation_stays_where_it_was_said(self):
        switch = "$('oo').checked = %s; $('ou').value = 'http://localhost:11434/v1'; $('om').value = 'local-one'; ownSave();"
        for first, second in (("true", "false"), ("false", "true")):
            run = f"{switch % first} $('bq').value = 'PRIVATE'; await botAsk(); {switch % second} $('bq').value = 'other'; await botAsk()"
            for topic in ("1.1", ""):   # one topic, and the whole certification
                calls = chats(ask(store={}, history=True, run=run, topic=topic))
                asked = [c for c in calls if "PRIVATE" in json.dumps(c["body"])]
                self.assertTrue(asked)
                self.assertEqual({c["url"] for c in asked}, {calls[0]["url"]})
                self.assertNotEqual(calls[0]["url"], calls[-1]["url"])
        back = f"{switch % 'true'} $('bq').value = 'PRIVATE'; await botAsk(); await botAsk()"
        self.assertEqual(len(chats(ask(store={}, history=True, run=back))[1]["body"]["messages"]), 4)

    def test_a_question_does_not_change_address_halfway(self):
        flip = "store.bot_own = '{}'; OWN_FORM = null"
        first, second = chats(ask(store=own(), topic="", onChat=flip))
        self.assertEqual({first["url"], second["url"]}, {"http://localhost:11434/v1/chat/completions"})
        self.assertEqual(second["body"]["model"], "local-one")

    def test_a_browser_that_does_not_store_still_obeys_the_box(self):
        run = "$('oo').checked = true; $('ou').value = 'http://localhost:11434/v1'; $('om').value = 'local-one'; ownSave(); await botAsk()"
        call, = chats(ask(store={}, noStore=True, run=run))
        self.assertTrue(call["url"].startswith("http://localhost:11434/"))

    def test_the_openrouter_controls_switch_off_and_on(self):
        run = "$('oo').checked = %s; $('oc').value = '1024'; ownSave()"
        self.assertEqual(ask(store={}, run=run % "true")["off"], {"bk": True, "bm": True, "be": True})
        back = f"$('be').disabled = $('bk').disabled = $('bm').disabled = true; {run % 'false'}"
        self.assertEqual(ask(store=own(), run=back)["off"], {"bk": False, "bm": False, "be": False})
        self.assertEqual(ask(store={}, run=(run % "true") + "; globalThis.EXTRA = [$('oc').value, ownRead().ctx]")["extra"], [2048, 2048])

    def test_drawing_the_page_does_not_invent_an_estimate(self):
        self.assertEqual(ask(store={}, run="ownApply(); globalThis.EXTRA = $('best') ? $('best').textContent : ''")["extra"], "")

    def test_what_the_server_or_the_form_says_is_text_not_html(self):
        bad = '"><img src=x onerror=alert(1)>'
        self.assertNotIn("<img", ask(store=own(model=bad))["now"])
        self.assertNotIn("<img", ask(store=own(), http=500, why=bad)["now"])
        listed = "$('oo').checked = true; $('ou').value = 'http://localhost:1/v1'; await ownTest(); globalThis.EXTRA = $('oml').innerHTML"
        self.assertNotIn("<img", ask(store={}, models=[bad], run=listed)["extra"])
        form = ask(store=own(model=bad, url=bad, key=bad), run="globalThis.EXTRA = ownForm()")["extra"]
        self.assertNotIn("<img", form)

    def test_chinese_and_japanese_count_one_token_per_character(self):
        self.assertEqual(ask(store={}, run="globalThis.EXTRA = [ownTokens('用户帐户'), ownTokens('ひらがな'), ownTokens('abcdef')]")["extra"], [4, 4, 2])
        text = "\n".join(f"## 部分 {i}\n" + "河流山脉森林" * 80 for i in range(40))
        call, = chats(ask(store=own(), text=text, q="河流在哪里？"))
        self.fits(call, 8192)

    def test_a_long_question_leaves_less_room_for_material(self):
        call, = chats(ask(store=own(), q="hashes " * 900))
        self.fits(call, 8192)
        result = ask(store=own(ctx=2048), q="hashes " * 900)
        self.assertEqual(chats(result), [])   # it cannot fit: said, not cut in silence
        self.assertIn("does not fit in the context", result["now"])
        for size in range(3000, 4200, 100):   # never an answer "from the material" that carried none
            result = ask(store=own(ctx=2048), q="hashes " * (size // 7))
            for call in chats(result):
                self.assertIn("Use ONLY the material", call["body"]["messages"][0]["content"])

    def test_a_question_without_material_is_measured_too(self):
        run = "$('bx').value = 'none'; await botAsk()"
        self.assertEqual(len(chats(ask(store=own(ctx=2048), q="hello", run=run))), 1)
        result = ask(store=own(ctx=2048), q="hashes " * 900, run=run)
        self.assertEqual(chats(result), [])
        self.assertIn("does not fit in the context", result["now"])

    def test_one_huge_section_sends_its_beginning(self):
        call, = chats(ask(store=own(ctx=2048), text="## Only\n" + "alpha beta " * 5000))
        self.assertIn("alpha beta", call["body"]["messages"][0]["content"])
        self.fits(call, 2048)

    def test_real_topics_never_exceed_the_context(self):
        # Uneven sections, as the corpus has: the lines that join them count too (one question in six was refused).
        corpus = INDEX.parent.parent.parent / "certs"
        cases = []
        for path in sorted(corpus.glob("*/*/en/content.md"))[::40]:
            text = path.read_text(encoding="utf-8")
            for title in re.findall(r"^#{2,3} (.+)$", text, re.M)[:4]:
                cases.append([text, title])
        self.assertGreater(len(cases), 20)
        run = f"""globalThis.EXTRA = []; for (const ctx of [2048, 8192, 16384]) {{ const own = {{ ctx }}, cases = {json.dumps(cases)};
          for (const [text, q] of cases) {{ const m = (c) => [{{ content: c }}, {{ content: q }}];
            const fit = ownFit(text, q, ownRoom(own, m(' '))); if (ownSize(m(fit.text)) + ownAnswer(own, BOT_CAP) + OWN_MARKUP > ctx || !fit.text) EXTRA.push([ctx, q]); }} }}"""
        self.assertEqual(ask(store={}, run=run)["extra"], [])

    def test_a_hash_inside_code_is_not_a_heading_and_long_sections_are_split(self):
        run = "globalThis.EXTRA = [ownFit('## A\\n```\\n# comment\\nls\\n```\\n## B\\nx', 'q', 999).total, ownFit('## A\\n' + 'word '.repeat(4000), 'q', 99999).total]"
        self.assertEqual(ask(store={}, run=run)["extra"], [2, 6])
        lines = "## A\n" + "\n".join(f"line {i} of a long section" for i in range(900)) + "\n## B\n" + "other " * 3000
        text = ask(store={}, run=f"globalThis.EXTRA = ownFit({json.dumps(lines)}, 'line', 9000).text")["extra"]
        self.assertIn(lines[:20000], text)   # what goes together arrives as it was written
        few = ask(store={}, run=f"globalThis.EXTRA = ownFit({json.dumps(lines.split("## B")[0])}, 'line', 4500).text")["extra"]
        self.assertEqual(set(few.split("\n")) - set(lines.split("\n")) - {""}, set())   # no line cut inside

    def test_another_tab_does_not_move_a_ticked_box(self):
        call, = chats(ask(store=own(), run="ownForm(); store.bot_own = JSON.stringify({ on: false }); await botAsk()"))
        self.assertTrue(call["url"].startswith("http://localhost:11434/"))

    def test_a_syllabus_that_fills_the_context_is_said_before_asking(self):
        result = ask(store=own(ctx=2048), topic="", ids=[f"1.{i}" for i in range(200)])
        self.assertEqual(chats(result), [])
        self.assertIn("does not fit in the context", result["now"])

    def test_two_letter_commands_count_as_words(self):
        text = "\n".join(f"## Part {i}\n" + "river mountain " * 90 for i in range(40)) + "\n## Listing\nls shows files. " + "valley stone " * 90
        call, = chats(ask(store=own(ctx=2048), text=text, q="ls?"))
        self.assertIn("ls shows files", call["body"]["messages"][0]["content"])

    def test_a_whole_certification_on_a_small_context_sends_fewer_topics(self):
        ids = ["1.1", "1.2", "1.3", "1.4"]
        for ctx, topics in ((2048, 1), (8192, 4)):
            result = ask(store=own(ctx=ctx), topic="", ids=ids)
            last = chats(result)[-1]
            self.fits(last, ctx)
            self.assertIn("password hashes live", last["body"]["messages"][-1]["content"])
            self.assertEqual(sum(f"--- {i} ---" in last["body"]["messages"][-1]["content"] for i in ids), topics)
            self.assertEqual(sum(i in result["now"].split("topic sections")[0] for i in ids), topics)
            self.assertRegex(result["now"], r"topic sections sent: \d+/\d+")

    def career(self, **setup):
        return ask(run="botSelection = () => ({ picked: 'path:road', path: 'road', cert: '', topic: '', mode: 'none' }); await botAsk('plan')", **setup)

    def test_a_career_fits_and_reports_the_real_error(self):
        result = self.career(store=own(), reply="long note " * 900)
        self.assertEqual(len(chats(result)), 4)
        for call in chats(result):
            self.fits(call, 8192)
        self.assertIn("notes were shortened", result["now"])
        self.assertNotIn("was cut off", result["now"])   # the model did finish
        self.assertIn("CORS", self.career(store=own(), down=True)["now"])
        self.assertIn("HTTP 401", self.career(store=own(), http=401)["now"])

    def test_each_failure_is_blamed_on_who_failed(self):
        self.assertIn("HTTP 200", ask(store=own(), empty=True)["now"])
        self.assertNotIn("CORS", ask(store=own(), empty=True)["now"])
        self.assertNotIn("CORS", ask(store=own(), topic="", siteDown=True)["now"])

    def test_every_language_has_every_string(self):
        html = INDEX.read_text(encoding="utf-8")
        for key in ("ownTitle", "ownUse", "ownUrl", "ownModel", "ownKey", "ownCtx", "ownTest", "ownOk", "ownNote", "ownErr", "ownNet", "ownLong", "ownBad", "ownFit", "ownHist", "ownNotes"):
            self.assertEqual(len(re.findall(rf"\b{key}: '", html)), 7, key)


if __name__ == "__main__":
    unittest.main()
