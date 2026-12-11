"""Rakit episode: python build.py template.html audio_campuran.mp3 episodeN.html"""
import sys,base64,subprocess,pathlib,tempfile
tpl,mp3,out=sys.argv[1:4]
eng=pathlib.Path(__file__).resolve().parent.parent/'assets'/'engine'
h=pathlib.Path(tpl).read_text().replace('/*MASCOT*/',(eng/'mascot.js').read_text())
h=h.replace('__MP3__',base64.b64encode(pathlib.Path(mp3).read_bytes()).decode())
pathlib.Path(out).write_text(h)
js=pathlib.Path(tempfile.mkdtemp())/'c.js';js.write_text(h[h.rindex('<script>')+8:h.rindex('</script>')])
subprocess.run(['node','--check',str(js)],check=True);print('OK',out)
