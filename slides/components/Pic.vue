<script setup>
// A drawing from pictures/<lang>.json. An element with data-s="3" appears at step 3, data-s="1-3" shows in steps 1 to 3,
// and a group with data-pos="10,20 90,20" moves to its next position at each step. Each step after the first is a click.
import { configs, useSlideContext } from '@slidev/client'
import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import en from '../pictures/en.json'
import th from '../pictures/th.json'

const props = defineProps({ name: { type: String, required: true }, at: { default: '+1' } })
const pic = (configs.htmlAttrs?.lang === 'th' ? th : en)[props.name]
if (!pic) throw new Error(`No picture named ${props.name}`)
const uid = `p${Math.random().toString(36).slice(2, 9)}`
// the same slide can be on the page twice (presenter view), so arrowheads need their own ids
const html = computed(() => pic.html.replace(/id="(\w+)"/g, `id="${uid}$1"`).replace(/url\(#(\w+)\)/g, `url(#${uid}$1)`))
const { $clicksContext: clicks } = useSlideContext()
const root = ref()

function show(step) {
  root.value?.querySelectorAll('[data-s]').forEach((e) => {
    const [a, b] = e.dataset.s.split('-').map(Number)
    e.classList.toggle('off', step < a || step > (b || Infinity))
  })
  root.value?.querySelectorAll('[data-pos]').forEach((e) => {
    const p = e.dataset.pos.trim().split(/\s+/)
    const [x, y] = p[Math.min(step, p.length) - 1].split(',')
    e.style.transform = `translate(${x}px, ${y}px)`
  })
}

onMounted(() => {
  if (!clicks || pic.steps < 2) return show(pic.steps)
  const info = clicks.calculateSince(props.at, pic.steps - 1)
  clicks.register(uid, info)
  watch(() => clicks.current, now => show(info ? Math.max(1, Math.min(pic.steps, now - info.start + 2)) : pic.steps), { immediate: true })
})
onUnmounted(() => clicks?.unregister(uid))
</script>

<template>
  <div ref="root" class="pic" v-html="html" />
</template>
