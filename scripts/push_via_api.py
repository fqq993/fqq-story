#!/usr/bin/env python3
"""
当 github.com 域名不通、但 api.github.com 可直连时，
用 GitHub Git Data API 把本地 HEAD 提交推送到远端，保持 commit SHA 一致。
用法: GH_TOKEN=xxx python scripts/push_via_api.py
"""
import os, sys, json, base64, subprocess, urllib.request, urllib.error

OWNER = 'fqq993'
REPO = 'fqq-story'
BRANCH = 'main'
API = 'https://api.github.com'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TOKEN = os.environ.get('GH_TOKEN')
if not TOKEN:
    # 没有环境变量时，从 git 凭据管理器读取（避免命令行里出现 token）
    try:
        cred = subprocess.run(
            ['git', 'credential', 'fill'],
            input='protocol=https\nhost=github.com\n\n',
            capture_output=True, text=True, timeout=30).stdout
        for line in cred.splitlines():
            if line.startswith('password='):
                TOKEN = line.split('=', 1)[1]
                break
    except Exception as e:
        print('读取 git 凭据失败:', e)
if not TOKEN:
    print('缺少 GH_TOKEN，且无法从 git 凭据管理器读取'); sys.exit(1)
print('凭据已就绪，长度 %d' % len(TOKEN))

HEADERS = {
    'Authorization': 'Bearer ' + TOKEN,
    'Accept': 'application/vnd.github+json',
    'X-GitHub-Api-Version': '2022-11-28',
    'User-Agent': 'story-app-sync',
}


def api(method, path, payload=None, retries=5):
    """调用 GitHub API，带重试"""
    url = API + path
    data = json.dumps(payload).encode('utf-8') if payload is not None else None
    if data is not None:
        HEADERS['Content-Type'] = 'application/json'
    req = urllib.request.Request(url, data=data, headers=HEADERS, method=method)
    last = None
    for i in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return json.loads(resp.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            body = e.read().decode('utf-8', 'ignore')
            last = '%s %s -> HTTP %s: %s' % (method, path, e.code, body[:200])
            if e.code in (429, 500, 502, 503, 504):
                import time
                time.sleep(2 * (i + 1))
                continue
            raise RuntimeError(last)
        except Exception as e:
            last = '%s %s -> %s' % (method, path, e)
            import time
            time.sleep(2 * (i + 1))
    raise RuntimeError(last)


def git(*args):
    # core.quotepath=false 防止中文路径被转义成 "\344\270\212..." 导致误判为删除
    return subprocess.check_output(
        ['git', '-c', 'core.quotepath=false'] + list(args), cwd=ROOT).decode('utf-8').strip()


def main():
    # 1. 读取本地 HEAD 提交信息
    head_sha = git('rev-parse', 'HEAD')
    parent_sha = git('rev-parse', 'HEAD^')
    tree_sha = git('rev-parse', 'HEAD^{tree}')
    author_line = git('show', '-s', '--format=%an <%ae> %at', 'HEAD')
    committer_line = git('show', '-s', '--format=%cn <%ce> %ct', 'HEAD')
    message = git('show', '-s', '--format=%B', 'HEAD').strip()

    print('本地 HEAD: %s' % head_sha)
    print('父提交:   %s' % parent_sha)

    # 2. 确认远端 main 是父提交，或本脚本上次生成的修正提交（允许重推修正）
    ref = api('GET', '/repos/%s/%s/git/ref/heads/%s' % (OWNER, REPO, BRANCH))
    remote_sha = ref['object']['sha']
    allow_redo = os.environ.get('ALLOW_REDO') == '1'
    if remote_sha != parent_sha and not allow_redo:
        print('远端 main (%s) 与本地父提交 (%s) 不一致，为避免覆盖他人提交而中止。' % (remote_sha, parent_sha))
        print('如确认是上次本脚本生成的提交，可加 ALLOW_REDO=1 重试。')
        sys.exit(2)
    if remote_sha != parent_sha:
        print('修正模式: 远端 main 为 %s，将重建并覆盖' % remote_sha)
    else:
        print('远端 main 与父提交一致，可安全推送')

    # 3. 获取两个提交间的所有改动文件
    changed = git('diff', '--name-only', parent_sha, head_sha).splitlines()
    print('改动文件数: %d' % len(changed))

    # 4. 逐个上传为 blob
    entries = []
    total = len(changed)
    for idx, path in enumerate(changed, 1):
        # 直接从 git 对象库读取 blob（避免工作区换行符/编码差异）
        try:
            content = subprocess.check_output(
                ['git', 'cat-file', 'blob', head_sha + ':' + path], cwd=ROOT)
        except subprocess.CalledProcessError:
            # 文件被删除
            entries.append({'path': path, 'mode': '100644', 'type': 'blob', 'sha': None})
            print('[%d/%d] 删除 %s' % (idx, total, path))
            continue
        blob = api('POST', '/repos/%s/%s/git/blobs' % (OWNER, REPO), {
            'content': base64.b64encode(content).decode('ascii'),
            'encoding': 'base64',
        })
        entries.append({'path': path, 'mode': '100644', 'type': 'blob', 'sha': blob['sha']})
        print('[%d/%d] %s (%.0f KB)' % (idx, total, path, len(content) / 1024))

    # 5. 用父提交的 tree 作为 base，构造新 tree
    parent_commit = api('GET', '/repos/%s/%s/git/commits/%s' % (OWNER, REPO, parent_sha))
    base_tree = parent_commit['tree']['sha']
    clean_entries = [e for e in entries if e['sha']]
    tree = api('POST', '/repos/%s/%s/git/trees' % (OWNER, REPO), {
        'base_tree': base_tree,
        'tree': clean_entries,
    })
    print('新 tree: %s (本地: %s) %s' % (tree['sha'], tree_sha, '✓一致' if tree['sha'] == tree_sha else '⚠不一致'))

    # 6. 解析作者/提交者信息 (名称/邮箱/时间戳) - 分别使用，保持SHA一致
    import re
    ma = re.match(r'(.*) <(.*)> (\d+)', author_line)
    mc = re.match(r'(.*) <(.*)> (\d+)', committer_line)
    from datetime import datetime, timezone, timedelta
    tz = timezone(timedelta(hours=8))
    def iso(ts):
        return datetime.fromtimestamp(int(ts), tz).isoformat()
    commit = api('POST', '/repos/%s/%s/git/commits' % (OWNER, REPO), {
        'message': message,
        'tree': tree['sha'],
        'parents': [parent_sha],
        'author': {'name': ma.group(1), 'email': ma.group(2), 'date': iso(ma.group(3))},
        'committer': {'name': mc.group(1), 'email': mc.group(2), 'date': iso(mc.group(3))},
    })
    print('新 commit: %s (本地: %s) %s' % (commit['sha'], head_sha, '✓完全一致' if commit['sha'] == head_sha else '⚠不一致'))

    # 7. 更新分支引用
    api('PATCH', '/repos/%s/%s/git/refs/heads/%s' % (OWNER, REPO, BRANCH), {'sha': commit['sha']})
    print('>>> main 已更新到 %s' % commit['sha'])

    if commit['sha'] != head_sha:
        print('注意: 远端 commit SHA 与本地不同，需要本地 rebase 对齐')
        sys.exit(3)
    print('>>> 推送完成，本地与远端 SHA 完全一致')


if __name__ == '__main__':
    main()
