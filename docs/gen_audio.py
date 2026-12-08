#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 stories.json 中的故事文本合成为中文睡前故事音频。
音色: zh-CN-XiaoxiaoNeural (晓晓, 温柔女声)
语速: -12% (放慢, 适合睡前)
"""
import asyncio
import json
import os
import re
import edge_tts

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORY_JSON = os.path.join(BASE, "www", "stories", "stories.json")
AUDIO_DIR = os.path.join(BASE, "www", "audio")

VOICE = "zh-CN-XiaoxiaoNeural"
RATE = "-12%"
VOLUME = "+0%"


async def synth_one(story, skip_existing=True):
    out = os.path.join(AUDIO_DIR, story["id"] + ".mp3")
    if skip_existing and os.path.exists(out) and os.path.getsize(out) > 10000:
        print(f"跳过(已存在): {story['title']}")
        return
    # 去掉换行, 用句号自然停顿; TTS 引擎自动处理标点
    text = re.sub(r"\s*\n+\s*", "", story["text"])
    print(f"生成: {story['title']} -> {os.path.basename(out)}")
    communicate = edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME)
    await communicate.save(out)
    size = os.path.getsize(out) / 1024
    print(f"  完成 ({size:.0f} KB)")


async def main():
    os.makedirs(AUDIO_DIR, exist_ok=True)
    with open(STORY_JSON, encoding="utf-8") as f:
        data = json.load(f)
    for story in data["stories"]:
        await synth_one(story)
    print("\n全部音频生成完毕!")


if __name__ == "__main__":
    asyncio.run(main())
