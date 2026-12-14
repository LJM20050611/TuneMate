<script setup lang="ts">
import { computed } from 'vue'
import type { Portrait } from '../types/playlist'

const props = defineProps<{
  portrait: Portrait
}>()

const maxCount = computed(() => Math.max(...props.portrait.artists.map((item) => item.count), 1))
</script>

<template>
  <section class="portrait panel">
    <h3>歌单画像</h3>
    <p class="lead">歌曲数和歌手分布来自导入字段。风格与场景偏好会标明是 AI 推测。</p>

    <div class="block">
      <h4>歌曲收藏特点</h4>
      <p v-for="(trait, index) in portrait.traits" :key="index" class="trait">{{ trait }}</p>
    </div>

    <div class="block">
      <h4>歌手分布</h4>
      <p v-if="portrait.artists.length === 0" class="note">没有可统计的歌手。</p>
      <ul v-else class="bars">
        <li v-for="artist in portrait.artists" :key="artist.name">
          <div class="bar-label">
            <span>{{ artist.name }}</span>
            <span>{{ artist.count }} 条 · {{ Math.round(artist.ratio * 100) }}%</span>
          </div>
          <div class="track">
            <span class="fill" :style="{ width: `${(artist.count / maxCount) * 100}%` }"></span>
          </div>
        </li>
      </ul>
    </div>

    <div class="block">
      <h4>可能的音乐风格 <span class="spec">AI 推测</span></h4>
      <div v-if="portrait.styles.labels.length" class="labels">
        <span v-for="label in portrait.styles.labels" :key="label">{{ label }}</span>
      </div>
      <p class="note">{{ portrait.styles.note }}</p>
    </div>

    <div class="block">
      <h4>场景偏好 <span class="spec">AI 推测</span></h4>
      <ul v-if="portrait.scenes.items.length" class="scenes">
        <li v-for="item in portrait.scenes.items" :key="item.name">
          <span>{{ item.name }}</span>
          <strong>{{ item.count }}</strong>
        </li>
      </ul>
      <p class="note">{{ portrait.scenes.note }}</p>
    </div>
  </section>
</template>

<style scoped>
h3,
h4,
p,
ul {
  margin: 0;
}

h3 {
  font-size: 18px;
  font-weight: 620;
}

.lead,
.note,
.trait {
  color: var(--text-soft);
  font-size: 13px;
  line-height: 1.65;
}

.lead {
  margin-top: 6px;
}

.block {
  margin-top: 16px;
}

h4 {
  margin-bottom: 8px;
  font-size: 13px;
  font-weight: 620;
}

.trait + .trait {
  margin-top: 6px;
}

.spec {
  margin-left: 6px;
  padding: 1px 6px;
  border-radius: 999px;
  background: rgba(215, 176, 114, 0.12);
  color: var(--brass-strong);
  font-size: 11px;
  font-weight: 560;
  vertical-align: 1px;
}

.bars,
.scenes {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 0;
  list-style: none;
}

.bar-label,
.scenes li {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  color: var(--text-soft);
  font-size: 13px;
}

.track {
  height: 4px;
  margin-top: 5px;
  overflow: hidden;
  border-radius: 99px;
  background: rgba(244, 240, 230, 0.08);
}

.fill {
  display: block;
  height: 100%;
  border-radius: inherit;
  background: var(--brass);
}

.labels {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 8px;
}

.labels span {
  padding: 3px 8px;
  border: 1px solid var(--line-strong);
  border-radius: 999px;
  color: var(--text);
  font-size: 12px;
}

.scenes {
  margin-bottom: 8px;
}

.scenes strong {
  font-variant-numeric: tabular-nums;
  font-weight: 600;
}
</style>
