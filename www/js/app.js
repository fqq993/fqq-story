/* ============ 心心的睡前故事书 App 逻辑 ============ */

// ---------- 状态 ----------
const State = {
  stories: [],
  currentIndex: 0,
  isPlaying: false,
  sleepMinutes: 0,        // 定时分钟数; 0=关闭; -1=播完当前
  sleepTimer: null,
  sleepRemaining: 0,      // 剩余秒数
  speed: 1.0,
  loopMode: 0,            // 0=列表循环; 1=单曲循环
  filteredCat: '全部',
  poems: [],              // 古诗词数据
  currentPoemIdx: -1,     // 当前查看的古诗
  filteredGrade: 0,       // 0=全部年级
  mode: 'story',          // story | poem
  currentType: 'story',   // 当前播放类型: story | poem
  currentList: [],        // 当前播放列表(故事或古诗的过滤结果)
  currentPos: 0           // 当前项在 currentList 中的位置
};

// ---------- DOM ----------
const $ = (id) => document.getElementById(id);
const audio = $('audio');

// ---------- 初始化 ----------
async function init() {
  createStars();
  await loadStories();
  await loadPoems();
  renderStoryList();
  renderPoemList();
  setFeatured(0);
  setupAudioEvents();
  setupControls();
  setupMediaSession();
  // 支持 #player 锚点直接打开播放器(便于调试/深链接)
  if (location.hash === '#player') openPlayerSheet();
}

function createStars() {
  const container = $('stars');
  for (let i = 0; i < 40; i++) {
    const s = document.createElement('div');
    s.className = 'star';
    const size = Math.random() * 2 + 1;
    s.style.width = size + 'px';
    s.style.height = size + 'px';
    s.style.left = Math.random() * 100 + '%';
    s.style.top = Math.random() * 100 + '%';
    s.style.animationDelay = (Math.random() * 3) + 's';
    s.style.animationDuration = (2 + Math.random() * 3) + 's';
    container.appendChild(s);
  }
}

async function loadStories() {
  const resp = await fetch('stories/stories.json');
  const data = await resp.json();
  State.stories = data.stories;
  $('storyCount').textContent = State.stories.length + ' 个故事';
}

async function loadPoems() {
  const resp = await fetch('stories/poems.json');
  const data = await resp.json();
  State.poems = data.poems;
  $('poemCount').textContent = State.poems.length + ' 首古诗';
}

// ---------- 渲染列表 ----------
function renderStoryList() {
  const list = $('storyList');
  list.innerHTML = '';
  const filtered = State.filteredCat === '全部'
    ? State.stories
    : State.stories.filter(s => s.category === State.filteredCat);

  filtered.forEach(story => {
    const idx = State.stories.indexOf(story);
    const card = document.createElement('div');
    card.className = 'story-card' + (idx === State.currentIndex ? ' playing' : '');
    card.dataset.idx = idx;
    const playingHint = (idx === State.currentIndex && State.isPlaying)
      ? '<div class="playing-bars"><i></i><i></i><i></i></div>'
      : '<div class="story-play"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></div>';
    card.innerHTML = `
      <div class="story-cover" style="background:linear-gradient(135deg, ${story.color}, ${shadeColor(story.color,-25)})">${story.emoji}</div>
      <div class="story-meta">
        <h4>${story.title}</h4>
        <p>${story.category} · ${story.duration}</p>
      </div>
      ${playingHint}
    `;
    card.addEventListener('click', () => playStory(idx, true));
    list.appendChild(card);
  });
}

function shadeColor(hex, percent) {
  const num = parseInt(hex.replace('#',''), 16);
  const amt = Math.round(2.55 * percent);
  const R = Math.max(0, Math.min(255, (num >> 16) + amt));
  const G = Math.max(0, Math.min(255, (num >> 8 & 0x00FF) + amt));
  const B = Math.max(0, Math.min(255, (num & 0x0000FF) + amt));
  return '#' + (0x1000000 + R*0x10000 + G*0x100 + B).toString(16).slice(1);
}

