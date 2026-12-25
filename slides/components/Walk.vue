<script setup>
// A numbered list that shows one line at a time, in step with the drawing above it.
import { useSlideContext } from '@slidev/client'
import { onMounted, ref, watch } from 'vue'

const { $clicksContext: clicks } = useSlideContext()
const root = ref()
onMounted(() => watch(() => clicks.current, (now) => {
  const li = [...root.value.querySelectorAll('li')]
  li.forEach((e, i) => e.classList.toggle('now', i === Math.min(now, li.length - 1)))
}, { immediate: true }))
</script>

<template><div ref="root" class="walk"><slot /></div></template>
