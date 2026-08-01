<template>
  <main>
    <!-- Hero -->
    <section class="hero">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <h1>循光栖物</h1>
        <p>在光影之间，捕捉物的呼吸</p>
      </div>
    </section>

    <!-- Works -->
    <section class="works" id="works">
      <div class="section-container">
        <h2 class="section-title">作品</h2>
        <p class="section-subtitle">光与物的对话</p>
        <div class="works-grid">
          <div v-for="i in 6" :key="i" class="work-card">
            <div class="work-placeholder">
              <span>{{ i }}</span>
            </div>
            <div class="work-info">
              <h3>作品 {{ i }}</h3>
              <p>光影实验 · 数字影像</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- About -->
    <section class="about" id="about">
      <div class="section-container">
        <h2 class="section-title">关于</h2>
        <p class="section-subtitle">About</p>
        <div class="about-content">
          <p>
            「循光栖物」是一个以光影与物质为媒介的创作项目。我们关注光线如何在物体表面流转、折射、漫射，
            以及这些光学现象如何塑造我们对物质世界的感知。通过摄影与数字艺术，我们记录那些日常中被忽略的光影瞬间。
          </p>
        </div>
      </div>
    </section>
  </main>
</template>

<style scoped>
.hero {
  position: relative;
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}
.hero-bg {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
  z-index: -2;
}
.hero-bg::after {
  content: '';
  position: absolute;
  inset: 0;
  background: radial-gradient(ellipse at 30% 50%, rgba(255, 200, 100, 0.15) 0%, transparent 60%),
              radial-gradient(ellipse at 70% 50%, rgba(100, 200, 255, 0.1) 0%, transparent 60%);
  z-index: -1;
}
.hero-content {
  text-align: center;
  color: #fff;
  padding: 0 24px;
}
.hero-content h1 {
  font-size: 4rem;
  font-weight: 200;
  letter-spacing: 0.15em;
  margin: 0 0 20px;
}
.hero-content p {
  font-size: 1.125rem;
  font-weight: 300;
  color: rgba(255, 255, 255, 0.6);
  letter-spacing: 0.1em;
  margin: 0;
}

.section-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 100px 24px;
}
.section-title {
  font-size: 2.5rem;
  font-weight: 300;
  text-align: center;
  margin: 0 0 8px;
  letter-spacing: 0.1em;
  color: #1a1a1a;
}
.section-subtitle {
  text-align: center;
  color: #999;
  font-size: 0.875rem;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  margin: 0 0 60px;
}

.works-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}
.work-card {
  background: #f8f8f8;
  border-radius: 4px;
  overflow: hidden;
  transition: transform 0.3s, box-shadow 0.3s;
  cursor: pointer;
}
.work-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.08);
}
.work-placeholder {
  aspect-ratio: 4 / 3;
  background: linear-gradient(135deg, #e8e8e8 0%, #f5f5f5 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #bbb;
  font-size: 2rem;
  font-weight: 200;
}
.work-info {
  padding: 20px;
}
.work-info h3 {
  font-size: 1rem;
  font-weight: 500;
  margin: 0 0 4px;
  color: #1a1a1a;
}
.work-info p {
  font-size: 0.8125rem;
  color: #999;
  margin: 0;
}

.about {
  background: #fafafa;
}
.about-content {
  max-width: 700px;
  margin: 0 auto;
}
.about-content p {
  font-size: 1rem;
  line-height: 1.8;
  color: #555;
  text-align: center;
}

@media (max-width: 768px) {
  .hero-content h1 {
    font-size: 2.5rem;
  }
  .works-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
@media (max-width: 480px) {
  .works-grid {
    grid-template-columns: 1fr;
  }
}
</style>
