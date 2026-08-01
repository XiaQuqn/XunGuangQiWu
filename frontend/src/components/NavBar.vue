<template>
  <nav class="navbar">
    <div class="nav-container">
      <router-link to="/" class="nav-logo">循光栖物</router-link>
      <div class="nav-links">
        <a href="#works" class="nav-link">作品</a>
        <a href="#about" class="nav-link">关于</a>
        <a href="#contact" class="nav-link">联系</a>
      </div>
    </div>
  </nav>
</template>

<style scoped>
.navbar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 100;
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid #eaeaea;
}
.nav-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
  height: 64px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.nav-logo {
  font-size: 1.25rem;
  font-weight: 600;
  color: #1a1a1a;
  text-decoration: none;
  letter-spacing: 0.05em;
}
.nav-links {
  display: flex;
  gap: 32px;
}
.nav-link {
  color: #555;
  text-decoration: none;
  font-size: 0.9375rem;
  transition: color 0.2s;
}
.nav-link:hover {
  color: #1a1a1a;
}
</style>
