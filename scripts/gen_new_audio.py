# -*- coding: utf-8 -*-
"""生成新增内容的音频：
- 120 个中文故事 {id}.mp3        (zh-CN-XiaoxiaoNeural, -5%)
- 120 个英文故事 en-{id}.mp3     (en-US-JennyNeural, -10%)
- 23  个中文古诗讲解 poem-{id}.mp3
- 23  个英文古诗讲解 en-poem-{id}.mp3
已有音频(按文件名+大小)自动跳过。多端口代理重试。
"""
import os, sys, json, time, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO = os.path.join(ROOT, 'www', 'audio')
STORIES = os.path.join(ROOT, 'www', 'stories')
PORTS = ['59253', '50102', '59247', '59249', '50100', '59044']

ZH_VOICE, ZH_RATE = 'zh-CN-XiaoxiaoNeural', '-5%'
EN_VOICE, EN_RATE = 'en-US-JennyNeural', '-10%'

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poems_new_zh import POEM_STORIES_NEW
from poems_new_en import POEMS_NEW_EN


def tts(text, out, voice, rate):
    for port in PORTS:
        env = dict(os.environ)
        env['HTTPS_PROXY'] = 'http://127.0.0.1:' + port
        env['HTTP_PROXY'] = 'http://127.0.0.1:' + port
        try:
            r = subprocess.run(['edge-tts', '--voice', voice, '--rate', rate,
                                '--text', text, '--write-media', out],
                               env=env, capture_output=True, timeout=120)
            if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 2000:
                return True
        except Exception:
            pass
        time.sleep(1)
    return False


def need(out):
    return not (os.path.exists(out) and os.path.getsize(out) > 10000)


def batch(label, jobs, voice, rate):
    """jobs: [(out_path, text), ...] 只生成缺失的"""
    todo = [(o, t) for o, t in jobs if need(o)]
    print('== %s: 共 %d, 待生成 %d ==' % (label, len(jobs), len(todo)), flush=True)
    ok, fail = [], []
    for i, (out, text) in enumerate(todo, 1):
        tag = os.path.basename(out)
        if tts(text, out, voice, rate):
            ok.append(tag)
            if i % 10 == 0 or i == len(todo):
                print('  [%d/%d] ok=%d fail=%d' % (i, len(todo), len(ok), len(fail)), flush=True)
        else:
            fail.append(tag)
            print('  FAIL %s' % tag, flush=True)
    print('== %s 完成: 成功 %d, 失败 %d ==' % (label, len(ok), len(fail)), flush=True)
    if fail:
        print('  失败:', ', '.join(fail), flush=True)
    return fail


def main():
    with open(os.path.join(STORIES, 'stories.json'), encoding='utf-8') as f:
        zh = json.load(f)['stories']
    with open(os.path.join(STORIES, 'stories_en.json'), encoding='utf-8') as f:
        en = json.load(f)['stories']

    fails = []
    fails += batch('中文故事', [(os.path.join(AUDIO, s['id'] + '.mp3'), s['text']) for s in zh],
                   ZH_VOICE, ZH_RATE)
    fails += batch('英文故事', [(os.path.join(AUDIO, 'en-' + s['id'] + '.mp3'), s['text']) for s in en],
                   EN_VOICE, EN_RATE)
    fails += batch('中文古诗讲解',
                   [(os.path.join(AUDIO, 'poem-%s.mp3' % pid), text) for pid, text in POEM_STORIES_NEW.items()],
                   ZH_VOICE, ZH_RATE)
    fails += batch('英文古诗讲解',
                   [(os.path.join(AUDIO, 'en-poem-%s.mp3' % pid), POEMS_NEW_EN[pid]['story'])
                    for pid in POEMS_NEW_EN],
                   EN_VOICE, EN_RATE)

    print('\n=== 全部完成 ===')
    total = len([f for f in os.listdir(AUDIO) if f.endswith('.mp3')])
    print('音频总数: %d' % total)
    if fails:
        print('失败 %d 个，可重跑本脚本续传' % len(fails))
        sys.exit(1)


if __name__ == '__main__':
    main()
