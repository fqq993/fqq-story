/* ============ 双语文案字典 ============ */

const I18N = {
  zh: {
    appName: '心心的睡前故事书',
    tagline: '陪你进入甜甜的梦乡',
    tabStories: '📖 睡前故事',
    tabPoems: '📜 古诗词',
    catAll: '全部',
    featuredBadge: '✨ 今晚推荐',
    featuredPlay: '开始聆听',
    allStories: '全部故事',
    storyCount: (n) => n + ' 个故事',
    poemIntroBadge: '📚 1-3 年级必背',
    poemIntroTitle: '跟着古诗去旅行',
    poemIntroDesc: '27 首经典古诗，附注释、译文和讲解，点开就能听朗读',
    gradeAll: '全部',
    grade1: '一年级', grade2: '二年级', grade3: '三年级',
    poemList: '古诗列表',
    poemCount: (n) => n + ' 首古诗',
    gradeDot: (g) => g + '年级',
    gradeMust: (g) => g + '年级必背',
    poemMeta: (p) => p.dynasty + ' · ' + p.author + ' · 约' + (p.audioDuration ? Math.round(p.audioDuration / 60) : 2) + '分钟讲解',
    poemDetail: '解析',
    clickPlay: '点击播放',
    nowPlaying: '正在播放',
    nowExplaining: '正在讲解',
    paused: '已暂停',
    playerMetaStory: (item) => catLabel(item.category) + ' · ' + item.duration,
    playerMetaPoem: (item) => item.grade + '年级必背 · ' + item.author + ' · 故事讲解',
    mediaArtistStory: '心心的睡前故事书',
    mediaArtistPoem: (a) => a + ' · 古诗讲解',
    mediaAlbumPoem: '古诗词',
    mediaAlbumStory: '睡前故事',
    loopList: '列表循环',
    loopSingle: '单曲循环',
    sleepTimer: '定时关闭',
    sleepDone: '播完当前',
    speedNormal: '正常',
    poemNotes: '📝 字词注释',
    poemTranslation: '💬 白话译文',
    poemAnalysis: '✨ 诗意赏析',
    speakHint: (dur) => '约 ' + dur + ' 分钟，把这首诗讲成小故事',
    speakLabel: '听故事讲解',
    speakPlaying: '暂停讲解',
    speakPlayingHint: '正在播放，可在下方播放器控制',
    speakPausedHint: '已暂停',
    sleepSheetTitle: '定时关闭',
    sleepSheetDesc: '到时间后会自动停止播放，安心入睡',
    sleepOff: '不开启',
    min: (n) => n + ' 分钟',
    close: '关闭'
  },
  en: {
    appName: "Xinxin's Bedtime Stories",
    tagline: 'Sweet dreams, little one',
    tabStories: '📖 Bedtime Stories',
    tabPoems: '📜 Poems',
    catAll: 'All',
    featuredBadge: '✨ Tonight\'s Pick',
    featuredPlay: 'Start Listening',
    allStories: 'All Stories',
    storyCount: (n) => n + ' stories',
    poemIntroBadge: '📚 Grades 1–3',
    poemIntroTitle: 'A Journey Through Poems',
    poemIntroDesc: '27 classic poems with notes, translations, and narrated stories',
    gradeAll: 'All',
    grade1: 'Grade 1', grade2: 'Grade 2', grade3: 'Grade 3',
    poemList: 'Poems',
    poemCount: (n) => n + ' poems',
    gradeDot: (g) => 'G' + g,
    gradeMust: (g) => 'Grade ' + g,
    poemMeta: (p) => p.dynasty + ' · ' + p.author + ' · ~' + (p.audioDuration ? Math.round(p.audioDuration / 60) : 2) + ' min story',
    poemDetail: 'Notes',
    clickPlay: 'Tap to play',
    nowPlaying: 'Now playing',
    nowExplaining: 'Now telling',
    paused: 'Paused',
    playerMetaStory: (item) => catLabel(item.category) + ' · ' + item.duration,
    playerMetaPoem: (item) => 'Grade ' + item.grade + ' · ' + item.author + ' · Story',
    mediaArtistStory: "Xinxin's Bedtime Stories",
    mediaArtistPoem: (a) => a + ' · Poem Story',
    mediaAlbumPoem: 'Poems',
    mediaAlbumStory: 'Bedtime Stories',
    loopList: 'Loop All',
    loopSingle: 'Loop One',
    sleepTimer: 'Sleep Timer',
    sleepDone: 'After This',
    speedNormal: 'Normal',
    poemNotes: '📝 Word Notes',
    poemTranslation: '💬 In Plain English',
    poemAnalysis: '✨ The Story Behind',
    speakHint: (dur) => 'About ' + dur + ' min — the poem told as a story',
    speakLabel: 'Listen to Story',
    speakPlaying: 'Pause Story',
    speakPlayingHint: 'Playing now — use the player below',
    speakPausedHint: 'Paused',
    sleepSheetTitle: 'Sleep Timer',
    sleepSheetDesc: 'Playback stops when the time is up. Sleep tight.',
    sleepOff: 'Off',
    min: (n) => n + ' min',
    close: 'Close'
  }
};

// 分类中文key -> 英文展示 的映射（数据里category仍是中文key，展示时用I18N）
const CAT_KEYS = ['全部', '中国神话', '民间传说', '寓言故事', '成语故事', '格林童话', '安徒生童话', '世界童话', '历史故事'];
const CAT_SHORT = {
  zh: { '全部':'全部','中国神话':'神话','民间传说':'民间','寓言故事':'寓言','成语故事':'成语','格林童话':'格林','安徒生童话':'安徒生','世界童话':'世界','历史故事':'历史' },
  en: { '全部':'All','中国神话':'Myths','民间传说':'Folk','寓言故事':'Fables','成语故事':'Idioms','格林童话':'Grimm','安徒生童话':'Andersen','世界童话':'World','历史故事':'History' }
};

function t(key, ...args) {
  const lang = State.lang || 'zh';
  const val = I18N[lang][key];
  if (typeof val === 'function') return val(...args);
  return val === undefined ? key : val;
}

// 分类中文key -> 当前语言的短展示名
function catLabel(key) {
  const lang = State.lang || 'zh';
  return (CAT_SHORT[lang] && CAT_SHORT[lang][key]) || key;
}
