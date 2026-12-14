import type { AnalysisInput, CategoryResult, Portrait, Song } from '../../types/playlist'
import { normalizeText } from '../normalize'
import { ARTIST_STYLES } from './categoryCatalog'

function buildStyles(songs: Song[]): Portrait['styles'] {
  const counter = new Map<string, number>()
  let known = 0
  for (const song of songs) {
    const styles = ARTIST_STYLES.get(normalizeText(song.artist))
    if (!styles) continue
    known += 1
    for (const style of styles) counter.set(style, (counter.get(style) ?? 0) + 1)
  }

  const labels = [...counter.entries()]
    .sort((left, right) => right[1] - left[1])
    .slice(0, 4)
    .map(([label]) => label)

  if (labels.length === 0) {
    return {
      labels: [],
      note: 'AI 推测：这些歌手不在演示用的风格对照表里，仅凭歌名和专辑无法可靠判断音乐风格。',
    }
  }

  const coverage = Math.round((known / Math.max(songs.length, 1)) * 100)
  return {
    labels,
    note: `AI 推测：对照歌手常见曲风得到，大约覆盖 ${coverage}% 的记录。不是音频识别，也不能当成确定风格。`,
  }
}

function buildScenes(categories: CategoryResult[]): Portrait['scenes'] {
  const items = categories
    .filter((category) => category.songs.length > 0)
    .map((category) => ({ name: category.name, count: category.songs.length }))
    .sort((left, right) => right.count - left.count)
  const total = items.reduce((sum, item) => sum + item.count, 0)
  const guessed = categories.reduce(
    (sum, category) => sum + category.songs.filter((item) => item.confidence === 'guess').length,
    0,
  )

  if (items.length === 0 || total === 0) {
    return { items: [], note: 'AI 推测：没有足够的歌曲可以归纳场景偏好。' }
  }

  const top = items
    .slice(0, 2)
    .map((item) => `「${item.name}」`)
    .join('、')
  const weak = guessed / total >= 0.6
  return {
    items,
    note: weak
      ? 'AI 推测：大部分歌曲缺少可对照的信息，场景只是临时分组，不能当成真实的听歌习惯。'
      : `AI 推测：按当前规则，曲目更多落在${top}。这不是播放记录，只是演示模式的场景归类。`,
  }
}

export function buildPortrait(input: AnalysisInput, categories: CategoryResult[]): Portrait {
  const { stats } = input
  const traits = [`这次共导入 ${stats.total} 条记录，来自 ${stats.artistCount} 位歌手。`]
  const top = stats.topArtists[0]
  if (top && stats.total > 0) {
    const share = Math.round((top.count / stats.total) * 100)
    const concentration = share >= 30 ? '收藏相对集中在少数歌手。' : '歌手分布比较分散。'
    traits.push(`出现最多的是${top.name}，共 ${top.count} 条，约占 ${share}%。${concentration}`)
  }

  const extra: string[] = []
  if (stats.duplicateGroupCount > 0) {
    extra.push(`有 ${stats.duplicateGroupCount} 组疑似重复，共涉及 ${stats.duplicateRecordCount} 条记录。`)
  }
  if (stats.missingInfoSongs.length > 0) {
    extra.push(`${stats.missingInfoSongs.length} 条缺少歌手或专辑。`)
  }
  if (extra.length === 0) extra.push('没有发现重复记录，歌手和专辑字段也完整。')
  traits.push(extra.join(''))

  return {
    traits,
    artists: stats.topArtists.slice(0, 5).map((artist) => ({
      ...artist,
      ratio: artist.count / Math.max(stats.total, 1),
    })),
    styles: buildStyles(input.songs),
    scenes: buildScenes(categories),
  }
}
