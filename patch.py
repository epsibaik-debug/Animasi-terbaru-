from pathlib import Path

tpl = Path('skills/roblox/template.html')
s = tpl.read_text()
i = s.index('const stage = makeStage')
scene = Path('Bengkel.js').read_text()
tpl.write_text(s[:i] + scene + "\n</script>\n</div>\n</body></html>\n")
print('adegan bengkel kepasang')
