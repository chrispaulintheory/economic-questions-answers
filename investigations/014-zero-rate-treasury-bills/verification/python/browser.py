"""Optional local Chrome check. Use a disposable profile and an instrumented copy."""
import html
from pathlib import Path
import subprocess
import sys
import tempfile

site = Path(__file__).resolve().parents[2] / "website"
test = """<script>
try {
  const check = (ok,why) => {if (!ok) throw Error(why)};
  const status = () => el("headline").textContent;
  const field = (name,n) => {
    el(name).value = n;
    el(name).dispatchEvent(new Event("input",{bubbles:true}));
  };
  check(status().includes("$100 short"),"initial maturity");
  check(document.querySelectorAll("#entries tr").length===13,"rows");
  field("limit",99);
  check(status().includes("$1 short"),"partial");
  el("credit").click();
  check(status().includes("40 weeks"),"credit");
  el("renew").click();
  check(document.querySelectorAll("tr.due").length===3,"renewals");
  el("switch").click();
  check(el("entries").rows[13].cells[4].innerText==="100","draw");
  el("direct").click();
  check(!document.querySelector("tr.due"),"no maturities");
  field("start",41);
  check(status().includes("Check"),"invalid");
  el("reset").click();
  check(status().includes("$100 short"),"reset");
  check([...document.querySelectorAll("input")].every(e=>e.labels.length),"labels");
  document.querySelector("details").open=true;
  check(document.documentElement.scrollWidth<=innerWidth+1,"overflow");
  document.body.dataset.result="PASS "+innerWidth;
} catch(e) {document.body.dataset.result="FAIL "+e.message}
if (parent!==window) parent.postMessage(document.body.dataset.result,"*");
</script>"""
with tempfile.TemporaryDirectory() as tmp:
    page = Path(tmp) / "index.html"
    code = (site / "index.html").read_text() + test
    (Path(tmp) / "model.js").write_text((site / "model.js").read_text())
    for w in (390, 1230):
        page.write_text(code if w == 1230 else
            '<!doctype html><body><script>onmessage=e=>document.body.dataset.result=e.data</script>'
            '<iframe width="390" height="1000" srcdoc="'+html.escape(code)+'"></iframe></body>')
        output = subprocess.run([sys.argv[1], "--headless","--disable-background-networking",
            "--no-first-run","--disable-sync","--user-data-dir="+tmp+"/profile",
            "--window-size=1230,1000", "--dump-dom", page.as_uri()],
            check=True, capture_output=True, text=True, timeout=150).stdout
        result = output.split('data-result="', 1)[1].split('"')[0]
        print(result, flush=True)
        assert result == f"PASS {w}"
