# -*- coding: utf-8 -*-
"""批量生成 27 首古诗的 2 分钟讲解音频（edge-tts 中文女声）。"""
import os, sys, subprocess, time

sys.path.insert(0, os.path.dirname(__file__))
from poem_stories_text import POEM_STORIES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO_DIR = os.path.join(ROOT, 'www', 'audio')
VOICE = 'zh-CN-XiaoxiaoNeural'
RATE = '-5%'   # 稍慢一点，适合儿童睡前听
ENV = {**os.environ,
       'HTTPS_PROXY': 'http://127.0.0.1:59253',
       'HTTP_PROXY': 'http://127.0.0.1:59253'}

os.makedirs(AUDIO_DIR, exist_ok=True)

ok, fail = [], []
for i, (pid, text) in enumerate(POEM_STORIES.items(), 1):
    out = os.path.join(AUDIO_DIR, 'poem-' + pid + '.mp3')
    tmp = out + '.tmp'
    print('[%d/%d] %s (%d字)' % (i, len(POEM_STORIES), pid, len(text)), flush=True)
    done = False
    for attempt in range(1, 4):
        try:
            r = subprocess.run(
                ['edge-tts', '--voice', VOICE, '--rate', RATE,
                 '--text', text, '--write-media', tmp],
                env=ENV, capture_output=True, text=True, timeout=90)
            if r.returncode == 0 and os.path.exists(tmp) and os.path.getsize(tmp) > 10000:
                os.replace(tmp, out)
                size = os.path.getsize(out)
                dur = size / 4000  # 24kHz 32kbps ≈ 4000 bytes/s
                print('    OK %dKB ~%.0f秒' % (size // 1024, dur), flush=True)
                ok.append(pid)
                done = True
                break
            else:
                print('    重试%d: rc=%d %s' % (attempt, r.returncode, r.stderr[:80]), flush=True)
        except Exception as e:
            print('    重试%d异常: %s' % (attempt, str(e)[:80]), flush=True)
        time.sleep(2)
    if not done:
        if os.path.exists(tmp):
            os.remove(tmp)
        fail.append(pid)

print('\n===完成===')
print('成功:', len(ok), '失败:', len(fail))
if fail:
    print('失败列表:', ', '.join(fail))
