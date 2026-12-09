/* ============ 心心的睡前故事书 App 逻辑（中英双语） ============ */

// ---------- 状态 ----------
const State = {
  lang: 'zh',             // zh | en
  stories: [],
  currentIndex: 0,
  isPlaying: false,
  sleepMinutes: 0,        // 定时分钟数; 0=关闭; -1=播完当前
  sleepTimer: null,
  sleepRemaining: 0,      // 剩余秒数
  speed: 1.0,
  loopMode: 0,            // 0=列表循环; 1=单曲循环
  filteredCat: '全部',
  poems: [],
  currentPoemIdx: -1,
  filteredGrade: 0,       // 0=全部年级
  mode: 'story',          // story | poem
  currentType: 'story',   // 当前播放类型: story | poem
  currentList: [],
  currentPos: 0,
  pendingPlay: null       // 解锁后要继续播放的 {type, pos, openPlayer}
};

// ---------- DOM ----------
const $ = (id) => document.getElementById(id);
const audio = $('audio');

// ---------- 语言 ----------
function detectLang() {
  try {
    const saved = localStorage.getItem('xinxin_lang');
    if (saved === 'zh' || saved === 'en') return saved;
  } catch (e) {}
  const nav = (navigator.language || 'zh').toLowerCase();
  return nav.startsWith('zh') ? 'zh' : 'en';
}
function setLang(lang, opts = {}) {
  if (lang !== 'zh' && lang !== 'en') return;
  State.lang = lang;
  try { localStorage.setItem('xinxin_lang', lang); } catch (e) {}
  document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
  if (opts.fromInit) return;
  // 切换语言: 若正在播放则停止
  audio.pause();
  audio.removeAttribute('src');
  State.isPlaying = false;
  State.currentList = [];
  State.currentPos = 0;
  State.currentPoemIdx = -1;
  $('miniPlayer').classList.remove('show');
  closePlayerSheet();
  closePoemSheet();
  // 重新加载对应语言数据
  Promise.all([loadStories(), loadPoems()]).then(() => {
    applyStaticTexts();
    buildTabs();
    renderStoryList();
    renderPoemList();
    setFeatured(0);
    updateLangBtn();
    updateSpeakBtn();
    updatePlayerUI();
  });
}
function updateLangBtn() {
  const btn = $('langBtn');
  if (!btn) return;
  btn.textContent = State.lang === 'zh' ? 'EN' : '中文';
  btn.setAttribute('aria-label', State.lang === 'zh' ? 'Switch to English' : '切换到中文');
}

// ---------- 初始化 ----------
async function init() {
  State.lang = detectLang();
  setLang(State.lang, { fromInit: true });
  createStars();
  await Promise.all([loadStories(), loadPoems()]);
  applyStaticTexts();
  buildTabs();
  renderStoryList();
  renderPoemList();
  setFeatured(0);
  updateLangBtn();
  setupAudioEvents();
  setupControls();
  setupMediaSession();
  IAP.init(onIapChange);
  if (location.hash === '#player') openPlayerSheet();
}

// ---------- 内购 / 付费墙 ----------
function isLocked(type, item) {
  if (typeof IAP === 'undefined' || IAP.isUnlocked()) return false;
  const arr = type === 'poem' ? State.poems : State.stories;
  return arr.indexOf(item) >= IAP.FREE_COUNT;
}

function onIapChange(unlocked) {
  updateUnlockBadge();
  renderStoryList();
  renderPoemList();
  updatePaywallUI();
  if (unlocked && State.pendingPlay) {
    const p = State.pendingPlay;
    State.pendingPlay = null;
    closePaywall();
    setTimeout(() => playAt(p.type, p.pos, p.openPlayer), 120);
  }
}

function updateUnlockBadge() {
  const badge = $('unlockBadge');
  if (!badge) return;
  const unlocked = typeof IAP !== 'undefined' && IAP.isUnlocked();
  badge.style.display = unlocked ? 'none' : '';
  $('unlockBadgeLabel').textContent = t('unlockAll');
  // 顶栏空间有限: 徽章显示时隐藏定时按钮(全屏播放器里仍有定时入口), 并切换紧凑标题样式
  document.body.classList.toggle('topbar-locked', !unlocked);
  const sleepTop = $('sleepBtnTop');
  if (sleepTop) sleepTop.style.display = unlocked ? '' : 'none';
}

