import type { DuplicateGroup, Song, SongStats } from '../types/playlist'
import { normalizeText } from './normalize'

export function computeStats(songs: Song[], duplicates: DuplicateGroup[]): SongStats {
  const artistCounts = new Map<string, { name: string; count: number }>()
  for (const song of songs) {
    const key = normalizeText(song.artist)
    if (!key) continue
    const current = artistCounts.get(key)
    if (current) current.count += 1
    else artistCounts.set(key, { name: song.artist.trim(), count: 1 })
  }

  const topArtists = [...artistCounts.values()].sort(
    (left, right) => right.count - left.count || left.name.localeCompare(right.name, 'zh-CN'),
  )

  return {
    total: songs.length,
    artistCount: topArtists.length,
    duplicateGroupCount: duplicates.length,
    duplicateRecordCount: duplicates.reduce((sum, group) => sum + group.records.length, 0),
    duplicateIds: duplicates.flatMap((group) => group.records.map((song) => song.id)),
    topArtists,
    missingInfoSongs: songs.filter((song) => song.incompleteFields.length > 0),
  }
}
