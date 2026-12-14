<script setup lang="ts">
import { ref } from 'vue'
import type { Suggestion } from '../types/playlist'

defineProps<{
  suggestions: Suggestion[]
  ignored: Suggestion[]
}>()

const emit = defineEmits<{
  ignore: [id: Suggestion['id']]
  restore: [id: Suggestion['id']]
  restoreAll: []
}>()

const current = ref<Suggestion | null>(null)

function open(item: Suggestion) {
  current.value = item
}

function onVisible(visible: boolean) {
  if (!visible) current.value = null
}

function ignoreCurrent() {
  if (!current.value) return
  emit('ignore', current.value.id)
  current.value = null
}
</script>

<template>
  <div class="panel list-panel">
    <p v-if="suggestions.length === 0" class="empty">这几条建议都已忽略。</p>
    <TransitionGroup v-else name="item" tag="ul" class="list">
      <li v-for="item in suggestions" :key="item.id">
        <div>
          <strong>{{ item.title }}</strong>
          <p>{{ item.summary }}</p>
        </div>
        <div class="buttons">
          <el-button class="tm-ghost" size="small" @click="open(item)">查看详情</el-button>
          <el-button class="tm-ghost" size="small" @click="emit('ignore', item.id)">忽略建议</el-button>
        </div>
      </li>
    </TransitionGroup>
    <div v-if="ignored.length" class="ignored">
      <span>已忽略 {{ ignored.length }} 条</span>
      <button v-for="item in ignored" :key="item.id" type="button" @click="emit('restore', item.id)">
        恢复
      </button>
      <button v-if="ignored.length > 1" type="button" @click="emit('restoreAll')">恢复全部</button>
    </div>
  </div>

  <el-dialog
    :model-value="current !== null"
    :title="current?.title || '整理建议'"
    width="560px"
    append-to-body
    @update:model-value="onVisible"
  >
    <ul v-if="current" class="detail-lines">
      <li v-for="(line, index) in current.detailLines" :key="`${current.id}-${index}`">{{ line }}</li>
    </ul>
    <template #footer>
      <el-button class="tm-ghost" @click="current = null">关闭</el-button>
      <el-button class="tm-primary" type="primary" @click="ignoreCurrent">忽略建议</el-button>
    </template>
  </el-dialog>
</template>

<style scoped>
.empty,
.list,
.list p,
.ignored {
  margin: 0;
}

.empty {
  color: var(--text-soft);
}

.list {
  padding: 0;
  list-style: none;
}

.list li {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 16px;
  align-items: center;
  padding: 14px 0;
  border-top: 1px solid var(--line);
}

.list li:first-child {
  border-top: 0;
  padding-top: 0;
}

.list strong {
  font-weight: 620;
}

.list p {
  margin-top: 4px;
  color: var(--text-soft);
  font-size: 13px;
}

.buttons {
  display: flex;
  gap: 8px;
}

.ignored {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 12px;
  align-items: center;
  margin-top: 8px;
  padding-top: 12px;
  border-top: 1px solid var(--line);
  color: var(--text-faint);
  font-size: 13px;
}

.ignored button {
  padding: 0;
  border: 0;
  background: transparent;
  color: var(--brass-strong);
}

.detail-lines {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.detail-lines li {
  line-height: 1.65;
}

.item-enter-active,
.item-leave-active {
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.item-enter-from,
.item-leave-to {
  opacity: 0;
  transform: translateY(-4px);
}
</style>
