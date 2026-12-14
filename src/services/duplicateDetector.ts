import type { DuplicateGroup, Song } from '../types/playlist'
import { normalizeText } from './normalize'

export function songKey(song: Pick<Song, 'songName' | 'artist'>): string {
  return `${normalizeText(song.songName)}@@${normalizeText(song.artist)}`
}

export function findDuplicateGroups(songs: Song[]): DuplicateGroup[] {
  const groups = new Map<string, Song[]>()
  for (const song of songs) {
    if (!normalizeText(song.songName)) continue
    const key = songKey(song)
    const list = groups.get(key)
    if (list) list.push(song)
    else groups.set(key, [song])
  }

  return [...groups.entries()]
    .filter(([, records]) => records.length > 1)
    .map(([key, records]) => ({
      key,
      songName: records[0]?.songName ?? '',
      artist: records[0]?.artist ?? '',
      records,
    }))
}
