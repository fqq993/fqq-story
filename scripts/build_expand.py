# -*- coding: utf-8 -*-
"""合并新旧数据：80+120=200 个故事，27+23=50 首古诗。
- 故事 duration 按 text 长度估算（中文约 198 字/分钟，英文约 135 词/分钟）
- 古诗 audioDuration 按音频文件大小估算（32kbps ≈ 4000 字节/秒）
用法：python scripts/build_expand.py [--duration-from-audio]
"""
import json, os, sys, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from stories_new_zh_fables import FABLES
from stories_new_zh_idioms import IDIOMS
from stories_new_zh_myth_folk import MYTHS, FOLK
from stories_new_en_fables import FABLES_EN
from stories_new_en_idioms import IDIOMS_EN
from stories_new_en_myth_folk import MYTHS_EN, FOLK_EN
from poems_new_zh import POEMS_NEW, POEM_STORIES_NEW
from poems_new_en import POEMS_NEW_EN

ZH_STORY = {'寓言故事': FABLES, '成语故事': IDIOMS, '中国神话': MYTHS, '民间传说': FOLK}
EN_STORY = {'寓言故事': FABLES_EN, '成语故事': IDIOMS_EN, '中国神话': MYTHS_EN, '民间传说': FOLK_EN}


def zh_duration(text):
    n = len(re.sub(r'\s', '', text))
    mins = max(2, round(n / 198))
    return '约%d分钟' % mins


def en_duration(text):
    n = len(re.findall(r"[A-Za-z']+", text))
    mins = max(2, round(n / 135))
    return 'about %d min' % mins


def main(from_audio=False):
    # ---------- stories ----------
    with open(os.path.join(ROOT, 'www/stories/stories.json'), encoding='utf-8') as f:
        zh_old = json.load(f)['stories']
    with open(os.path.join(ROOT, 'www/stories/stories_en.json'), encoding='utf-8') as f:
        en_old = json.load(f)['stories']

    new_ids = set()
    for cat, items in ZH_STORY.items():
        for s in items:
            assert s['category'] == cat, s['id']
            new_ids.add(s['id'])
    # 幂等：剔除旧 JSON 中已存在的新条目（重跑安全）
    zh_old = [s for s in zh_old if s['id'] not in new_ids]
    en_old = [s for s in en_old if s['id'] not in new_ids]
    assert len(zh_old) == len(en_old), '中英旧故事数量不一致'

    audio_dir = os.path.join(ROOT, 'www', 'audio')
    zh_new, en_new = [], []
    for cat, items in ZH_STORY.items():
        for s in items:
            s = dict(s)
            zh_mp3 = os.path.join(audio_dir, '%s.mp3' % s['id'])
            if from_audio and os.path.exists(zh_mp3):
                mins = max(2, round(os.path.getsize(zh_mp3) / 4000 / 60))
                s['duration'] = '约%d分钟' % mins
            else:
                s['duration'] = zh_duration(s['text'])
            zh_new.append(s)
    for cat, items in EN_STORY.items():
        for s in items:
            s = dict(s)
            en_mp3 = os.path.join(audio_dir, 'en-%s.mp3' % s['id'])
            if from_audio and os.path.exists(en_mp3):
                mins = max(2, round(os.path.getsize(en_mp3) / 4000 / 60))
                s['duration'] = 'about %d min' % mins
            else:
                s['duration'] = en_duration(s['text'])
            en_new.append(s)

    # 中英一一对应校验
    zh_ids = [s['id'] for s in zh_new]
    en_ids = [s['id'] for s in en_new]
    assert zh_ids == en_ids, '中英故事 id 顺序不一致'

    zh_all = zh_old + zh_new
    en_all = en_old + en_new
    with open(os.path.join(ROOT, 'www/stories/stories.json'), 'w', encoding='utf-8') as f:
        json.dump({'stories': zh_all}, f, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, 'www/stories/stories_en.json'), 'w', encoding='utf-8') as f:
        json.dump({'stories': en_all}, f, ensure_ascii=False, indent=1)
    print('stories: %d zh / %d en' % (len(zh_all), len(en_all)))

    # ---------- poems ----------
    with open(os.path.join(ROOT, 'www/stories/poems.json'), encoding='utf-8') as f:
        poems_old = json.load(f)['poems']
    with open(os.path.join(ROOT, 'www/stories/poems_en.json'), encoding='utf-8') as f:
        poems_en_old = json.load(f)['poems']

    new_pid = {p['id'] for p in POEMS_NEW}
    # 幂等：剔除旧 JSON 中已存在的新条目（重跑安全）
    poems_old = [p for p in poems_old if p['id'] not in new_pid]
    poems_en_old = [p for p in poems_en_old if p['id'] not in new_pid]
    assert len(poems_old) == len(poems_en_old), '中英旧古诗数量不一致'
    poems_new_list, poems_en_new_list = [], []
    audio_dir = os.path.join(ROOT, 'www', 'audio')

    for p in POEMS_NEW:
        p = dict(p)
        pid = p['id']
        # 中文讲解音频时长
        story_text = POEM_STORIES_NEW[pid]
        zh_mp3 = os.path.join(audio_dir, 'poem-%s.mp3' % pid)
        en_mp3 = os.path.join(audio_dir, 'en-poem-%s.mp3' % pid)
        if from_audio and os.path.exists(zh_mp3):
            p['audioDuration'] = int(os.path.getsize(zh_mp3) / 4000)
        else:
            n = len(re.sub(r'\s', '', story_text))
            p['audioDuration'] = int(n / 198 * 60)
        poems_new_list.append(p)

        e = POEMS_NEW_EN[pid]
        pe = {
            'id': pid, 'title': e['title'], 'author': e['author'], 'dynasty': e['dynasty'],
            'grade': p['grade'], 'emoji': p['emoji'], 'color': p['color'],
            'lines': e['lines'], 'notes': e['notes'], 'translation': e['translation'],
            'analysis': e['analysis'],
        }
        if from_audio and os.path.exists(en_mp3):
            pe['audioDuration'] = int(os.path.getsize(en_mp3) / 4000)
        else:
            n = len(re.findall(r"[A-Za-z']+", e['story']))
            pe['audioDuration'] = int(n / 135 * 60)
        poems_en_new_list.append(pe)

    pid_new = [p['id'] for p in poems_new_list]
    assert pid_new == [p['id'] for p in poems_en_new_list], '中英古诗 id 顺序不一致'

    poems_all = poems_old + poems_new_list
    poems_en_all = poems_en_old + poems_en_new_list
    with open(os.path.join(ROOT, 'www/stories/poems.json'), 'w', encoding='utf-8') as f:
        json.dump({'poems': poems_all}, f, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, 'www/stories/poems_en.json'), 'w', encoding='utf-8') as f:
        json.dump({'poems': poems_en_all}, f, ensure_ascii=False, indent=1)
    print('poems: %d zh / %d en' % (len(poems_all), len(poems_en_all)))

    # 年级分布
    from collections import Counter
    print('年级分布:', dict(Counter(p['grade'] for p in poems_all)))
    print('分类分布:', dict(Counter(s['category'] for s in zh_all)))
    print('OK')


if __name__ == '__main__':
    main('--duration-from-audio' in sys.argv)
