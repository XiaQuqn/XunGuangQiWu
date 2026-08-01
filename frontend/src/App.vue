<template>
  <div id="app-root">
    <router-view />
    <BottomNav />
  </div>
</template>

<script setup>
import BottomNav from './components/BottomNav.vue'
</script>

<style>
#app-root {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  background: #fafdf7;
}
</style>
