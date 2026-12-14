<script setup lang="ts">
import type { SectionId } from '../types/playlist'

defineProps<{
  active: SectionId
}>()

const emit = defineEmits<{
  navigate: [target: SectionId]
}>()

const links: Array<{ id: SectionId; label: string }> = [
  { id: 'import', label: '导入' },
  { id: 'analysis', label: '分析' },
  { id: 'categories', label: '分类' },
  { id: 'suggestions', label: '建议' },
]
</script>

<template>
  <header class="header">
    <div class="inner">
      <button class="brand" type="button" @click="emit('navigate', 'import')">
        <svg class="mark" viewBox="0 0 32 32" aria-hidden="true">
          <rect x="5" y="14" width="4" height="12" rx="2" />
          <rect x="14" y="7" width="4" height="19" rx="2" />
          <rect x="23" y="11" width="4" height="15" rx="2" />
        </svg>
        <span class="brand-text">
          <span class="en">TuneMate</span>
          <span class="zh">AI 歌单整理管家</span>
        </span>
      </button>
      <p class="slogan">让 AI 帮你整理音乐收藏</p>
      <nav class="nav" aria-label="页面导航">
        <button
          v-for="item in links"
          :key="item.id"
          type="button"
          :class="{ active: active === item.id }"
          @click="emit('navigate', item.id)"
        >
          {{ item.label }}
        </button>
      </nav>
      <div class="tools">
        <span class="mode">演示模式</span>
        <el-popover placement="bottom-end" :width="240" trigger="click">
          <template #reference>
            <button class="avatar" type="button" aria-label="查看访客说明">访</button>
          </template>
          <div class="who">
            <strong>访客</strong>
            <p>这是头像占位。演示不会登录 QQ 音乐，也不会读取平台账号。</p>
          </div>
        </el-popover>
      </div>
    </div>
  </header>
</template>

<style scoped>
.header {
  position: sticky;
  top: 0;
  z-index: 20;
  background: rgba(14, 15, 18, 0.92);
  border-bottom: 1px solid var(--line);
  backdrop-filter: blur(16px);
}

.inner {
  width: var(--shell);
  margin: 0 auto;
  min-height: 76px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 12px 28px;
  padding: 14px 0;
}

.brand {
  display: flex;
  flex: none;
  align-items: center;
  gap: 10px;
  padding: 0;
  border: 0;
  background: transparent;
  color: inherit;
  text-align: left;
}

.mark {
  width: 30px;
  height: 30px;
  fill: var(--brass);
}

.brand-text {
  display: flex;
  flex-direction: column;
  line-height: 1.15;
}

.en {
  font-family: Palatino Linotype, Palatino, Georgia, serif;
  font-size: 22px;
  letter-spacing: 0.01em;
}

.zh {
  margin-top: 2px;
  color: var(--text-faint);
  font-size: 12px;
}

.slogan {
  flex: 1 1 180px;
  min-width: 140px;
  margin: 0;
  overflow: hidden;
  color: var(--text-soft);
  font-size: 14px;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.nav {
  display: flex;
  flex: none;
  gap: 4px;
  margin-left: auto;
}

.nav button {
  border: 0;
  border-radius: 999px;
  padding: 8px 14px;
  background: transparent;
  color: var(--text-soft);
  white-space: nowrap;
}

.nav button.active,
.nav button:hover {
  background: rgba(244, 240, 230, 0.06);
  color: var(--text);
}

.tools {
  display: flex;
  flex: none;
  align-items: center;
  gap: 10px;
}

.mode {
  padding: 5px 10px;
  border: 1px solid rgba(215, 176, 114, 0.4);
  border-radius: 999px;
  color: var(--brass-strong);
  font-size: 12px;
  letter-spacing: 0.04em;
  white-space: nowrap;
}

.avatar {
  width: 36px;
  height: 36px;
  border: 1px solid var(--line-strong);
  border-radius: 50%;
  background: #2a261f;
  color: var(--brass-strong);
}

.who strong {
  display: block;
  margin-bottom: 6px;
}

.who p {
  margin: 0;
  color: var(--text-soft);
  font-size: 13px;
  line-height: 1.6;
}
</style>
