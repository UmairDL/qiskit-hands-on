"""Render the explainer animations to MP4 and GIF.

Usage:
    pip install cairocffi numpy opencv-python
    python render_animations.py          # needs ffmpeg on PATH
"""
import subprocess, os
import anim

FPS = 25
NAMES = {'A': '01_qubits_and_entanglement', 'B': '02_simulator_vs_real_hardware', 'C': '03_what_the_results_mean'}
os.makedirs('videos', exist_ok=True); os.makedirs('gifs', exist_ok=True)

for key, name in NAMES.items():
    dur = anim.INSERTS[key][0]
    mp4 = f'videos/{name}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                          '-pix_fmt', 'yuv420p', '-movflags', '+faststart', mp4], stdin=subprocess.PIPE)
    for i in range(round(dur * FPS)):
        p.stdin.write(anim.render(key, i / FPS).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-vf',
                    'fps=12,scale=800:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer:bayer_scale=4',
                    f'gifs/{name}.gif'], check=True)
    print('done', name)
