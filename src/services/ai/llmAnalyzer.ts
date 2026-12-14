import type { AnalysisInput, AnalysisOutput, DuplicateGroup, PlaylistAnalyzer, Song, SongStats } from '../../types/playlist'

export interface LlmPlaylistRequest {
  songs: Song[]
  stats: SongStats
  duplicates: DuplicateGroup[]
}

/**
 * 接入真实大模型时，把这份上下文发给接口。
 * 模型负责场景归类、风格/场景文案和整理建议。
 * 歌曲必须回传导入数据里的 id，不能新造歌名。
 * 返回后调用 sanitizeAnalysisOutput，丢掉不在本次导入列表中的歌曲。
 */
export function buildLlmPlaylistRequest(input: AnalysisInput): LlmPlaylistRequest {
  return {
    songs: input.songs,
    stats: input.stats,
    duplicates: input.duplicates,
  }
}

export class LlmPlaylistAnalyzer implements PlaylistAnalyzer {
  async analyze(input: AnalysisInput): Promise<AnalysisOutput> {
    const payload = buildLlmPlaylistRequest(input)
    throw new Error(
      `尚未接入大模型 API。已整理 ${payload.songs.length} 条歌曲作为请求上下文，请在 src/services/ai/llmAnalyzer.ts 中发送请求，并用 sanitizeAnalysisOutput 校验返回结果。`,
    )
  }
}
