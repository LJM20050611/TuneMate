<script setup lang="ts">
defineProps<{
  total: number
  artistCount: number
  duplicateRecordCount: number
  duplicateGroupCount: number
  categoryCount: number
}>()
</script>

<template>
  <div class="stats" role="list">
    <div role="listitem">
      <strong>{{ total }}</strong>
      <span>歌曲总数</span>
      <em>本次导入</em>
    </div>
    <div role="listitem">
      <strong>{{ artistCount }}</strong>
      <span>歌手数量</span>
      <em>已填写名字</em>
    </div>
    <div role="listitem">
      <strong>{{ duplicateRecordCount }}</strong>
      <span>疑似重复记录</span>
      <em>{{ duplicateGroupCount > 0 ? `${duplicateGroupCount} 组` : '未发现' }}</em>
    </div>
    <div role="listitem">
      <strong>{{ categoryCount }}</strong>
      <span>AI 推荐分类</span>
      <em>有歌曲的场景</em>
    </div>
  </div>
</template>

<style scoped>
.stats {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  overflow: hidden;
  border: 1px solid var(--line);
  border-radius: 16px;
  background: var(--bg-raised);
}

.stats div {
  padding: 16px 18px 14px;
}

.stats div + div {
  box-shadow: inset 1px 0 0 var(--line);
}

strong,
span,
em {
  display: block;
}

strong {
  font-size: 36px;
  font-variant-numeric: tabular-nums;
  font-weight: 620;
  letter-spacing: -0.04em;
  line-height: 1;
}

span {
  margin-top: 8px;
  color: var(--text-soft);
  font-size: 13px;
}

em {
  margin-top: 2px;
  color: var(--text-faint);
  font-size: 12px;
  font-style: normal;
}
</style>