function updatePaywallUI() {
  $('paywallTitle').textContent = t('paywallTitle');
  $('paywallSubtitle').textContent = t('paywallSubtitle');
  $('pwFeature1').textContent = t('pwFeature1');
  $('pwFeature2').textContent = t('pwFeature2');
  $('pwFeature3').textContent = t('pwFeature3');
  $('paywallBuyLabel').textContent = t('paywallBuy',
    typeof IAP !== 'undefined' ? IAP.priceLabel() : '¥1.80');
  $('paywallRestoreLabel').textContent = t('paywallRestore');
  $('paywallNote').textContent = t('paywallNote');
}

function openPaywall() {
  updatePaywallUI();
  $('paywallStatus').textContent = '';
  $('paywallSheet').classList.add('open');
}
function closePaywall() { $('paywallSheet').classList.remove('open'); }

function setPaywallStatus(msg) { $('paywallStatus').textContent = msg; }

function doPurchase() {
  if (!IAP.isNative()) {
    setPaywallStatus(t('paywallWeb'));
    IAP.purchase();
    return;
  }
  $('paywallBuyLabel').textContent = t('paywallBuying');
  setPaywallStatus('');
  IAP.purchase().then(() => {
    // 等待 approved 事件解锁；若无响应给出提示
    setTimeout(() => {
      if (!IAP.isUnlocked()) {
        $('paywallBuyLabel').textContent = t('paywallBuy', IAP.priceLabel());
        setPaywallStatus(t('paywallFail'));
      }
    }, 5000);
  }).catch(e => {
    $('paywallBuyLabel').textContent = t('paywallBuy', IAP.priceLabel());
    setPaywallStatus(e.message || t('paywallFail'));
  });
}