function setFeatured(idx) {
  const s = State.stories[idx];
  if (!s) return;
  $('featuredTitle').textContent = s.title;
  $('featuredDesc').textContent = s.text.replace(/\s/g,'').slice(0, 24) + '……';
  $('featuredEmoji').textContent = s.emoji;
  $('featured').style.background = `linear-gradient(135deg, ${shadeColor(s.color,10)}, ${shadeColor(s.color,-15)})`;
}

// ---------- 播放控制(统一引擎: 故事 + 古诗讲解) ----------
// 取当前类型对应的播放列表
function getPlayList(type) {
  if (type === 'poem') {
    return State.filteredGrade === 0
      ? State.poems
      : State.poems.filter(p => p.grade === State.filteredGrade);
  }
  return State.filteredCat === '全部'
    ? State.stories
    : State.stories.filter(s => s.category === State.filteredCat);
}

// 统一播放入口: type='story'|'poem', pos 为该类型列表中的位置
function playAt(type, pos, openPlayer = false) {
  const list = getPlayList(type);
  if (!list.length) return;
  pos = (pos + list.length) % list.length;
  State.currentType = type;
  State.currentList = list;
  State.currentPos = pos;
  const item = list[pos];
  if (type === 'poem') State.currentPoemIdx = State.poems.indexOf(item);

  audio.src = type === 'poem'
    ? 'audio/poem-' + item.id + '.mp3'
    : 'audio/' + item.id + '.mp3';
  audio.playbackRate = State.speed;
  audio.play().then(() => {
    State.isPlaying = true;
    updatePlayerUI();
    renderStoryList();
    renderPoemList();
    $('miniPlayer').classList.add('show');
    if (openPlayer) openPlayerSheet();
    startSleepTimer();
  }).catch(e => console.log('播放失败', e));
}

// 兼容旧调用: 播放故事
function playStory(idx, openPlayer = false) {
  // idx 是 State.stories 中的绝对索引, 换算到当前过滤列表中的位置
  const list = getPlayList('story');
  const item = State.stories[idx];
  const pos = list.indexOf(item);
  playAt('story', pos < 0 ? 0 : pos, openPlayer);
}

function togglePlay() {
  if (!audio.src) {
    playAt(State.currentType, State.currentPos);
    return;
  }
  if (State.isPlaying) {
    audio.pause();
    State.isPlaying = false;
  } else {
    audio.play().then(() => {
      State.isPlaying = true;
      startSleepTimer();
    });
  }
  updatePlayerUI();
  renderStoryList();
  renderPoemList();
}

function nextStory() {
  playAt(State.currentType, State.currentPos + 1);
}
function prevStory() {
  playAt(State.currentType, State.currentPos - 1);
}
function seek(seconds) {
  audio.currentTime = Math.max(0, Math.min(audio.duration || 0, audio.currentTime + seconds));
}

// ---------- 播放器界面 ----------
function openPlayerSheet() {
  $('playerSheet').classList.add('open');
  updatePlayerUI();
}
function closePlayerSheet() {
  $('playerSheet').classList.remove('open');
}

function updatePlayerUI() {
  const item = State.currentList[State.currentPos];
  if (!item) return;
  const isPoem = State.currentType === 'poem';
  const meta = isPoem
    ? `${item.grade}年级必背 · ${item.author} · 故事讲解`
    : `${item.category} · ${item.duration}`;
  // 全屏播放器
  $('playerCover').textContent = item.emoji;
  $('playerCover').style.background = `linear-gradient(145deg, ${item.color}, ${shadeColor(item.color,-25)})`;
  $('playerTitle').textContent = item.title;
  $('playerCat').textContent = meta;
  // 迷你播放条
  $('miniCover').textContent = item.emoji;
  $('miniTitle').textContent = item.title;
  $('miniSub').textContent = State.isPlaying ? (isPoem ? '正在讲解' : '正在播放') : '已暂停';
  // 播放按钮图标
  const playIcon = State.isPlaying
    ? '<svg viewBox="0 0 24 24"><path d="M6 5h4v14H6zm8 0h4v14h-4z"/></svg>'
    : '<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>';
  $('mainPlayBtn').innerHTML = playIcon;
  $('miniPlayBtn').innerHTML = playIcon;
  // 锁屏播放信息
  if ('mediaSession' in navigator && 'MediaMetadata' in window) {
    navigator.mediaSession.metadata = new MediaMetadata({
      title: item.title,
      artist: isPoem ? (item.author + ' · 古诗讲解') : '心心的睡前故事书',
      album: isPoem ? '古诗词' : (item.category || '睡前故事')
    });
  }
}

