import type { AnalysisInput, CategoryResult, Song, Suggestion } from '../../types/playlist'
import { normalizeText } from '../normalize'

function limitLines(lines: string[], max = 40): string[] {
  if (lines.length <= max) return lines
  return [...lines.slice(0, max), `还有 ${lines.length - max} 条没有列出。`]
}

function uniqueTitles(songs: Song[]): string[] {
  const seen = new Set<string>()
  const titles: string[] = []
  for (const song of songs) {
    const key = normalizeText(song.songName)
    if (seen.has(key)) continue
    seen.add(key)
    titles.push(`《${song.songName}》`)
  }
  return titles
}

function buildDuplicateSuggestion(input: AnalysisInput): Suggestion {
  if (input.duplicates.length === 0) {
    return {
      id: 'duplicate',
      title: '没有发现疑似重复记录',
      summary: '按歌名和歌手比对后，这批收藏里没有重复行。',
      detailLines: ['比对规则：忽略大小写和空格后，歌名与歌手都相同，即记为疑似重复。', '这次没有命中。'],
    }
  }

  const lines = input.duplicates.flatMap((group) => {
    const albums = group.records.map((record, index) => `${index + 1}. 专辑：${record.album || '（专辑为空）'}`)
    const sameAlbum = new Set(group.records.map((record) => normalizeText(record.album))).size <= 1
    const note = sameAlbum ? '专辑信息一致，更像重复导入。' : '专辑信息不一致，请确认是不是不同版本。'
    return [
      `《${group.songName}》 · ${group.artist || '未知歌手'} · ${group.records.length} 条`,
      ...albums,
      note,
    ]
  })

  return {
    id: 'duplicate',
    title: '发现疑似重复记录，建议检查',
    summary: `有 ${input.duplicates.length} 组歌名和歌手相同的记录，共 ${input.stats.duplicateRecordCount} 条。`,
    detailLines: limitLines(lines),
  }
}

function buildArtistSuggestion(input: AnalysisInput): Suggestion {
  const heavy = input.stats.topArtists.filter((artist) => artist.count >= 3)
  if (heavy.length === 0) {
    const lines = input.stats.topArtists.slice(0, 5).map((artist) => `${artist.name} · ${artist.count} 条`)
    return {
      id: 'artist',
      title: '暂不必单独建立歌手歌单',
      summary: '没有歌手达到 3 条以上，按场景整理会更直接。',
      detailLines: lines.length > 0 ? ['收录较多的歌手：', ...lines] : ['这批歌曲没有可统计的歌手名。'],
    }
  }

  const lines = heavy.map((artist) => {
    const titles = uniqueTitles(
      input.songs.filter((song) => normalizeText(song.artist) === normalizeText(artist.name)),
    )
    return `${artist.name} · ${artist.count} 条：${titles.join('、')}`
  })

  return {
    id: 'artist',
    title: '部分歌曲可以单独建立歌手歌单',
    summary: `${heavy.map((artist) => artist.name).join('、')} 的收录比较集中，可以各自收成一份。`,
    detailLines: limitLines(lines),
  }
}

function buildSceneSuggestion(categories: CategoryResult[]): Suggestion {
  const filled = categories.filter((category) => category.songs.length > 0)
  if (filled.length === 0) {
    return {
      id: 'scene',
      title: '还不能按场景拆分歌单',
      summary: '这次没有形成可用的场景分类。',
      detailLines: ['请确认歌曲名称和歌手是否填写正确。'],
    }
  }

  const primary = filled[0]
  if (!primary) {
    return {
      id: 'scene',
      title: '还不能按场景拆分歌单',
      summary: '这次没有形成可用的场景分类。',
      detailLines: ['请确认歌曲名称和歌手是否填写正确。'],
    }
  }

  const lines = filled.map((category) => `${category.name} · ${category.songs.length} 首 · ${category.description}`)
  const emptyCount = categories.length - filled.length
  if (emptyCount > 0) lines.push(`其余 ${emptyCount} 个场景这次没有分到歌曲。`)
  lines.push('演示模式只给出拆分建议，不会写入任何音乐平台。')

  return {
    id: 'scene',
    title: filled.length >= 2 ? '可以根据场景拆分歌单' : '目前主要集中在一个场景',
    summary:
      filled.length >= 2
        ? `歌曲落在 ${filled.length} 个场景里，可以按使用时机拆开。`
        : `歌曲主要落在「${primary.name}」，可以先收成一份场景歌单。`,
    detailLines: lines,
  }
}

function buildQualitySuggestion(input: AnalysisInput, categories: CategoryResult[]): Suggestion | null {
  const lines: string[] = []
  const seen = new Set<string>()
  for (const song of input.stats.missingInfoSongs) {
    seen.add(song.id)
    const missing = song.incompleteFields.map((field) => (field === 'artist' ? '歌手' : '专辑')).join('、')
    lines.push(`《${song.songName}》 · ${song.artist || '歌手未填写'} · 缺少${missing}`)
  }
  for (const category of categories) {
    for (const item of category.songs) {
      if (item.confidence !== 'guess' || seen.has(item.song.id)) continue
      seen.add(item.song.id)
      lines.push(`《${item.song.songName}》 · ${item.song.artist || '歌手未填写'} · 场景归类依据不足`)
    }
  }
  if (lines.length === 0) return null

  const missingCount = input.stats.missingInfoSongs.length
  const guessCount = lines.length - missingCount
  const parts: string[] = []
  if (missingCount > 0) parts.push(`${missingCount} 条缺少歌手或专辑`)
  if (guessCount > 0) parts.push(`${guessCount} 条场景判断把握较低`)

  return {
    id: 'quality',
    title: '信息不足的歌曲建议手动确认',
    summary: `${parts.join('，')}。`,
    detailLines: limitLines(lines),
  }
}

export function buildSuggestions(input: AnalysisInput, categories: CategoryResult[]): Suggestion[] {
  const suggestions = [
    buildDuplicateSuggestion(input),
    buildArtistSuggestion(input),
    buildSceneSuggestion(categories),
  ]
  const quality = buildQualitySuggestion(input, categories)
  if (quality) suggestions.push(quality)
  return suggestions.slice(0, 4)
}
