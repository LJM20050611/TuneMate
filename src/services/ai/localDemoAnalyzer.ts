import type { AnalysisInput, AnalysisOutput, PlaylistAnalyzer } from '../../types/playlist'
import { buildPortrait } from './buildPortrait'
import { buildSuggestions } from './buildSuggestions'
import { classifySongs } from './classifySongs'

export class LocalDemoAnalyzer implements PlaylistAnalyzer {
  analyze(input: AnalysisInput): Promise<AnalysisOutput> {
    const categories = classifySongs(input.songs)
    return Promise.resolve({
      source: 'local-demo',
      portrait: buildPortrait(input, categories),
      categories,
      suggestions: buildSuggestions(input, categories),
    })
  }
}
