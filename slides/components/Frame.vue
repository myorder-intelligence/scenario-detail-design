<script setup>
// What every teaching slide shares: section name and level on top, source and page number at the foot, progress line.
import { configs, useSlideContext } from '@slidev/client'
import { computed } from 'vue'

const { $frontmatter: fm, $page, $nav } = useSlideContext()
const th = configs.htmlAttrs?.lang === 'th'
const names = th ? { c: 'แนวคิด', p: 'หลักการ', d: 'วิธีปฏิบัติ', f: 'คาดการณ์' } : { c: 'Concept', p: 'Principle', d: 'Practice', f: 'Forecast' }
// in `foot`, [text](url) becomes a link
const foot = computed(() => (fm.foot || '')
  .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>'))
</script>

<template>
  <div class="frame">
    <p v-if="fm.sec" class="kicker">{{ fm.sec }}<span v-if="fm.lv" class="level" :class="fm.lv">{{ names[fm.lv] }}</span></p>
    <slot />
    <div class="foot"><span v-html="foot" /><span>{{ $page }}</span></div>
    <div class="progress" :style="{ width: `${100 * $page / $nav.total}%` }" />
  </div>
</template>
