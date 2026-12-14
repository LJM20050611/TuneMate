<script setup lang="ts">
import AnalysisPlaceholder from './components/AnalysisPlaceholder.vue'
import AppHeader from './components/AppHeader.vue'
import CategoryBoard from './components/CategoryBoard.vue'
import ImportSection from './components/ImportSection.vue'
import PortraitPanel from './components/PortraitPanel.vue'
import StatsStrip from './components/StatsStrip.vue'
import SuggestionList from './components/SuggestionList.vue'
import { usePlaylistWorkspace } from './composables/usePlaylistWorkspace'

const {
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
} = usePlaylistWorkspace()
</script>

<template>
  <div class="page">
    <AppHeader :active="activeSection" @navigate="navigate" />
    <main>
      <ImportSection
        :file-name="fileName"
        :song-count="songCount"
        :warning="importWarning"
        :error="importError"
        :busy="isBusy"
        :analyzing="analyzing"
        :analyzed="analysis !== null"
        @file="importCsvFile"
        @download="downloadSample"
        @demo="useDemoData"
        @clear="clearImport"
        @start="startAnalysis"
      />

      <div class="stage" :class="{ filled: analysis !== null }">
      <AnalysisPlaceholder v-if="!analysis" :loading="analyzing" :step="analysisStep" :error="analysisError" />

      <section v-else :key="runId" id="analysis" class="anchor results">
        <p class="disclaimer">
          {{
            analysis.source === 'local-demo'
              ? '演示模式。歌曲数、歌手和重复记录来自导入字段；风格、场景和分类理由是本地规则推测，不是大模型结论。'
              : '歌曲列表只保留本次导入的记录。'
          }}
        </p>
        <StatsStrip
          :total="analysis.stats.total"
          :artist-count="analysis.stats.artistCount"
          :duplicate-record-count="analysis.stats.duplicateRecordCount"
          :duplicate-group-count="analysis.stats.duplicateGroupCount"
          :category-count="categoryCount"
        />
      </section>

      <CategoryBoard
        v-if="analysis"
        :categories="analysis.categories"
        :duplicate-ids="analysis.stats.duplicateIds"
      />

      <PortraitPanel v-if="analysis" :portrait="analysis.portrait" />

      <section id="suggestions" class="anchor suggest" :class="{ panel: !analysis }">
        <div class="section-copy">
          <h2>AI 整理建议</h2>
          <p v-if="analysis">可以查看依据，或忽略暂时不想处理的建议。不会修改任何音乐平台。</p>
          <p v-else-if="analyzing">正在根据导入的歌曲生成建议。</p>
          <p v-else>开始分析后，这里会给出 3 到 4 条可以查看或忽略的建议。</p>
        </div>
        <SuggestionList
          v-if="analysis"
          :suggestions="visibleSuggestions"
          :ignored="ignoredSuggestions"
          @ignore="ignoreSuggestion"
          @restore="restoreSuggestion"
          @restore-all="restoreAllSuggestions"
        />
      </section>
      </div>

      <footer>TuneMate 是独立概念演示，不会登录或修改 QQ 音乐等平台里的歌单。</footer>
    </main>
  </div>
</template>

<style scoped>
.page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.page::before {
  content: '';
  display: block;
  height: 2px;
  background: var(--brass);
}

main {
  width: var(--shell);
  flex: 1;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 20px;
  padding: 22px 0 28px;
}

.stage {
  flex: 1;
  display: grid;
  grid-template-columns: minmax(0, 1.45fr) minmax(380px, 0.7fr);
  gap: 20px;
  align-items: stretch;
}

.stage.filled {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(340px, 0.85fr);
  grid-template-areas:
    'stats stats'
    'categories categories'
    'portrait suggestions';
}

.stage.filled > .results {
  grid-area: stats;
}

.stage.filled > :deep(#categories) {
  grid-area: categories;
}

.stage.filled > :deep(.portrait) {
  grid-area: portrait;
}

.stage.filled > .suggest {
  grid-area: suggestions;
}

.stage:not(.filled) > :deep(section),
.stage:not(.filled) > section {
  height: 100%;
}

.section-copy h2 {
  margin: 0;
  font-size: 28px;
  font-weight: 640;
  letter-spacing: 0.01em;
}

.section-copy p {
  margin: 6px 0 0;
  color: var(--text-soft);
  font-size: 13px;
}

.results {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.disclaimer {
  margin: 0;
  color: var(--text-faint);
  font-size: 13px;
}

.stage:not(.filled) .suggest {
  display: flex;
  flex-direction: column;
}

.stage:not(.filled) .suggest .section-copy {
  display: flex;
  flex: 1;
  flex-direction: column;
}

.stage:not(.filled) .suggest .section-copy p {
  display: grid;
  flex: 1;
  place-items: center;
  min-height: 180px;
  margin-top: 22px;
  padding: 28px;
  border: 1px dashed var(--line-strong);
  background: rgba(244, 240, 230, 0.03);
  text-align: center;
}

footer {
  color: var(--text-faint);
  font-size: 12px;
  letter-spacing: 0.04em;
}

@media (max-width: 1100px) {
  .stage {
    grid-template-columns: 1fr;
  }

  .stage.filled {
    grid-template-areas:
      'stats'
      'categories'
      'portrait'
      'suggestions';
  }
}
</style>
