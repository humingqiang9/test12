<script setup>
import { ref } from 'vue'

const count = ref(0)
</script>

<template>
  <div class="counter-component">
    <h2>Click Counter</h2>
    <button @click="count++">Clicked {{ count }} times</button>
  </div>
</template>

<style scoped>
.counter-component {
  text-align: center;
  margin-top: 50px;
}

button {
  padding: 10px 20px;
  font-size: 16px;
  cursor: pointer;
}
</style>
