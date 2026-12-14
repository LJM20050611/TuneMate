import type { AnalysisInput, AnalysisOutput } from '../../types/playlist'
import { normalizeText } from '../normalize'

export function sanitizeAnalysisOutput(input: AnalysisInput, output: AnalysisOutput): AnalysisOutput {
  const byId = new Map(input.songs.map((song) => [song.id, song]))
  return {
    ...output,
    categories: output.categories.map((category) => ({
      ...category,
      songs: category.songs.flatMap((item) => {
        const song = byId.get(item.song.id)
        if (!song) return []
        if (normalizeText(song.songName) !== normalizeText(item.song.songName)) return []
        if (normalizeText(song.artist) !== normalizeText(item.song.artist)) return []
        return [{ ...item, song }]
      }),
    })),
  }
}
