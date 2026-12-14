<script setup lang="ts">
defineProps<{
  loading: boolean
  step: number
  error: string
}>()

const steps = ['整理曲目字段', '查找重复记录', '按场景归类', '生成整理建议']

function stateOf(index: number, step: number) {
  if (index < step) return 'done'
  if (index === step) return 'current'
  return 'wait'
}
</script>

<template>
  <section id="analysis" class="anchor panel" :aria-busy="loading">
    <header class="head">
      <div>
        <h2>歌单分析</h2>
        <p>{{ loading ? '正在本地模拟分析，歌曲清单不会上传。' : '导入歌曲后点击「开始分析」。' }}</p>
      </div>
      <span v-if="loading" class="spinner" aria-hidden="true"></span>
    </header>
    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <ol v-if="loading" class="steps">
      <li v-for="(label, index) in steps" :key="label" :data-state="stateOf(index, step)">
        <span>0{{ index + 1 }}</span>
        {{ label }}
      </li>
    </ol>
    <p v-else-if="!error" class="idle">完成后会在这里显示歌曲统计、歌单画像、场景分类和整理建议。</p>
  </section>
</template>

<style scoped>
.head {
  display: flex;
  gap: 16px;
  align-items: center;
  justify-content: space-between;
}

h2,
p {
  margin: 0;
}

h2 {
  font-size: 28px;
  font-weight: 640;
  letter-spacing: 0.02em;
}

.head p,
.idle {
  margin-top: 8px;
  color: var(--text-soft);
}

.idle {
  display: grid;
  flex: 1;
  place-items: center;
  min-height: 180px;
  margin-top: 22px;
  padding: 32px;
  border: 1px dashed var(--line-strong);
  border-radius: 14px;
  background: rgba(244, 240, 230, 0.03);
  text-align: center;
}

.error {
  margin: 14px 0 0;
  color: var(--danger);
}

.steps {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
  margin: 18px 0 0;
  padding: 0;
  list-style: none;
}

.steps li {
  padding: 16px;
  border-radius: 12px;
  background: rgba(255, 255, 255, 0.02);
  color: var(--text-faint);
}

.steps li span {
  display: block;
  margin-bottom: 4px;
  font-size: 12px;
  font-variant-numeric: tabular-nums;
}

.steps li[data-state='current'] {
  color: var(--brass-strong);
  background: rgba(215, 176, 114, 0.1);
}

.steps li[data-state='done'] {
  color: var(--sage);
}

.panel {
  display: flex;
  flex-direction: column;
}

.spinner {
  width: 16px;
  height: 16px;
  border: 2px solid rgba(215, 176, 114, 0.25);
  border-top-color: var(--brass);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}
</style>
