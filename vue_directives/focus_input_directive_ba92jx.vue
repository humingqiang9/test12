<template>
  <div>
    <h1>Vue Custom Directive Example</h1>
    <input type="text" v-focus v-model="inputValue" placeholder="This input should be focused on mount">
    <p>Input Value: {{ inputValue }}</p>
  </div>
</template>

<script>
export default {
  name: 'FocusInputDirectiveExample',
  data() {
    return {
      inputValue: ''
    }
  },
  directives: {
    focus: {
      mounted(el) {
        el.focus();
      }
    }
  }
}
</script>

<style scoped>
div {
  padding: 20px;
}
input {
  padding: 8px;
  margin: 10px 0;
  border: 1px solid #ccc;
  border-radius: 4px;
}
</style>