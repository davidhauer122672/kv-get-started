"""Render a 9:16 GTA 6 Moments clip from official Rockstar motion footage (GTAVI_Videos.zip character clips).
Usage: render_motion.py spec.json out.mp4
spec: {"hook": "...", "motion": true, "sec": 1.7, "shots": [["Raul_Bautista_Video_Clip.mp4", "label", 0.5], ...]}
Third value = horizontal center of the 9:16 crop (0-1). Short clips play forward then back (ping-pong) to fill "sec".
Silent audio track (the campaign sound is added in TikTok Studio). No AI label (real game media).
"""
import json, sys, subprocess, os, importlib.util
spec = json.load(open(sys.argv[1])); out = sys.argv[2]
D = os.path.dirname(os.path.abspath(__file__)); VD = os.path.join(D, 'vids'); TMP = os.path.join(D, 'tmp'); os.makedirs(TMP, exist_ok=True)
W, H = 1080, 1920
# reuse wrap()/overlay() from render.py (definitions only, not its main loop)
_r = open(os.path.join(D, 'render.py')).read()
_r = _r[_r.index('W, H = 1080, 1920'):_r.index("sec = spec.get")]
ns = {'os': os}; exec('from PIL import Image, ImageDraw, ImageFont\n' + _r, ns)
sec = spec.get('sec', 1.7); parts = []
for i, (fn, label, xc) in enumerate(spec['shots']):
    ov = os.path.join(TMP, f'mov{i}.png'); ns['overlay'](spec['hook'], label, ov)
    p = os.path.join(VD, fn)
    w, h = map(int, subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p]).decode().strip().split(','))
    cw = int(h * 9 / 16) // 2 * 2; cx = int(min(max(xc * w - cw / 2, 0), w - cw))
    seg = os.path.join(TMP, f'mseg{i}.mp4')
    fc = (f"[0]crop={cw}:{h}:{cx}:0,scale={W}:{H},fps=30,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1,"
          f"trim=duration={sec},setpts=PTS-STARTPTS,format=yuv420p[v];[v][1]overlay=0:0")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-i', ov, '-filter_complex', fc, '-an',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '29', '-pix_fmt', 'yuv420p', seg], check=True)
    parts.append(seg)
lst = os.path.join(TMP, 'mlist.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
    '-c:v', 'copy', '-c:a', 'aac', '-shortest', '-movflags', '+faststart', out], check=True)
print(out)