function doRestore() {
  setPaywallStatus('');
  if (!IAP.isNative()) { IAP.restore(); setPaywallStatus(t('paywallRestored')); return; }
  IAP.restore();
  setTimeout(() => {
    if (!IAP.isUnlocked()) setPaywallStatus(t('paywallNoPurchase'));
  }, 4000);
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

// 把静态 HTML 文案按当前语言替换
function applyStaticTexts() {
  document.title = t('appName');
  $('brandName').textContent = t('appName');
  $('brandTagline').textContent = t('tagline');
  $('modeStory').textContent = t('tabStories');
  $('modePoem').textContent = t('tabPoems');
  $('featuredBadge').textContent = t('featuredBadge');
  $('featuredPlayLabel').textContent = t('featuredPlay');
  $('allStories').textContent = t('allStories');
  $('poemIntroBadge').textContent = t('poemIntroBadge');
  $('poemIntroTitle').textContent = t('poemIntroTitle');
  $('poemIntroDesc').textContent = t('poemIntroDesc');
  $('poemListTitle').textContent = t('poemList');
  $('poemNotesTitle').textContent = t('poemNotes');
  $('poemTransTitle').textContent = t('poemTranslation');
  $('poemAnalysisTitle').textContent = t('poemAnalysis');
  $('sleepSheetTitle').textContent = t('sleepSheetTitle');
  $('sleepSheetDesc').textContent = t('sleepSheetDesc');
  $('speedLabel').textContent = State.speed === 1.0 ? t('speedNormal') : State.speed + 'x';
  applySleepLabels();
  updateUnlockBadge();
  updatePaywallUI();
}

function applySleepLabels() {
  const labels = { 0: t('sleepTimer'), '-1': t('sleepDone'), 10: t('min', 10), 15: t('min', 15), 20: t('min', 20), 30: t('min', 30), 45: t('min', 45), 60: t('min', 60) };
  document.querySelectorAll('#sleepOptions .option').forEach(o => {
    o.textContent = labels[o.dataset.min] || o.textContent;
  });
  $('sleepLabel').textContent = labels[String(State.sleepMinutes)] || t('sleepTimer');
}

async function loadStories() {
  const file = State.lang === 'en' ? 'stories/stories_en.json' : 'stories/stories.json';
  const resp = await fetch(file);
  const data = await resp.json();
  State.stories = data.stories;
  $('storyCount').textContent = t('storyCount', State.stories.length);
}

async function loadPoems() {
  const file = State.lang === 'en' ? 'stories/poems_en.json' : 'stories/poems.json';
  const resp = await fetch(file);
  const data = await resp.json();
  State.poems = data.poems;
  $('poemCount').textContent = t('poemCount', State.poems.length);
}

// 构建分类标签 & 年级标签
function buildTabs() {
  const tabs = $('tabs');
  tabs.innerHTML = '';
  CAT_KEYS.forEach(key => {
    const b = document.createElement('button');
    b.className = 'tab' + (key === State.filteredCat ? ' active' : '');
    b.dataset.cat = key;
    b.textContent = key === '全部' ? t('catAll') : catLabel(key);
    tabs.appendChild(b);
  });
  const ptabs = $('poemTabs');
  ptabs.innerHTML = '';
  [['0', 'gradeAll'], ['1', 'grade1'], ['2', 'grade2'], ['3', 'grade3']].forEach(([g, key]) => {
    const b = document.createElement('button');
    b.className = 'tab' + (Number(g) === State.filteredGrade ? ' active' : '');
    b.dataset.grade = g;
    b.textContent = t(key);
    ptabs.appendChild(b);
  });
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
    const locked = isLocked('story', story);
    const card = document.createElement('div');
    card.className = 'story-card' + (idx === State.currentIndex ? ' playing' : '') + (locked ? ' locked' : '');
    card.dataset.idx = idx;
    const playingHint = (idx === State.currentIndex && State.isPlaying)
      ? '<div class="playing-bars"><i></i><i></i><i></i></div>'
      : locked
        ? '<div class="story-lock"><svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7v3H4v10h16V12h-1V9a7 7 0 0 0-7-7zm0 2a5 5 0 0 1 5 5v3H7V9a5 5 0 0 1 5-5z"/></svg></div>'
        : '<div class="story-play"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></div>';
    card.innerHTML = `
      <div class="story-cover" style="background:linear-gradient(135deg, ${story.color}, ${shadeColor(story.color,-25)})">${story.emoji}${locked ? '<span class="cover-lock">🔒</span>' : ''}</div>
      <div class="story-meta">
        <h4>${story.title}</h4>
        <p>${catLabel(story.category)} · ${story.duration}${locked ? ' · ' + t('lockedHint') : ''}</p>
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
  const clean = s.text.replace(/\s+/g, ' ').trim();
  $('featuredDesc').textContent = clean.slice(0, State.lang === 'en' ? 40 : 24) + '…';
  $('featuredEmoji').textContent = s.emoji;
  $('featured').style.background = `linear-gradient(135deg, ${shadeColor(s.color,10)}, ${shadeColor(s.color,-15)})`;
}

// ---------- 播放控制 ----------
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

function audioPath(type, item) {
  const prefix = State.lang === 'en' ? 'en-' : '';
  return type === 'poem'
    ? 'audio/' + prefix + 'poem-' + item.id + '.mp3'
    : 'audio/' + prefix + item.id + '.mp3';
}

function playAt(type, pos, openPlayer = false) {
  const list = getPlayList(type);
  if (!list.length) return;
  pos = (pos + list.length) % list.length;
  const item = list[pos];
  // 付费墙：锁定内容需先解锁
  if (isLocked(type, item)) {
    State.pendingPlay = { type, pos, openPlayer };
    openPaywall();
    return;
  }
  State.pendingPlay = null;
  State.currentType = type;
  State.currentList = list;
  State.currentPos = pos;
  if (type === 'poem') State.currentPoemIdx = State.poems.indexOf(item);

  audio.src = audioPath(type, item);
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

function playStory(idx, openPlayer = false) {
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

function nextStory() { playAt(State.currentType, State.currentPos + 1); }
function prevStory() { playAt(State.currentType, State.currentPos - 1); }
function seek(seconds) {
  audio.currentTime = Math.max(0, Math.min(audio.duration || 0, audio.currentTime + seconds));
}

// ---------- 播放器界面 ----------
function openPlayerSheet() { $('playerSheet').classList.add('open'); updatePlayerUI(); }
function closePlayerSheet() { $('playerSheet').classList.remove('open'); }

function updatePlayerUI() {
  const item = State.currentList[State.currentPos];
  if (!item) return;
  const isPoem = State.currentType === 'poem';
  const meta = isPoem ? t('playerMetaPoem', item) : t('playerMetaStory', item);
  $('playerCover').textContent = item.emoji;
  $('playerCover').style.background = `linear-gradient(145deg, ${item.color}, ${shadeColor(item.color,-25)})`;
  $('playerTitle').textContent = item.title;
  $('playerCat').textContent = meta;
  $('miniCover').textContent = item.emoji;
  $('miniTitle').textContent = item.title;
  $('miniSub').textContent = State.isPlaying
    ? (isPoem ? t('nowExplaining') : t('nowPlaying'))
    : t('paused');
  const playIcon = State.isPlaying
    ? '<svg viewBox="0 0 24 24"><path d="M6 5h4v14H6zm8 0h4v14h-4z"/></svg>'
    : '<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>';
  $('mainPlayBtn').innerHTML = playIcon;
  $('miniPlayBtn').innerHTML = playIcon;
  if ('mediaSession' in navigator && 'MediaMetadata' in window) {
    navigator.mediaSession.metadata = new MediaMetadata({
      title: item.title,
      artist: isPoem ? t('mediaArtistPoem', item.author) : t('mediaArtistStory'),
      album: isPoem ? t('mediaAlbumPoem') : t('mediaAlbumStory')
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
      State.isPlaying = false;
      updatePlayerUI();
      renderStoryList();
      renderPoemList();
      updateSpeakBtn();
      setSleep(0);
    } else if (State.loopMode === 1) {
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
  if (State.sleepMinutes <= 0) return;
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
  applySleepLabels();
  $('sleepBtn').classList.toggle('active', minutes !== 0);
  $('sleepBtnTop').style.opacity = minutes !== 0 ? '1' : '0.7';
  document.querySelectorAll('#sleepOptions .option').forEach(o => {
    o.classList.toggle('active', Number(o.dataset.min) === minutes);
  });
  if (State.isPlaying) startSleepTimer();
}

// ---------- 循环模式 ----------
function cycleLoop() {
  State.loopMode = State.loopMode === 0 ? 1 : 0;
  const single = State.loopMode === 1;
  $('loopLabel').textContent = single ? t('loopSingle') : t('loopList');
  $('loopBtn').classList.toggle('active', single);
}

// ---------- 倍速 ----------
function cycleSpeed() {
  const speeds = [1.0, 0.75, 1.25, 1.5];
  let i = speeds.indexOf(State.speed);
  State.speed = speeds[(i + 1) % speeds.length];
  audio.playbackRate = State.speed;
  $('speedLabel').textContent = State.speed === 1.0 ? t('speedNormal') : State.speed + 'x';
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
    const locked = isLocked('poem', p);
    const isCurrent = State.currentType === 'poem' && State.currentPos === pos;
    const card = document.createElement('div');
    card.className = 'poem-card' + (isCurrent && State.isPlaying ? ' playing' : '') + (locked ? ' locked' : '');
    card.innerHTML = `
      <div class="poem-cover" style="background:linear-gradient(135deg, ${p.color}, ${shadeColor(p.color,-25)})">${p.emoji}${locked ? '<span class="cover-lock">🔒</span>' : ''}</div>
      <div class="poem-card-meta" data-act="play">
        <h4>${p.title}<span class="grade-dot">${t('gradeDot', p.grade)}</span></h4>
        <p>${t('poemMeta', p)}${locked ? ' · ' + t('lockedHint') : ''}</p>
      </div>
      <button class="poem-detail-btn" data-act="detail" aria-label="Notes">${t('poemDetail')}</button>
      <span class="poem-card-play">${locked
        ? '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7v3H4v10h16V12h-1V9a7 7 0 0 0-7-7zm0 2a5 5 0 0 1 5 5v3H7V9a5 5 0 0 1 5-5z"/></svg>'
        : (isCurrent && State.isPlaying)
          ? '<div class="playing-bars"><i></i><i></i><i></i></div>'
          : '<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>'}</span>
    `;
    card.querySelector('[data-act="play"]').addEventListener('click', (e) => {
      e.stopPropagation();
      if (isCurrent && State.isPlaying) openPlayerSheet();
      else playAt('poem', pos, true);
    });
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
  $('poemGrade').textContent = t('gradeMust', p.grade);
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

function closePoemSheet() { $('poemSheet').classList.remove('open'); }

function updateSpeakBtn() {
  const cur = State.poems[State.currentPoemIdx];
  if (!cur) return;
  const isThisPoem = State.currentType === 'poem'
    && State.currentList[State.currentPos]
    && State.currentList[State.currentPos].id === cur.id;
  const playing = isThisPoem && State.isPlaying;
  $('poemSpeak').classList.toggle('speaking', playing);
  $('poemSpeakLabel').textContent = playing ? t('speakPlaying') : t('speakLabel');
  const dur = cur.audioDuration ? Math.round(cur.audioDuration / 60) : 2;
  $('poemSpeakHint').textContent = isThisPoem
    ? (playing ? t('speakPlayingHint') : t('speakPausedHint'))
    : t('speakHint', dur);
}

function togglePoemSpeak() {
  const p = State.poems[State.currentPoemIdx];
  if (!p) return;
  const isThisPoem = State.currentType === 'poem'
    && State.currentList[State.currentPos]
    && State.currentList[State.currentPos].id === p.id;
  if (isThisPoem) {
    togglePlay();
    updateSpeakBtn();
    return;
  }
  const list = getPlayList('poem');
  const pos = list.indexOf(p);
  playAt('poem', pos < 0 ? 0 : pos, true);
  closePoemSheet();
}

// ---------- 控件绑定 ----------
function setupControls() {
  // 分类标签 (动态创建, 用事件委托)
  $('tabs').addEventListener('click', (e) => {
    const tab = e.target.closest('.tab');
    if (!tab) return;
    document.querySelectorAll('#tabs .tab').forEach(t => t.classList.remove('active'));
    tab.classList.add('active');
    State.filteredCat = tab.dataset.cat;
    renderStoryList();
  });

  // 语言切换
  $('langBtn').addEventListener('click', () => {
    setLang(State.lang === 'zh' ? 'en' : 'zh');
  });

  // 故事/古诗模式切换
  document.querySelectorAll('#modeSwitch .mode-btn').forEach(btn => {
    btn.addEventListener('click', () => switchMode(btn.dataset.mode));
  });
  // 古诗年级筛选 (事件委托)
  $('poemTabs').addEventListener('click', (e) => {
    const tab = e.target.closest('.tab');
    if (!tab) return;
    document.querySelectorAll('#poemTabs .tab').forEach(t => t.classList.remove('active'));
    tab.classList.add('active');
    State.filteredGrade = Number(tab.dataset.grade);
    renderPoemList();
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

  const bar = $('progressBar');
  bar.addEventListener('click', (e) => {
    if (!audio.duration) return;
    const rect = bar.getBoundingClientRect();
    const pct = (e.clientX - rect.left) / rect.width;
    audio.currentTime = pct * audio.duration;
  });

  $('sleepSheetClose').addEventListener('click', closeSleepSheet);
  $('sleepSheet').addEventListener('click', (e) => { if (e.target === $('sleepSheet')) closeSleepSheet(); });
  document.querySelectorAll('#sleepOptions .option').forEach(opt => {
    opt.addEventListener('click', () => {
      setSleep(Number(opt.dataset.min));
      closeSleepSheet();
    });
  });

  // 内购 / 付费墙
  $('unlockBadge').addEventListener('click', openPaywall);
  $('paywallClose').addEventListener('click', closePaywall);
  $('paywallSheet').addEventListener('click', (e) => {
    if (e.target === $('paywallSheet')) closePaywall();
  });
  $('paywallBuy').addEventListener('click', doPurchase);
  $('paywallRestore').addEventListener('click', doRestore);
}

function openSleepSheet() { $('sleepSheet').classList.add('open'); }
function closeSleepSheet() { $('sleepSheet').classList.remove('open'); }

// ---------- 锁屏/后台播放控制 ----------
function setupMediaSession() {
  if (!('mediaSession' in navigator)) return;
  navigator.mediaSession.setActionHandler('play', () => togglePlay());
  navigator.mediaSession.setActionHandler('pause', () => togglePlay());
  navigator.mediaSession.setActionHandler('previoustrack', () => prevStory());
  navigator.mediaSession.setActionHandler('nexttrack', () => nextStory());
  navigator.mediaSession.setActionHandler('seekbackward', () => seek(-15));
  navigator.mediaSession.setActionHandler('seekforward', () => seek(15));
}

// ---------- 启动 ----------
init();
