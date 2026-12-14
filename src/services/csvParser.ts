import type { ParseResult, Song } from '../types/playlist'

const FIELD_ALIASES = {
  songName: ['songname', 'song', 'title', '歌曲名称', '歌曲名', '歌名', '歌曲'],
  artist: ['artist', 'singer', '歌手', '艺人', '演唱者', '演唱'],
  album: ['album', '专辑', '专辑名称', '专辑名'],
} as const

type Delimiter = ',' | '\t' | ';'

function normalizeHeader(value: string): string {
  return value.replace(/^\uFEFF/, '').trim().toLowerCase().replace(/\s+/g, '')
}

function detectDelimiter(headerLine: string): Delimiter {
  const candidates: Delimiter[] = [',', '\t', ';']
  let best: Delimiter = ','
  let bestCount = -1
  for (const delimiter of candidates) {
    const count = headerLine.split(delimiter).length - 1
    if (count > bestCount) {
      bestCount = count
      best = delimiter
    }
  }
  return best
}

export function parseCsv(text: string, delimiter: Delimiter): string[][] {
  const source = text.replace(/\r\n/g, '\n').replace(/\r/g, '\n')
  const rows: string[][] = []
  let row: string[] = []
  let cell = ''
  let inQuotes = false

  for (let index = 0; index < source.length; index += 1) {
    const char = source[index]
    if (char === '"') {
      if (inQuotes && source[index + 1] === '"') {
        cell += '"'
        index += 1
      } else {
        inQuotes = !inQuotes
      }
      continue
    }
    if (!inQuotes && char === delimiter) {
      row.push(cell.trim())
      cell = ''
      continue
    }
    if (!inQuotes && char === '\n') {
      row.push(cell.trim())
      if (row.some((value) => value !== '')) rows.push(row)
      row = []
      cell = ''
      continue
    }
    cell += char
  }

  row.push(cell.trim())
  if (row.some((value) => value !== '')) rows.push(row)
  return rows
}

function findColumn(headers: string[], aliases: readonly string[]): number {
  return headers.findIndex((header) => aliases.includes(header))
}

export function parsePlaylistCsv(rawText: string): ParseResult {
  let text = rawText.replace(/^\uFEFF/, '')
  if (!text.trim()) {
    return { ok: false, error: '文件是空的，没有可导入的歌曲。' }
  }
  if (text.includes('\u0000')) {
    return { ok: false, error: '无法识别文件编码。请上传 UTF-8 或 GBK 编码的 CSV。' }
  }
  if (!text.includes(',') && !text.includes('\t') && !text.includes(';') && text.includes('，')) {
    text = text.replace(/，/g, ',')
  }

  const headerLine = text.split(/\r?\n/, 1)[0] ?? ''
  const delimiter = detectDelimiter(headerLine)
  if (!headerLine.includes(',') && !headerLine.includes('\t') && !headerLine.includes(';') && !headerLine.includes('，')) {
    return {
      ok: false,
      error: '这不像 CSV 文件。请使用包含 songName、artist、album 表头的 CSV。',
    }
  }

  const table = parseCsv(text, delimiter)
  if (table.length === 0) {
    return { ok: false, error: '文件是空的，没有可导入的歌曲。' }
  }

  const headers = table[0].map((item) => normalizeHeader(item))
  const songIndex = findColumn(headers, FIELD_ALIASES.songName)
  const artistIndex = findColumn(headers, FIELD_ALIASES.artist)
  const albumIndex = findColumn(headers, FIELD_ALIASES.album)
  const missing: string[] = []
  if (songIndex < 0) missing.push('songName')
  if (artistIndex < 0) missing.push('artist')
  if (albumIndex < 0) missing.push('album')
  if (missing.length > 0) {
    return {
      ok: false,
      error: `缺少必要字段：${missing.join('、')}。表头需要包含 songName、artist、album。`,
    }
  }

  const songs: Song[] = []
  let skipped = 0
  for (const row of table.slice(1)) {
    const songName = row[songIndex]?.trim() ?? ''
    const artist = row[artistIndex]?.trim() ?? ''
    const album = row[albumIndex]?.trim() ?? ''
    if (!songName && !artist && !album) continue
    if (!songName) {
      skipped += 1
      continue
    }
    const incompleteFields: Song['incompleteFields'] = []
    if (!artist) incompleteFields.push('artist')
    if (!album) incompleteFields.push('album')
    songs.push({
      id: `song-${songs.length + 1}`,
      songName,
      artist,
      album,
      incompleteFields,
    })
  }

  if (songs.length === 0) {
    const skipNote = skipped > 0 ? `已跳过 ${skipped} 行缺少歌曲名称的记录。` : ''
    return { ok: false, error: `没有歌曲数据。表头之外至少需要一行有效歌曲。${skipNote}` }
  }

  return {
    ok: true,
    songs,
    warning: skipped > 0 ? `有 ${skipped} 行缺少歌曲名称，已跳过。` : '',
  }
}

export async function readCsvFile(file: File): Promise<string> {
  const buffer = await file.arrayBuffer()
  const utf8 = new TextDecoder('utf-8', { fatal: false }).decode(buffer)
  if (parsePlaylistCsv(utf8).ok && !utf8.includes('\uFFFD')) return utf8
  try {
    const gbk = new TextDecoder('gbk').decode(buffer)
    if (parsePlaylistCsv(gbk).ok) return gbk
  } catch {
    // 部分浏览器没有 GBK 解码器，继续使用 UTF-8 的解析错误提示。
  }
  return utf8
}
