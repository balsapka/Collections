import sys, subprocess, pathlib, markdown
src = pathlib.Path(sys.argv[1]); out = src.with_suffix(".pdf")
body = markdown.markdown(src.read_text(), extensions=["tables"])
css = """
@page { size: A4; margin: 14mm 15mm; }
body { font-family: -apple-system, 'Helvetica Neue', Arial, sans-serif; font-size: 10pt; color: #1d2733; line-height: 1.4; }
h1 { color: #14325c; font-size: 19pt; margin: 0 0 4px; }
h2 { color: #14325c; font-size: 13pt; border-bottom: 2px solid #14325c; padding-bottom: 2px; margin-top: 18px; }
h2, h3 { break-after: avoid; page-break-after: avoid; } table { break-inside: auto; } tr { break-inside: avoid; }
h3 { color: #14325c; font-size: 11pt; margin-top: 12px; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 10px; font-size: 9pt; page-break-inside: avoid; }
th { background: #14325c; color: #fff; text-align: left; padding: 4px 6px; }
td { padding: 3px 6px; border-bottom: 1px solid #d6dde6; vertical-align: top; }
tr:nth-child(even) td { background: #f2f5f9; }
em { color: #55606e; }
table.sum td { background: #f2f5f9; } table.sum td.k { font-weight: 600; color: #14325c; width: 18%; }
td.n, th.n { text-align: right; }
table.detect tr.grp td { font-weight: 600; border-top: 1px solid #9fb0c4; }
table.detect tr td { background: #fff; }
td.ok { background: #d9efdc !important; } td.risk { background: #fbeccb !important; } td.no { background: #f6d5d5 !important; }
p.key { font-size: 8.5pt; margin: 0 0 8px; } p.key span { padding: 2px 7px; margin-right: 8px; border-radius: 3px; }
p.key .ok { background: #d9efdc; } p.key .risk { background: #fbeccb; } p.key .no { background: #f6d5d5; }
p.formula { font-family: Menlo, monospace; font-size: 9pt; background: #f2f5f9; padding: 6px 10px; }
hr { border: 0; border-top: 1px solid #c9d2dd; margin: 18px 0 0; break-after: page; page-break-after: always; }
img { width: 100%; max-width: 165mm; display: block; margin: 6px auto 10px; break-inside: avoid; }
p { orphans: 3; widows: 3; }
"""
html = f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"
tmp = src.with_suffix(".tmp.html"); tmp.write_text(html)
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless", "--disable-gpu",
                "--no-pdf-header-footer", f"--print-to-pdf={out}", tmp.resolve().as_uri()], check=True, capture_output=True)
tmp.unlink(); print(out)
