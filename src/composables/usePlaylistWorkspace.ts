import { computed, nextTick, onScopeDispose, ref } from 'vue'
import { ElMessage } from 'element-plus'
import type { AnalysisResult, SectionId, Song, Suggestion } from '../types/playlist'
import { parsePlaylistCsv, readCsvFile } from '../services/csvParser'
import { findDuplicateGroups } from '../services/duplicateDetector'
import { computeStats } from '../services/songStats'
import { createPlaylistAnalyzer } from '../services/ai'

function wait(ms: number) {
  return new Promise((resolve) => {
    window.setTimeout(resolve, ms)
  })
}

export function usePlaylistWorkspace() {
  const songs = ref<Song[]>([])
  const fileName = ref('')
  const importError = ref('')
  const importWarning = ref('')
  const analysisError = ref('')
  const importing = ref(false)
  const analyzing = ref(false)
  const analysisStep = ref(0)
  const analysis = ref<AnalysisResult | null>(null)
  const ignoredIds = ref<Array<Suggestion['id']>>([])
  const activeSection = ref<SectionId>('import')
  const runId = ref(0)

  let timer = 0
  onScopeDispose(() => window.clearInterval(timer))

  const songCount = computed(() => songs.value.length)
  const isBusy = computed(() => importing.value || analyzing.value)
  const categoryCount = computed(
    () => analysis.value?.categories.filter((category) => category.songs.length > 0).length ?? 0,
  )
  const visibleSuggestions = computed(
    () => analysis.value?.suggestions.filter((item) => !ignoredIds.value.includes(item.id)) ?? [],
  )
  const ignoredSuggestions = computed(
    () => analysis.value?.suggestions.filter((item) => ignoredIds.value.includes(item.id)) ?? [],
  )

  function applySongs(nextSongs: Song[], name: string, warning: string) {
    songs.value = nextSongs
    fileName.value = name
    importError.value = ''
    importWarning.value = warning
    analysisError.value = ''
    analysis.value = null
    ignoredIds.value = []
    ElMessage.success(`已导入 ${nextSongs.length} 条歌曲`)
  }

  async function importCsvFile(file: File) {
    if (isBusy.value) return
    if (!file.name.toLowerCase().endsWith('.csv')) {
      importError.value = `${file.name}：请上传 CSV 文件。`
      return
    }
    if (file.size === 0) {
      importError.value = `${file.name}：文件是空的，没有可导入的歌曲。`
      return
    }
    if (file.size > 1024 * 1024) {
      importError.value = `${file.name}：文件超过 1MB，请只保留歌曲清单。`
      return
    }

    importing.value = true
    try {
      const text = await readCsvFile(file)
      const result = parsePlaylistCsv(text)
      if (!result.ok) {
        importError.value = `${file.name}：${result.error}`
        return
      }
      applySongs(result.songs, file.name, result.warning)
    } catch {
      importError.value = `${file.name}：读取失败，请确认文件没有被占用。`
    } finally {
      importing.value = false
    }
  }

  async function useDemoData() {
    if (isBusy.value) return
    importing.value = true
    try {
      const response = await fetch('/sample-playlist.csv')
      if (!response.ok) throw new Error('示例文件读取失败')
      const result = parsePlaylistCsv(await response.text())
      if (!result.ok) {
        importError.value = result.error
        return
      }
      applySongs(result.songs, '内置演示数据', result.warning)
    } catch {
      importError.value = '示例数据加载失败，请稍后重试。'
    } finally {
      importing.value = false
    }
  }

  function downloadSample() {
    const link = document.createElement('a')
    link.href = '/sample-playlist.csv'
    link.download = 'tunemate-sample.csv'
    document.body.appendChild(link)
    link.click()
    link.remove()
    ElMessage.success('已开始下载示例 CSV')
  }

  function clearImport() {
    if (isBusy.value) return
    songs.value = []
    fileName.value = ''
    importError.value = ''
    importWarning.value = ''
    analysisError.value = ''
    analysis.value = null
    ignoredIds.value = []
    ElMessage.success('已清除导入的歌曲')
  }

  async function startAnalysis() {
    if (isBusy.value || songs.value.length === 0) return
    const currentSongs = songs.value.slice()
    analyzing.value = true
    analysis.value = null
    analysisError.value = ''
    analysisStep.value = 0
    ignoredIds.value = []
    activeSection.value = 'analysis'
    window.clearInterval(timer)
    timer = window.setInterval(() => {
      analysisStep.value = Math.min(analysisStep.value + 1, 3)
    }, 400)

    try {
      await wait(1600)
      const duplicates = findDuplicateGroups(currentSongs)
      const stats = computeStats(currentSongs, duplicates)
      const output = await createPlaylistAnalyzer().analyze({ songs: currentSongs, duplicates, stats })
      analysis.value = { ...output, stats }
      runId.value += 1
      activeSection.value = 'categories'
      await nextTick()
      document.getElementById('categories')?.scrollIntoView({ behavior: 'smooth', block: 'start' })
    } catch (error) {
      analysisError.value = error instanceof Error ? error.message : '分析没有完成，请再试一次。'
    } finally {
      window.clearInterval(timer)
      analyzing.value = false
    }
  }

  function navigate(target: SectionId) {
    activeSection.value = target
    const needsResult = target === 'categories' || target === 'suggestions'
    if (needsResult && !analysis.value) {
      ElMessage.info(analyzing.value ? '分析还在进行，请稍等片刻。' : '请先导入歌曲并开始分析。')
      document.getElementById('analysis')?.scrollIntoView({ behavior: 'smooth', block: 'start' })
      return
    }
    const id = target === 'categories' ? 'categories' : target
    document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }

  function ignoreSuggestion(id: Suggestion['id']) {
    if (ignoredIds.value.includes(id)) return
    ignoredIds.value = [...ignoredIds.value, id]
    ElMessage.success('已忽略这条建议')
  }

  function restoreSuggestion(id: Suggestion['id']) {
    ignoredIds.value = ignoredIds.value.filter((item) => item !== id)
  }

  function restoreAllSuggestions() {
    ignoredIds.value = []
  }

  return {
    fileName,
    importError,
    importWarning,
    analysisError,
    analyzing,
    analysisStep,
    analysis,
    activeSection,
    runId,
    songCount,
    isBusy,
    categoryCount,
    visibleSuggestions,
    ignoredSuggestions,
    importCsvFile,
    useDemoData,
    downloadSample,
    clearImport,
    startAnalysis,
    navigate,
    ignoreSuggestion,
    restoreSuggestion,
    restoreAllSuggestions,
  }
}
