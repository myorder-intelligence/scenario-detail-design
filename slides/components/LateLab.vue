<script setup>
// The class picks delivery times; the slide says which group each one is in and what is still missing.
// Rule: late when delivered after Thursday 23:59:59 (data sets TD-SC-03-1, 03-2, 06-1 and 06-2).
import { configs } from '@slidev/client'
import { computed, ref } from 'vue'

const th = configs.htmlAttrs?.lang === 'th'
const t = th
  ? { days: ['พ.', 'พฤ.', 'ศ.'], due: 'ครบกำหนด พฤ. 23:59:59', ok: 'ทัน', late: 'ช้า', hours: 'ชั่วโมง', hour: 'ชั่วโมง', add: 'เลือกเวลานี้', clear: 'เริ่มใหม่',
      need: ['ทันกำหนดแบบทั่วไป', 'บนขีดจำกัดพอดี', 'เลยขีดหนึ่งวินาที', 'ช้าแบบทั่วไป'], same: 'ซ้ำกลุ่มเดิม ไม่พิสูจน์อะไรเพิ่ม', done: 'ครบสองกลุ่ม และสองฝั่งของขีดจำกัด', range: 'เวลาส่งถึง' }
  : { days: ['Wed', 'Thu', 'Fri'], due: 'Deadline Thu 23:59:59', ok: 'on time', late: 'late', hours: 'hours', hour: 'hour', add: 'Pick this time', clear: 'Start again',
      need: ['A normal on-time value', 'Exactly on the limit', 'One second past it', 'A normal late value'], same: 'Same group again: proves nothing new', done: 'Both groups and both sides of the limit', range: 'Delivery time' }
const DAY = 86400, DUE = 2 * DAY - 1, MAX = 3 * DAY - 1 // seconds since Wednesday 00:00:00
const at = ref(DUE - 9 * 3600)
const picks = ref([])
const clock = s => `${t.days[Math.floor(s / DAY)]} ${new Date(s * 1000).toISOString().slice(11, 19)}`
const group = s => (s === DUE ? 1 : s === DUE + 1 ? 2 : s < DUE ? 0 : 3)
const late = computed(() => at.value > DUE)
const hours = computed(() => { const h = Math.round((at.value - DUE) / 36) / 100; return h === 0 ? '0.0' : String(h) })
const have = computed(() => new Set(picks.value.map(group)))
// true when the newest pick is in a group that an earlier pick already covers
const again = computed(() => { const g = picks.value.map(group); return g.indexOf(g.at(-1)) < g.length - 1 })
const x = s => `${100 * s / MAX}%`
const move = d => { at.value = Math.max(0, Math.min(MAX, at.value + d)) }
const pick = () => { if (!picks.value.includes(at.value)) picks.value.push(at.value) }
const blur = e => e.target.blur() // give the arrow keys back to the slides
</script>

<template>
  <div class="lab" @click="blur">
    <div class="now" :class="{ late }"><b>{{ clock(at) }}</b><span>{{ late ? `${t.late} · ${hours} ${hours === '1' ? t.hour : t.hours}` : t.ok }}</span></div>
    <div class="line">
      <div class="good" :style="{ width: x(DUE) }" /><div class="bad" :style="{ left: x(DUE) }" />
      <i v-for="p in picks" :key="p" class="dot" :style="{ left: x(p) }" />
      <span class="due" :style="{ left: x(DUE) }">{{ t.due }}</span>
      <input v-model.number="at" type="range" min="0" :max="MAX" step="1" :aria-label="t.range" @change="blur">
    </div>
    <div class="keys">
      <button @click="move(-3600)">−1 h</button><button @click="move(-1)">−1 s</button><button @click="move(1)">+1 s</button><button @click="move(3600)">+1 h</button>
      <button class="main" @click="pick">{{ t.add }}</button><button @click="picks = []">{{ t.clear }}</button>
    </div>
    <ul><li v-for="(n, i) in t.need" :key="n" :class="{ on: have.has(i) }">{{ n }}</li></ul>
    <p class="say">{{ again ? t.same : have.size === 4 ? t.done : '' }}&nbsp;</p>
  </div>
</template>
