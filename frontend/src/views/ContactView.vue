<template>
  <div class="contact-page">
    <!-- Header -->
    <header class="page-header">
      <div class="header-decor">
        <svg viewBox="0 0 40 40" class="leaf-icon" fill="#81c784">
          <path d="M20 2C10 2 2 10 2 20s8 18 18 18 18-8 18-18S30 2 20 2zm0 32c-7.7 0-14-6.3-14-14S12.3 6 20 6s14 6.3 14 14-6.3 14-14 14z"/>
          <path d="M20 6C12.3 6 6 12.3 6 20s6.3 14 14 14V6z" fill="#a5d6a7"/>
        </svg>
        <svg viewBox="0 0 24 24" class="leaf-icon-sm" fill="#a5d6a7">
          <path d="M17 8C8 10 5 9 3 7c0 5 2 11 8 11 5 0 8-4 8-8 0-4-1-5-2-2z"/>
        </svg>
        <h1 class="page-title">联系</h1>
      </div>
      <p class="page-subtitle">关于循光栖物 · 联系我们</p>
    </header>

    <!-- About -->
    <section class="about-section">
      <div class="about-card">
        <h2 class="about-heading">关于循光栖物</h2>
        <p class="about-text">
          循光栖物是一个基于百度智能云植物识别技术的科普教育平台。
          我们希望通过人工智能技术，帮助更多人认识身边的植物世界——从路边的野草到阳台的花卉，
          每一株植物都有它独特的故事和智慧。
        </p>
        <p class="about-text">
          项目名称「循光栖物」源自对自然之美的追寻——光线循着万物栖居，
          而我们循着光，去发现植物的秘密。
        </p>
      </div>
    </section>

    <!-- Features -->
    <section class="features-section">
      <h2 class="features-title">我们的愿景</h2>
      <div class="features-list">
        <div class="feature-item">
          <div class="feature-icon">🌱</div>
          <div class="feature-content">
            <h3>知识普及</h3>
            <p>让植物学知识变得触手可及，人人可学</p>
          </div>
        </div>
        <div class="feature-item">
          <div class="feature-icon">🔬</div>
          <div class="feature-content">
            <h3>AI 赋能</h3>
            <p>借助百度智能云先进的图像识别能力</p>
          </div>
        </div>
        <div class="feature-item">
          <div class="feature-icon">🌍</div>
          <div class="feature-content">
            <h3>生态保护</h3>
            <p>从认识植物开始，唤醒对自然的珍视</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Contact Info -->
    <section class="contact-section">
      <h2 class="contact-title">联系我们</h2>
      <div class="contact-card">
        <div class="contact-row">
          <span class="contact-label">作者</span>
          <span class="contact-value">“循光栖物”团队</span>
        </div>
      </div>
    </section>

    <!-- Source -->
    <section class="source-section">
      <p class="source-text">
        植物识别由百度智能云图像识别 API 提供支持。
        识别结果仅供参考，请以专业植物学资料为准。
      </p>
    </section>
  </div>
</template>

<style scoped>
.contact-page { padding: 0 20px 100px; max-width: 600px; margin: 0 auto; }
.page-header { text-align: center; padding: 48px 0 32px; }
.header-decor { display: flex; align-items: center; justify-content: center; gap: 6px; margin-bottom: 12px; }
.leaf-icon { width: 32px; height: 32px; }
.leaf-icon-sm { width: 22px; height: 22px; margin-top: 6px; }
.page-title { font-size: 2rem; font-weight: 600; color: #2e7d32; margin: 0; letter-spacing: 0.08em; }
.page-subtitle { font-size: 0.9375rem; color: #78909c; margin: 0; }
.about-card { background: #f1f8e9; border-radius: 16px; padding: 24px; }
.about-heading { font-size: 1.125rem; font-weight: 600; color: #2e7d32; margin: 0 0 12px; }
.about-text { font-size: 0.9375rem; line-height: 1.8; color: #555; margin: 0 0 12px; }
.about-text:last-child { margin-bottom: 0; }
.features-section { margin-top: 28px; }
.features-title { font-size: 1.125rem; font-weight: 600; color: #2e7d32; margin: 0 0 16px; text-align: center; }
.features-list { display: flex; flex-direction: column; gap: 12px; }
.feature-item { display: flex; gap: 14px; background: #fff; border: 1px solid #e8f0e4; border-radius: 12px; padding: 18px; align-items: center }
.feature-icon { font-size: 1.5rem; flex-shrink: 0; margin-top: 2px; }
.feature-content { flex: 1; text-align: center; }
.feature-content h3 { font-size: 0.9375rem; font-weight: 600; color: #1a1a1a; margin: 0 0 4px; }
.feature-content p { font-size: 0.8125rem; color: #78909c; margin: 0; line-height: 1.5; }
.contact-section { margin-top: 28px; }
.contact-title { font-size: 1.125rem; font-weight: 600; color: #2e7d32; margin: 0 0 16px; text-align: center; }
.contact-card { background: #fff; border: 1px solid #e8f0e4; border-radius: 12px; overflow: hidden; }
.contact-row { display: flex; justify-content: space-between; align-items: center; padding: 16px 20px; border-bottom: 1px solid #f5faf3; }
.contact-row:last-child { border-bottom: none; }
.contact-label { font-size: 0.8125rem; color: #90a4ae; font-weight: 500; min-width: 48px; }
.contact-value { font-size: 0.875rem; color: #333; text-align: right; }
.contact-value.link { color: #388e3c; text-decoration: none; }
.contact-value.link:hover { text-decoration: underline; }
.source-section { margin-top: 28px; text-align: center; }
.team-row { text-align: center; padding: 24px 20px; } .team-text { font-size: 1rem; color: #333; margin: 0; font-weight: 500; } .source-text { font-size: 0.8125rem; color: #b0bec5; margin: 0; line-height: 1.6; }
</style>
