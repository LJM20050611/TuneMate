import type { CategoryDefinition, CategoryId } from '../../types/playlist'
import { normalizeText } from '../normalize'

export const CATEGORY_DEFS: CategoryDefinition[] = [
  {
    id: 'late-night',
    name: '深夜独处',
    description: '适合安静夜晚、一个人听的慢歌和叙事曲。',
    basis: '歌名里的夜晚、独处气质，以及常见慢歌印象',
  },
  {
    id: 'commute',
    name: '日常通勤',
    description: '旋律清楚、情绪平稳，适合在路上反复播放。',
    basis: '更适合循环播放、情绪起伏不大的曲目印象',
  },
  {
    id: 'healing',
    name: '情绪治愈',
    description: '语气柔和、有陪伴感，适合心情低落时听。',
    basis: '柔和、有陪伴感的曲目印象',
  },
  {
    id: 'classic',
    name: '经典华语',
    description: '传唱度高、时间跨度长的华语流行作品。',
    basis: '歌手与作品的传唱年代',
  },
  {
    id: 'energy',
    name: '活力节奏',
    description: '节奏更鲜明，适合想提神或跟着拍子走的时候。',
    basis: '更偏鲜明节奏的歌名或歌手印象',
  },
]

const PLACEMENT_ROWS: Array<[string, string, CategoryId]> = [
  ['夜曲', '周杰伦', 'late-night'],
  ['安静', '周杰伦', 'late-night'],
  ['晴天', '周杰伦', 'commute'],
  ['七里香', '周杰伦', 'classic'],
  ['双截棍', '周杰伦', 'energy'],
  ['富士山下', '陈奕迅', 'late-night'],
  ['十年', '陈奕迅', 'classic'],
  ['红豆', '王菲', 'late-night'],
  ['旋木', '王菲', 'late-night'],
  ['修炼爱情', '林俊杰', 'late-night'],
  ['江南', '林俊杰', 'commute'],
  ['曹操', '林俊杰', 'classic'],
  ['消愁', '毛不易', 'late-night'],
  ['像我这样的人', '毛不易', 'healing'],
  ['成都', '赵雷', 'healing'],
  ['贝加尔湖畔', '李健', 'healing'],
  ['平凡之路', '朴树', 'healing'],
  ['蓝莲花', '许巍', 'healing'],
  ['旅行的意义', '陈绮贞', 'commute'],
  ['小情歌', '苏打绿', 'commute'],
  ['勇气', '梁静茹', 'healing'],
  ['倔强', '五月天', 'energy'],
  ['突然好想你', '五月天', 'energy'],
  ['海阔天空', 'Beyond', 'classic'],
  ['吻别', '张学友', 'classic'],
  ['月亮代表我的心', '邓丽君', 'classic'],
  ['倩女幽魂', '张国荣', 'classic'],
  ['日不落', '蔡依林', 'commute'],
  ['舞娘', '蔡依林', 'energy'],
  ['光年之外', '邓紫棋', 'commute'],
  ['小半', '陈粒', 'commute'],
  ['云烟成雨', '房东的猫', 'commute'],
  ['唯一', '王力宏', 'energy'],
  ['听海', '张惠妹', 'healing'],
  ['爱很简单', '陶喆', 'energy'],
  ['天黑黑', '孙燕姿', 'energy'],
  ['老街', '李荣浩', 'late-night'],
  ['演员', '薛之谦', 'late-night'],
  ['后来', '刘若英', 'late-night'],
]

export const KNOWN_PLACEMENTS: Readonly<Record<string, CategoryId>> = Object.fromEntries(
  PLACEMENT_ROWS.map(([songName, artist, category]) => [
    `${normalizeText(songName)}@@${normalizeText(artist)}`,
    category,
  ]),
)

export const KEYWORD_RULES: Array<{ id: CategoryId; pattern: RegExp }> = [
  { id: 'late-night', pattern: /夜曲|深夜|午夜|失眠|星空|孤独/ },
  { id: 'energy', pattern: /舞娘|蹦迪|摇滚|双截棍|节拍/ },
  { id: 'healing', pattern: /治愈|安慰|平凡之路/ },
  { id: 'commute', pattern: /通勤|晴天|旅行/ },
  { id: 'classic', pattern: /怀旧|经典老歌/ },
]

export const CLASSIC_ARTISTS = new Set(
  ['邓丽君', '张学友', '张国荣', '谭咏麟', '周华健', '蔡琴', 'beyond', '齐秦', '王杰'].map((artist) =>
    normalizeText(artist),
  ),
)

const ARTIST_STYLE_ROWS: Array<[string, string[]]> = [
  ['周杰伦', ['华语流行', '节奏布鲁斯']],
  ['陈奕迅', ['华语流行', '抒情']],
  ['王菲', ['华语流行', '另类流行']],
  ['林俊杰', ['华语流行', '节奏布鲁斯']],
  ['毛不易', ['民谣']],
  ['赵雷', ['民谣']],
  ['李健', ['民谣', '轻音乐']],
  ['朴树', ['摇滚', '民谣']],
  ['许巍', ['摇滚']],
  ['陈绮贞', ['独立民谣']],
  ['苏打绿', ['独立流行']],
  ['梁静茹', ['抒情流行']],
  ['五月天', ['摇滚', '华语流行']],
  ['Beyond', ['摇滚']],
  ['张学友', ['经典流行']],
  ['邓丽君', ['时代曲']],
  ['张国荣', ['经典流行']],
  ['蔡依林', ['流行舞曲']],
  ['邓紫棋', ['华语流行']],
  ['陈粒', ['独立民谣']],
  ['房东的猫', ['民谣']],
  ['王力宏', ['华语流行', '节奏布鲁斯']],
  ['张惠妹', ['华语流行']],
  ['陶喆', ['节奏布鲁斯']],
  ['孙燕姿', ['华语流行']],
  ['李荣浩', ['华语流行', '民谣']],
  ['薛之谦', ['华语流行']],
  ['刘若英', ['抒情流行']],
]

export const ARTIST_STYLES = new Map(
  ARTIST_STYLE_ROWS.map(([artist, styles]) => [normalizeText(artist), styles]),
)
