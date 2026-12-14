<script setup lang="ts">
import { computed, ref } from 'vue'
import type { CategoryId, CategoryResult } from '../types/playlist'

const props = defineProps<{
  categories: CategoryResult[]
  duplicateIds: string[]
}>()

const activeId = ref<CategoryId | null>(props.categories.find((item) => item.songs.length > 0)?.id ?? null)
const duplicateSet = computed(() => new Set(props.duplicateIds))
const active = computed(() => props.categories.find((item) => item.id === activeId.value) ?? null)
const overlapCount = computed(() => {
  const counts = new Map<string, number>()
  for (const category of props.categories) {
    for (const item of category.songs) counts.set(item.song.id, (counts.get(item.song.id) ?? 0) + 1)
  }
  return [...counts.values()].filter((count) => count > 1).length
})

function toggle(id: CategoryId) {
  activeId.value = activeId.value === id ? null : id
}
</script>

<template>
  <section id="categories" class="anchor panel category-block">
    <div class="section-copy">
      <h2>AI 智能分类</h2>
      <p>点击场景查看歌曲。列表只包含这次导入的记录。</p>
    </div>
    <div class="board">
      <div class="cats" role="tablist" aria-label="场景分类">
        <button
          v-for="category in categories"
          :id="`tab-${category.id}`"
          :key="category.id"
          type="button"
          role="tab"
          class="cat"
          :class="{ active: activeId === category.id }"
          :aria-selected="activeId === category.id"
          :aria-expanded="activeId === category.id"
          :aria-controls="`panel-${category.id}`"
          @click="toggle(category.id)"
        >
          <span class="name">{{ category.name }}</span>
          <span class="count">{{ category.songs.length }} 首</span>
        </button>
      </div>
      <div class="detail">
        <div v-if="active" :id="`panel-${active.id}`" role="tabpanel" :aria-labelledby="`tab-${active.id}`">
          <h3>{{ active.name }}</h3>
          <p class="desc">{{ active.description }}</p>
          <p class="reason"><span>AI 分类理由</span>{{ active.reason }}</p>
          <p v-if="duplicateIds.length" class="fine">含疑似重复时，同一首歌的多条记录都会列出。</p>
          <p v-if="overlapCount" class="fine">有 {{ overlapCount }} 首歌曲同时出现在多个场景中。</p>
          <p v-if="active.songs.length === 0" class="empty">这个场景里还没有歌曲。</p>
          <ul v-else class="songs">
            <li v-for="item in active.songs" :key="item.song.id">
              <div class="title-row">
                <strong>{{ item.song.songName }}</strong>
                <span v-if="duplicateSet.has(item.song.id)" class="flag">疑似重复</span>
                <span v-if="item.confidence === 'guess'" class="flag warn">待确认</span>
              </div>
              <p>{{ item.song.artist || '歌手未填写' }} · {{ item.song.album || '专辑未填写' }}</p>
            </li>
          </ul>
        </div>
        <p v-else class="empty choose">选择一个场景，查看里面的歌曲和分类理由。</p>
      </div>
    </div>
  </section>
</template>

<style scoped>
.section-copy h2,
.section-copy p,
.desc,
.reason,
.fine,
.empty,
.songs,
.songs p {
  margin: 0;
}

.section-copy h2 {
  font-size: 28px;
  font-weight: 640;
  letter-spacing: 0.02em;
}

.section-copy p,
.fine,
.empty {
  color: var(--text-soft);
  font-size: 13px;
}

.section-copy p {
  margin-top: 4px;
}

.board {
  display: grid;
  grid-template-columns: 210px minmax(0, 1fr);
  min-height: 420px;
  margin-top: 16px;
}

.cats {
  border-right: 1px solid var(--line);
}

.cat {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  width: 100%;
  padding: 14px 14px 12px;
  border: 0;
  border-bottom: 1px solid var(--line);
  background: transparent;
  color: var(--text);
  text-align: left;
}

.cat.active {
  background: rgba(215, 176, 114, 0.08);
  box-shadow: inset 2px 0 0 var(--brass);
}

.name {
  font-size: 16px;
}

.count {
  margin-top: 3px;
  color: var(--text-faint);
  font-size: 12px;
  font-variant-numeric: tabular-nums;
}

.cat.active .count {
  color: var(--brass-strong);
}

.detail {
  min-width: 0;
  padding: 16px 16px 8px;
}

.detail h3 {
  margin: 0;
  font-size: 24px;
}

.desc {
  margin-top: 6px;
  color: var(--text-soft);
  font-size: 13px;
}

.reason {
  margin-top: 12px;
  padding: 10px 12px;
  border-radius: 12px;
  background: rgba(215, 176, 114, 0.08);
  color: var(--text-soft);
  font-size: 13px;
  line-height: 1.65;
}

.reason span {
  display: block;
  margin-bottom: 2px;
  color: var(--brass-strong);
  font-size: 12px;
}

.fine {
  margin-top: 8px;
}

.songs {
  max-height: 360px;
  margin-top: 8px;
  padding: 0;
  overflow: auto;
  list-style: none;
}

.songs li {
  padding: 10px 0;
  border-top: 1px solid var(--line);
}

.title-row {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: center;
}

.title-row strong {
  font-weight: 620;
}

.songs p {
  margin-top: 2px;
  color: var(--text-faint);
  font-size: 13px;
}

.flag {
  padding: 1px 6px;
  border-radius: 999px;
  background: rgba(227, 163, 106, 0.14);
  color: var(--brass-strong);
  font-size: 11px;
}

.flag.warn {
  background: rgba(244, 240, 230, 0.08);
  color: var(--text-soft);
}

.choose {
  padding-top: 28px;
}
</style>
