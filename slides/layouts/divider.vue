<script setup>
defineProps({ n: { type: [String, Number], default: '' } })
</script>
<template><div class="slidev-layout navy divider"><div class="numeral">{{ n }}</div><div><slot /></div></div></template>
