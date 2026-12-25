<script setup>
import { configs } from '@slidev/client'
import { computed, onUnmounted, ref } from 'vue'

const props = defineProps({ minutes: { type: Number, default: 20 } })
const th = configs.htmlAttrs?.lang === 'th'
const left = ref(props.minutes * 60)
const id = ref(0)
let end = 0
const text = computed(() => `${String(Math.floor(left.value / 60)).padStart(2, '0')}:${String(left.value % 60).padStart(2, '0')}`)
function stop() { clearInterval(id.value); id.value = 0 }
function toggle(e) {
  e.currentTarget.blur() // give the arrow keys back to the slides
  if (id.value) return stop()
  if (!left.value) left.value = props.minutes * 60
  end = Date.now() + left.value * 1000
  id.value = setInterval(() => { left.value = Math.max(0, Math.round((end - Date.now()) / 1000)); if (!left.value) stop() }, 250)
}
onUnmounted(stop)
</script>

<template><button class="timer" :class="{ over: !left }" @click="toggle"><b>{{ text }}</b><span>{{ id ? (th ? 'หยุด' : 'Pause') : (th ? 'เริ่มจับเวลา' : 'Start') }}</span></button></template>
