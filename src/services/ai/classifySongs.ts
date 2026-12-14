import type { CategoryResult, ClassifiedSong, Song } from '../../types/playlist'
import { normalizeText } from '../normalize'
import { CATEGORY_DEFS, CLASSIC_ARTISTS, KEYWORD_RULES, KNOWN_PLACEMENTS } from './categoryCatalog'

function hashText(value: string): number {
  let hash = 0
  for (const char of value) hash = (hash * 31 + char.charCodeAt(0)) >>> 0
  return hash
}

function inferCategory(song: Song): { ids: Array<(typeof CATEGORY_DEFS)[number]['id']>; confidence: 'rule' | 'guess' } {
  const key = `${normalizeText(song.songName)}@@${normalizeText(song.artist)}`
  const known = KNOWN_PLACEMENTS[key]
  if (known) return { ids: [known], confidence: 'rule' }

  const blob = `${song.songName}${song.album}`
  const matched = KEYWORD_RULES.filter((rule) => rule.pattern.test(blob)).map((rule) => rule.id)
  if (matched.length > 0) return { ids: matched.slice(0, 2), confidence: 'rule' }

  if (CLASSIC_ARTISTS.has(normalizeText(song.artist))) {
    return { ids: ['classic'], confidence: 'rule' }
  }

  const fallback = CATEGORY_DEFS[hashText(key) % CATEGORY_DEFS.length]
  if (!fallback) return { ids: ['commute'], confidence: 'guess' }
  return { ids: [fallback.id], confidence: 'guess' }
}

function buildReason(definition: (typeof CATEGORY_DEFS)[number], items: ClassifiedSong[]): string {
  if (items.length === 0) return `这批收藏里没有被归入「${definition.name}」的歌曲。`
  const guessed = items.filter((item) => item.confidence === 'guess').length
  const ruled = items.length - guessed
  const parts = [`「${definition.name}」共 ${items.length} 条记录。`]
  if (ruled > 0) parts.push(`${ruled} 条参考了${definition.basis}。`)
  if (guessed > 0) parts.push(`${guessed} 条缺少足够线索，只是临时放入此类，建议手动确认。`)
  parts.push('此为演示模式推测，依据不是播放记录或音频分析。')
  return parts.join('')
}

export function classifySongs(songs: Song[]): CategoryResult[] {
  const buckets = new Map<string, ClassifiedSong[]>(CATEGORY_DEFS.map((definition) => [definition.id, []]))

  for (const song of songs) {
    const inferred = inferCategory(song)
    for (const id of inferred.ids) {
      buckets.get(id)?.push({ song, confidence: inferred.confidence })
    }
  }

  return CATEGORY_DEFS.map((definition) => {
    const items = buckets.get(definition.id) ?? []
    return {
      id: definition.id,
      name: definition.name,
      description: definition.description,
      songs: items,
      reason: buildReason(definition, items),
    }
  })
}
