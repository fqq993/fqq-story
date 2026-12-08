#!/usr/bin/env python3
"""批量生成英文音频：80 个故事 + 27 首古诗讲解。
音色 en-US-JennyNeural，语速 -10%（适合儿童），代理多端口重试。"""
import os, sys, json, time, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO = os.path.join(ROOT, 'www', 'audio')
VOICE = 'en-US-JennyNeural'
RATE = '-10%'
PORTS = ['59253', '50102', '59247', '59249', '50100', '59044']


def tts(text, outpath):
    """用 edge-tts 生成，多端口重试。返回是否成功。"""
    for port in PORTS:
        env = dict(os.environ)
        env['HTTPS_PROXY'] = 'http://127.0.0.1:' + port
        env['HTTP_PROXY'] = 'http://127.0.0.1:' + port
        try:
            r = subprocess.run(
                ['edge-tts', '--voice', VOICE, '--rate', RATE,
                 '--text', text, '--write-media', outpath],
                env=env, capture_output=True, timeout=90)
            if r.returncode == 0 and os.path.exists(outpath) and os.path.getsize(outpath) > 2000:
                return True
        except Exception:
            pass
    return False


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stories'
    if mode == 'stories':
        data = json.load(open(os.path.join(ROOT, 'www', 'stories', 'stories_en.json'), encoding='utf-8'))['stories']
        tasks = [(x['id'], x['text']) for x in data]
        prefix = 'en-'
    elif mode == 'poems':
        # 英文古诗讲解文案
        from poem_stories_en import POEM_STORIES_EN
        data = json.load(open(os.path.join(ROOT, 'www', 'stories', 'poems_en.json'), encoding='utf-8'))['poems']
        tasks = [(x['id'], POEM_STORIES_EN[x['id']]) for x in data]
        prefix = 'en-poem-'
    else:
        print('未知模式:', mode); sys.exit(1)

    ok = 0
    fail = []
    total = len(tasks)
    for i, (pid, text) in enumerate(tasks, 1):
        out = os.path.join(AUDIO, prefix + pid + '.mp3')
        if os.path.exists(out) and os.path.getsize(out) > 2000:
            print('[%d/%d] 跳过已存在 %s' % (i, total, pid), flush=True)
            ok += 1
            continue
        if tts(text, out):
            size = os.path.getsize(out)
            sec = round(size / 4000)
            print('[%d/%d] OK %s (%.0f KB, ~%ds)' % (i, total, pid, size / 1024, sec), flush=True)
            ok += 1
        else:
            print('[%d/%d] 失败 %s' % (i, total, pid), flush=True)
            fail.append(pid)
    print('\n完成: %d/%d, 失败: %s' % (ok, total, fail if fail else '无'), flush=True)


if __name__ == '__main__':
    main()