function updateProgress() {
  if (!audio.duration) return;
  const pct = (audio.currentTime / audio.duration) * 100;
  $('progressFill').style.width = pct + '%';
  $('progressDot').style.left = pct + '%';
  $('currentTime').textContent = fmtTime(audio.currentTime);
  $('totalTime').textContent = fmtTime(audio.duration);
}

function fmtTime(sec) {
  if (isNaN(sec)) return '0:00';
  const m = Math.floor(sec / 60);
  const s = Math.floor(sec % 60);
  return m + ':' + (s < 10 ? '0' : '') + s;
}

// ---------- 音频事件 ----------
function setupAudioEvents() {
  audio.addEventListener('timeupdate', updateProgress);
  audio.addEventListener('loadedmetadata', updateProgress);
  audio.addEventListener('ended', () => {
    if (State.sleepMinutes === -1) {
      // 播完当前, 停止
      State.isPlaying = false;
      updatePlayerUI();
      renderStoryList();
      renderPoemList();
      updateSpeakBtn();
      setSleep(0);
    } else if (State.loopMode === 1) {
      // 单曲循环: 从头再播当前故事
      audio.currentTime = 0;
      audio.play().then(() => {
        State.isPlaying = true;
        updatePlayerUI();
        startSleepTimer();
      }).catch(e => console.log('循环播放失败', e));
    } else {
      nextStory();
    }
  });
}

// ---------- 定时关闭 ----------
function startSleepTimer() {
  clearSleepTimer();
  if (State.sleepMinutes <= 0) return; // 0=不开启, -1=播完当前(由ended处理)
  if (State.sleepMinutes === -1) return;
  State.sleepRemaining = State.sleepMinutes * 60;
  State.sleepTimer = setInterval(() => {
    State.sleepRemaining--;
    if (State.sleepRemaining <= 0) {
      audio.pause();
      State.isPlaying = false;
      updatePlayerUI();
      renderStoryList();
      setSleep(0);
      clearSleepTimer();
    }
  }, 1000);
}
function clearSleepTimer() {
  if (State.sleepTimer) { clearInterval(State.sleepTimer); State.sleepTimer = null; }
}
function setSleep(minutes) {
  State.sleepMinutes = minutes;
  const labels = { 0:'定时关闭', '-1':'播完当前', 10:'10分钟', 15:'15分钟', 20:'20分钟', 30:'30分钟', 45:'45分钟', 60:'60分钟' };
  const label = labels[minutes] || '定时关闭';
  $('sleepLabel').textContent = minutes === 0 ? '定时关闭' : label;
  $('sleepBtn').classList.toggle('active', minutes !== 0);
  $('sleepBtnTop').style.opacity = minutes !== 0 ? '1' : '0.7';
  // 更新弹出层选中
  document.querySelectorAll('#sleepOptions .option').forEach(o => {
    o.classList.toggle('active', Number(o.dataset.min) === minutes);
  });
  if (State.isPlaying) startSleepTimer();
}

// ---------- 循环模式 ----------
function cycleLoop() {
  State.loopMode = State.loopMode === 0 ? 1 : 0;
  const single = State.loopMode === 1;
  $('loopLabel').textContent = single ? '单曲循环' : '列表循环';
  $('loopBtn').classList.toggle('active', single);
  $('loopBtn').title = single ? '当前故事播完会重复播放' : '播完自动播放下一个故事';
}

// ---------- 倍速 ----------
function cycleSpeed() {
  const speeds = [1.0, 0.75, 1.25, 1.5];
  let i = speeds.indexOf(State.speed);
  State.speed = speeds[(i + 1) % speeds.length];
  audio.playbackRate = State.speed;
  $('speedLabel').textContent = State.speed === 1.0 ? '正常' : State.speed + 'x';
  $('speedBtn').classList.toggle('active', State.speed !== 1.0);
}

