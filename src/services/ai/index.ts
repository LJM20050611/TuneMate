import type { PlaylistAnalyzer } from '../../types/playlist'
import { LocalDemoAnalyzer } from './localDemoAnalyzer'
import { sanitizeAnalysisOutput } from './sanitizeAnalysis'

function withSanitize(analyzer: PlaylistAnalyzer): PlaylistAnalyzer {
  return {
    async analyze(input) {
      const output = await analyzer.analyze(input)
      return sanitizeAnalysisOutput(input, output)
    },
  }
}

/**
 * 分析器入口。页面只依赖这个函数。
 * 当前返回本地演示分析器。
 * 接入真实大模型时，改为 return withSanitize(new LlmPlaylistAnalyzer())。
 * CSV 解析、重复识别和歌曲统计仍留在本地，不要交给模型重做。
 */
export function createPlaylistAnalyzer(): PlaylistAnalyzer {
  return withSanitize(new LocalDemoAnalyzer())
}

export { sanitizeAnalysisOutput } from './sanitizeAnalysis'
