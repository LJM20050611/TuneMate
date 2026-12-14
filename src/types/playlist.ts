export interface Song {
  id: string
  songName: string
  artist: string
  album: string
  incompleteFields: Array<'artist' | 'album'>
}

export type ParseResult =
  | { ok: true; songs: Song[]; warning: string }
  | { ok: false; error: string }

export interface DuplicateGroup {
  key: string
  songName: string
  artist: string
  records: Song[]
}

export interface ArtistCount {
  name: string
  count: number
}

export interface SongStats {
  total: number
  artistCount: number
  duplicateGroupCount: number
  duplicateRecordCount: number
  duplicateIds: string[]
  topArtists: ArtistCount[]
  missingInfoSongs: Song[]
}

export type CategoryId = 'late-night' | 'commute' | 'healing' | 'classic' | 'energy'

export interface CategoryDefinition {
  id: CategoryId
  name: string
  description: string
  basis: string
}

export interface ClassifiedSong {
  song: Song
  confidence: 'rule' | 'guess'
}

export interface CategoryResult {
  id: CategoryId
  name: string
  description: string
  songs: ClassifiedSong[]
  reason: string
}

export interface Portrait {
  traits: string[]
  artists: Array<ArtistCount & { ratio: number }>
  styles: { labels: string[]; note: string }
  scenes: { items: Array<{ name: string; count: number }>; note: string }
}

export type SuggestionType = 'duplicate' | 'artist' | 'scene' | 'quality'

export interface Suggestion {
  id: SuggestionType
  title: string
  summary: string
  detailLines: string[]
}

export interface AnalysisInput {
  songs: Song[]
  duplicates: DuplicateGroup[]
  stats: SongStats
}

export interface AnalysisOutput {
  source: 'local-demo' | 'llm'
  portrait: Portrait
  categories: CategoryResult[]
  suggestions: Suggestion[]
}

export interface AnalysisResult extends AnalysisOutput {
  stats: SongStats
}

export interface PlaylistAnalyzer {
  analyze(input: AnalysisInput): Promise<AnalysisOutput>
}

export type SectionId = 'import' | 'analysis' | 'categories' | 'suggestions'