// ---------- 古诗词模块 ----------
function switchMode(mode) {
  State.mode = mode;
  document.querySelectorAll('#modeSwitch .mode-btn').forEach(b => {
    b.classList.toggle('active', b.dataset.mode === mode);
  });
  $('storyView').classList.toggle('hidden', mode !== 'story');
  $('poemView').classList.toggle('hidden', mode !== 'poem');
}

function renderPoemList() {
  const list = $('poemList');
  list.innerHTML = '';
  const filtered = State.filteredGrade === 0
    ? State.poems
    : State.poems.filter(p => p.grade === State.filteredGrade);
  filtered.forEach((p, pos) => {
    const idx = State.poems.indexOf(p);
    const isCurrent = State.currentType === 'poem' && State.currentPos === pos;
    const card = document.createElement('div');
    card.className = 'poem-card' + (isCurrent && State.isPlaying ? ' playing' : '');
    card.innerHTML = `
      <div class="poem-cover" style="background:linear-gradient(135deg, ${p.color}, ${shadeColor(p.color,-25)})">${p.emoji}</div>
      <div class="poem-card-meta" data-act="play">
        <h4>${p.title}<span class="grade-dot">${p.grade}年级</span></h4>
        <p>${p.dynasty} · ${p.author} · 约${p.audioDuration ? Math.round(p.audioDuration/60) : 2}分钟讲解</p>
      </div>
      <button class="poem-detail-btn" data-act="detail" aria-label="查看解析">解析</button>
      <span class="poem-card-play">${(isCurrent && State.isPlaying)
        ? '<div class="playing-bars"><i></i><i></i><i></i></div>'
        : '<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>'}</span>
    `;
    // 点主体: 播放讲解(像故事一样)
    card.querySelector('[data-act="play"]').addEventListener('click', (e) => {
      e.stopPropagation();
      if (isCurrent && State.isPlaying) {
        // 当前正在播, 打开全屏播放器
        openPlayerSheet();
      } else {
        playAt('poem', pos, true);
      }
    });
    // 点"解析": 打开详情看原文/注释/译文/赏析
    card.querySelector('[data-act="detail"]').addEventListener('click', (e) => {
      e.stopPropagation();
      openPoemSheet(idx);
    });
    list.appendChild(card);
  });
}

function openPoemSheet(idx) {
  const p = State.poems[idx];
  if (!p) return;
  State.currentPoemIdx = idx;
  $('poemTitle').textContent = p.title;
  $('poemAuthor').textContent = p.dynasty + ' · ' + p.author;
  $('poemGrade').textContent = p.grade + '年级必背';
  $('poemVerses').innerHTML = p.lines.map(l => '<div class="poem-verse">' + l + '</div>').join('');
  $('poemNotes').innerHTML = p.notes.map(n =>
    '<div class="poem-note"><span class="poem-note-word">' + n.word +
    '</span><span class="poem-note-meaning">' + n.meaning + '</span></div>'
  ).join('');
  $('poemTranslation').textContent = p.translation;
  $('poemAnalysis').textContent = p.analysis;
  $('poemScroll').scrollTop = 0;
  updateSpeakBtn();
  $('poemSheet').classList.add('open');
}

function closePoemSheet() {
  $('poemSheet').classList.remove('open');
}

// 根据当前播放状态更新古诗详情里的"听讲解"按钮
function updateSpeakBtn() {
  const isThisPoem = State.currentType === 'poem'
    && State.currentList[State.currentPos]
    && State.currentList[State.currentPos].id === State.poems[State.currentPoemIdx].id;
  const playing = isThisPoem && State.isPlaying;
  $('poemSpeak').classList.toggle('speaking', playing);
  $('poemSpeakLabel').textContent = playing ? '暂停讲解' : '听故事讲解';
  const cur = State.poems[State.currentPoemIdx];
  const durHint = cur && cur.audioDuration
    ? '约 ' + Math.round(cur.audioDuration / 60) + ' 分钟，把这首诗讲成小故事'
    : '约 2 分钟，把这首诗讲成小故事';
  $('poemSpeakHint').textContent = isThisPoem
    ? (playing ? '正在播放，可在下方播放器控制' : '已暂停')
    : durHint;
}

