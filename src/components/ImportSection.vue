<script setup lang="ts">
import { ref } from 'vue'
import type { UploadFile, UploadInstance } from 'element-plus'

defineProps<{
  fileName: string
  songCount: number
  warning: string
  error: string
  busy: boolean
  analyzing: boolean
  analyzed: boolean
}>()

const emit = defineEmits<{
  file: [file: File]
  download: []
  demo: []
  clear: []
  start: []
}>()

const uploadRef = ref<UploadInstance>()

function onChange(uploadFile: UploadFile) {
  if (uploadFile.raw) emit('file', uploadFile.raw)
  uploadRef.value?.clearFiles()
}

function noopRequest() {
  return Promise.resolve()
}
</script>

<template>
  <section id="import" class="anchor panel">
    <div class="intro">
      <h2>导入你的音乐收藏</h2>
      <p>上传歌曲清单，让 AI 帮你分析和整理。</p>
      <p class="meta">表头需要 songName、artist、album。没有文件时可以直接使用演示数据。</p>
    </div>
    <div class="import-grid">
      <el-upload
        ref="uploadRef"
        drag
        action="#"
        accept=".csv,text/csv"
        :auto-upload="false"
        :show-file-list="false"
        :disabled="busy"
        :http-request="noopRequest"
        :on-change="onChange"
      >
        <div class="drop">
          <strong>上传 CSV</strong>
          <span>拖拽到这里，或点击选择文件</span>
        </div>
      </el-upload>
      <div class="file-card">
        <p class="label">导入结果</p>
        <p class="filename" :title="fileName || '还没有选择文件'">{{ fileName || '还没有选择文件' }}</p>
        <p class="count" aria-live="polite">
          <strong :class="{ ready: songCount > 0 }">{{ songCount }}</strong>
          <span>条已导入</span>
        </p>
        <button v-if="songCount > 0" class="clear" type="button" :disabled="busy" @click="emit('clear')">
          清除
        </button>
      </div>
    </div>
    <p v-if="warning" class="warning" role="status">{{ warning }}</p>
    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <div class="actions">
      <div class="side">
        <el-button class="tm-ghost" @click="emit('download')">下载示例 CSV</el-button>
        <el-button class="tm-ghost" :disabled="busy" @click="emit('demo')">使用演示数据</el-button>
      </div>
      <div class="start">
        <el-button
          class="tm-primary"
          type="primary"
          :disabled="songCount === 0 || busy"
          :loading="analyzing"
          @click="emit('start')"
        >
          {{ analyzing ? '分析中' : analyzed ? '重新分析' : '开始分析' }}
        </el-button>
      </div>
    </div>
  </section>
</template>

<style scoped>
.intro h2,
.file-card p,
.warning,
.error {
  margin: 0;
}

.intro h2 {
  font-size: 32px;
  font-weight: 640;
  letter-spacing: 0.02em;
}

.intro p {
  margin: 6px 0 0;
  color: var(--text-soft);
}

.meta {
  color: var(--text-faint);
  font-size: 13px;
}

.import-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.4fr) minmax(240px, 0.8fr);
  gap: 16px;
  margin-top: 18px;
}

.drop {
  display: flex;
  flex-direction: column;
  gap: 4px;
  align-items: center;
  padding: 8px 0;
}

.drop strong {
  font-size: 16px;
  font-weight: 620;
}

.drop span {
  color: var(--text-faint);
  font-size: 13px;
}

.file-card {
  display: flex;
  min-width: 0;
  flex-direction: column;
  justify-content: center;
  padding: 20px 22px;
  border: 1px solid var(--line);
  border-radius: 14px;
  background: rgba(255, 255, 255, 0.02);
}

.label {
  color: var(--text-faint);
  font-size: 12px;
  letter-spacing: 0.06em;
}

.filename {
  margin-top: 8px;
  overflow: hidden;
  font-size: 14px;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.count {
  display: flex;
  gap: 8px;
  align-items: baseline;
  margin-top: 10px;
}

.count strong {
  font-size: 42px;
  font-variant-numeric: tabular-nums;
  font-weight: 620;
  letter-spacing: -0.04em;
  line-height: 1;
}

.count strong.ready {
  color: var(--brass-strong);
}

.count span,
.clear {
  color: var(--text-soft);
  font-size: 13px;
}

.clear {
  margin-top: 8px;
  padding: 0;
  border: 0;
  background: transparent;
  text-decoration: underline;
  text-underline-offset: 3px;
}

.clear:disabled {
  cursor: not-allowed;
  opacity: 0.5;
}

.warning,
.error {
  margin-top: 12px;
  font-size: 13px;
}

.warning {
  color: var(--brass-strong);
}

.error {
  color: var(--danger);
}

.actions {
  display: flex;
  gap: 16px;
  align-items: center;
  justify-content: space-between;
  margin-top: 16px;
}

.side,
.start {
  display: flex;
  gap: 8px;
  align-items: center;
}

:deep(.el-button) {
  margin-left: 0;
}

:deep(.el-upload) {
  width: 100%;
}

:deep(.el-upload-dragger) {
  width: 100%;
  height: auto;
  min-height: 168px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 36px 16px;
  border: 1px dashed rgba(244, 240, 230, 0.18);
  border-radius: 14px;
  background: transparent;
}

:deep(.el-upload-dragger:hover),
:deep(.el-upload-dragger.is-dragover) {
  border-color: var(--brass);
  background: rgba(215, 176, 114, 0.06);
}

:deep(.el-upload.is-disabled .el-upload-dragger) {
  cursor: not-allowed;
  opacity: 0.55;
}
</style>
