"""python make_zip.py N "JUDUL" TOTAL_DETIK episodeN.html campuran.mp3 hasil.zip   (jalankan HANYA setelah user bilang acc)"""
import sys,zipfile,pathlib
n,judul,detik,html,mp3,dst=sys.argv[1:7]
R=pathlib.Path(__file__).resolve().parent.parent/'assets'/'render'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as z:
    for f in ['package.json','package-lock.json','render.mjs']: z.write(R/f,f)
    for f in ['RENDER.bat','RENDER.command','BACA-DULU.txt']:
        s=(R/f).read_bytes().decode().replace('{{EP}}',n).replace('{{JUDUL}}',judul.upper()).replace('{{DETIK}}',detik)
        i=zipfile.ZipInfo(f);i.external_attr=(0o100755 if f.endswith('.command') else 0o100644)<<16;i.compress_type=zipfile.ZIP_DEFLATED;z.writestr(i,s)
    z.write(html,f'episode{n}.html');z.write(mp3,'voiceover.mp3')
print('OK',dst)