// 播放/暂停当前古诗讲解
function togglePoemSpeak() {
  const p = State.poems[State.currentPoemIdx];
  if (!p) return;
  const isThisPoem = State.currentType === 'poem'
    && State.currentList[State.currentPos]
    && State.currentList[State.currentPos].id === p.id;
  if (isThisPoem) {
    // 同一首诗: 切换播放/暂停
    togglePlay();
    updateSpeakBtn();
    return;
  }
  // 播放这首诗(在当前年级过滤列表中的位置)
  const list = getPlayList('poem');
  const pos = list.indexOf(p);
  playAt('poem', pos < 0 ? 0 : pos, true);
  closePoemSheet();
}

// ---------- 控件绑定 ----------
function setupControls() {
  // 分类标签
  document.querySelectorAll('#tabs .tab').forEach(tab => {
    tab.addEventListener('click', () => {
      document.querySelectorAll('#tabs .tab').forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
      State.filteredCat = tab.dataset.cat;
      renderStoryList();
    });
  });

  // 故事/古诗模式切换
  document.querySelectorAll('#modeSwitch .mode-btn').forEach(btn => {
    btn.addEventListener('click', () => switchMode(btn.dataset.mode));
  });
  // 古诗年级筛选
  document.querySelectorAll('#poemTabs .tab').forEach(tab => {
    tab.addEventListener('click', () => {
      document.querySelectorAll('#poemTabs .tab').forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
      State.filteredGrade = Number(tab.dataset.grade);
      renderPoemList();
    });
  });
  $('poemClose').addEventListener('click', closePoemSheet);
  $('poemBackdrop').addEventListener('click', closePoemSheet);
  $('poemSpeak').addEventListener('click', togglePoemSpeak);

  $('featuredPlay').addEventListener('click', () => playStory(0, true));
  $('miniPlayBtn').addEventListener('click', (e) => { e.stopPropagation(); togglePlay(); });
  $('miniPlayer').addEventListener('click', openPlayerSheet);
  $('mainPlayBtn').addEventListener('click', togglePlay);
  $('prevBtn').addEventListener('click', prevStory);
  $('nextBtn').addEventListener('click', nextStory);
  $('rewindBtn').addEventListener('click', () => seek(-15));
  $('forwardBtn').addEventListener('click', () => seek(15));
  $('playerClose').addEventListener('click', closePlayerSheet);
  $('sleepBtnTop').addEventListener('click', openSleepSheet);
  $('sleepBtn').addEventListener('click', openSleepSheet);
  $('speedBtn').addEventListener('click', cycleSpeed);
  $('loopBtn').addEventListener('click', cycleLoop);

  // 进度条拖动
  const bar = $('progressBar');
  bar.addEventListener('click', (e) => {
    if (!audio.duration) return;
    const rect = bar.getBoundingClientRect();
    const pct = (e.clientX - rect.left) / rect.width;
    audio.currentTime = pct * audio.duration;
  });

  // 定时弹出层
  $('sleepSheetClose').addEventListener('click', closeSleepSheet);
  $('sleepSheet').addEventListener('click', (e) => { if (e.target === $('sleepSheet')) closeSleepSheet(); });
  document.querySelectorAll('#sleepOptions .option').forEach(opt => {
    opt.addEventListener('click', () => {
      setSleep(Number(opt.dataset.min));
      closeSleepSheet();
    });
  });
}

function openSleepSheet() { $('sleepSheet').classList.add('open'); }
function closeSleepSheet() { $('sleepSheet').classList.remove('open'); }

// ---------- 锁屏/后台播放控制 (Media Session) ----------
function setupMediaSession() {
  if (!('mediaSession' in navigator)) return;
  navigator.mediaSession.metadata = new MediaMetadata({
    title: '心心的睡前故事书',
    artist: '陪你进入甜甜的梦乡'
  });
  navigator.mediaSession.setActionHandler('play', () => togglePlay());
  navigator.mediaSession.setActionHandler('pause', () => togglePlay());
  navigator.mediaSession.setActionHandler('previoustrack', () => prevStory());
  navigator.mediaSession.setActionHandler('nexttrack', () => nextStory());
  navigator.mediaSession.setActionHandler('seekbackward', () => seek(-15));
  navigator.mediaSession.setActionHandler('seekforward', () => seek(15));
}

// ---------- 启动 ----------
init();
