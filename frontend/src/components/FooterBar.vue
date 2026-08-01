<template>
  <footer class="footer" id="contact">
    <div class="footer-container">
      <div class="footer-brand">
        <h3>循光栖物</h3>
        <p>在光影之间，捕捉物的呼吸。</p>
      </div>
      <div class="footer-info">
        <p>联系邮箱：2663626702@qq.com</p>
      </div>
      <div class="footer-bottom">
        <p>&copy; 2026 循光栖物. All rights reserved.</p>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.footer {
  background: #1a1a1a;
  color: #ccc;
  padding: 60px 0 30px;
}
.footer-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
  display: flex;
  flex-direction: column;
  gap: 40px;
}
.footer-brand h3 {
  font-size: 1.5rem;
  font-weight: 600;
  color: #fff;
  margin: 0 0 8px;
}
.footer-brand p {
  font-size: 0.9375rem;
  color: #999;
  margin: 0;
}
.footer-info p {
  font-size: 0.875rem;
  margin: 0;
}
.footer-bottom {
  border-top: 1px solid #333;
  padding-top: 20px;
  text-align: center;
  font-size: 0.8125rem;
  color: #666;
}
.footer-bottom p {
  margin: 0;
}
</style>
