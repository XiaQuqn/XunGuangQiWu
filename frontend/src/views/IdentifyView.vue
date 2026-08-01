<template>
  <div class="identify-page">
    <!-- Hero Header -->
    <header class="page-header">
      <div class="header-decor">
        <svg viewBox="0 0 40 40" class="leaf-icon" fill="#81c784">
          <path d="M20 2C10 2 2 10 2 20s8 18 18 18 18-8 18-18S30 2 20 2zm0 32c-7.7 0-14-6.3-14-14S12.3 6 20 6s14 6.3 14 14-6.3 14-14 14z"/>
          <path d="M20 6C12.3 6 6 12.3 6 20s6.3 14 14 14V6z" fill="#a5d6a7"/>
        </svg>
        <h1 class="page-title">循光栖物</h1>
      </div>
      <p class="page-subtitle">拍一拍 / 选一张植物照片，探索它的秘密</p>
    </header>

    <!-- Upload Area -->
    <section class="upload-section">
      <div
        class="upload-zone"
        :class="{ 'dragover': isDragging, 'has-image': previewUrl }"
        @dragover.prevent="isDragging = true"
        @dragleave="isDragging = false"
        @drop.prevent="handleDrop"
        @click="$refs.fileInput.click()"
      >
        <input
          ref="fileInput"
          type="file"
          accept="image/*"
          hidden
          @change="handleFileChange"
        />

        <template v-if="!previewUrl">
          <div class="upload-icon">
            <svg viewBox="0 0 48 48" width="48" height="48" fill="none" stroke="#81c784" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M24 6v28M12 18l12-12 12 12" />
              <path d="M8 34v6a4 4 0 0 0 4 4h24a4 4 0 0 0 4-4v-6" />
            </svg>
          </div>
          <p class="upload-text">点击或拖拽图片到此处</p>
          <p class="upload-hint">支持 JPG / PNG / WebP</p>
        </template>

        <template v-else>
          <img :src="previewUrl" alt="预览" class="preview-img" />
          <div class="preview-overlay">
            <button class="btn-rechoose" @click.stop="resetUpload">重新选择</button>
          </div>
        </template>
      </div>

      <button
        v-if="previewUrl && !loading && !result"
        class="btn-identify"
        @click="doIdentify"
      >
        <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="btn-icon">
          <circle cx="12" cy="12" r="10" />
          <path d="M12 16v-4M12 8h.01" />
        </svg>
        识别植物
      </button>
    </section>

    <!-- Loading -->
    <section v-if="loading" class="loading-section">
      <div class="loading-spinner">
        <div class="spinner-leaf"></div>
      </div>
      <p class="loading-text">正在识别植物，请稍候…</p>
    </section>

    <!-- Result -->
    <section v-if="result" class="result-section">
      <!-- Confidence Badge -->
      <div class="result-header">
        <div class="confidence-badge">
          <span class="confidence-value">{{ (result.confidence * 100).toFixed(0) }}%</span>
          <span class="confidence-label">匹配度</span>
        </div>
        <div class="plant-title">
          <h2 class="plant-name">{{ result.name }}</h2>
          <p v-if="result.scientificName" class="plant-sci-name">
            <em>{{ result.scientificName }}</em>
          </p>
          <p v-if="result.family" class="plant-family">{{ result.family }}</p>
        </div>
      </div>

      <!-- Mock notice -->
      

      <!-- Description -->
      <div class="result-block">
        <p class="result-desc">{{ result.description }}</p>
      </div>

      <!-- Characteristics -->
      <div v-if="result.characteristics" class="result-block">
        <h3 class="block-title">🌿 特征</h3>
        <ul class="char-list">
          <li v-for="(item, i) in result.characteristics" :key="i">{{ item }}</li>
        </ul>
      </div>

      <!-- Care Guide -->
      <div v-if="result.care" class="result-block">
        <h3 class="block-title">🌱 养护指南</h3>
        <div class="care-grid">
          <div class="care-item">
            <span class="care-label">光照</span>
            <span class="care-value">{{ result.care.light }}</span>
          </div>
          <div class="care-item">
            <span class="care-label">浇水</span>
            <span class="care-value">{{ result.care.water }}</span>
          </div>
          <div class="care-item">
            <span class="care-label">土壤</span>
            <span class="care-value">{{ result.care.soil }}</span>
          </div>
          <div class="care-item">
            <span class="care-label">温度</span>
            <span class="care-value">{{ result.care.temp }}</span>
          </div>
        </div>
      </div>

      <!-- Fun Fact -->
      <div v-if="result.funFact" class="result-block fun-fact">
        <h3 class="block-title">💡 趣味冷知识</h3>
        <p class="fun-fact-text">{{ result.funFact }}</p>
      </div>

      <!-- Mock Notice -->
      <div v-if="result.source === 'mock'" class="result-block mock-fallback">
        <h3 class="block-title">⚠️ 提示</h3>
        <p class="mock-fallback-text">当前网络识别失效，自动退回到模拟数据，请联系管理员</p>
      </div>
      <!-- Try Again -->
      <div class="result-actions">
        <button class="btn-again" @click="resetAll">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <polyline points="23 4 23 10 17 10" />
            <path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10" />
          </svg>
          识别另一株植物
        </button>
      </div>
    </section>

    <!-- Error -->
    <section v-if="error" class="error-section">
      <p class="error-text">{{ error }}</p>
      <button class="btn-again" @click="resetAll">重试</button>
    </section>

    <!-- Bottom Tips -->
    <section class="tips-section">
      <h3 class="tips-title">识别小贴士</h3>
      <div class="tips-grid">
        <div class="tip-card">
          <div class="tip-icon">📷</div>
          <p class="tip-text">拍摄叶片、花朵或果实等特征部位</p>
        </div>
        <div class="tip-card">
          <div class="tip-icon">☀️</div>
          <p class="tip-text">在自然光线下拍摄，避免过暗或过曝</p>
        </div>
        <div class="tip-card">
          <div class="tip-icon">🎯</div>
          <p class="tip-text">让主体尽量居中，背景简洁为佳</p>
        </div>
        <div class="tip-card">
          <div class="tip-icon">🌿</div>
          <p class="tip-text">也可用于多肉、盆栽等园艺植物</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { recognizePlant } from '../services/plantApi.js'

const previewUrl = ref(null)
const isDragging = ref(false)
const loading = ref(false)
const result = ref(null)
const error = ref(null)

function handleFile(file) {
  if (!file || !file.type.startsWith('image/')) {
    error.value = '请选择图片文件'
    return
  }
  error.value = null
  result.value = null
  previewUrl.value = URL.createObjectURL(file)
  window.__currentFile = file
}

function handleFileChange(e) {
  handleFile(e.target.files[0])
}

function handleDrop(e) {
  isDragging.value = false
  handleFile(e.dataTransfer.files[0])
}

function resetUpload() {
  URL.revokeObjectURL(previewUrl.value)
  previewUrl.value = null
}

function resetAll() {
  resetUpload()
  result.value = null
  error.value = null
  loading.value = false
}

async function doIdentify() {
  const file = window.__currentFile
  if (!file) return

  loading.value = true
  error.value = null
  try {
    const plant = await recognizePlant(file)
    result.value = plant
  } catch (e) {
    error.value = e.message || '识别失败，请重试'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.identify-page {
  padding: 0 20px 100px;
  max-width: 600px;
  margin: 0 auto;
}

/* ── Header ── */
.page-header {
  text-align: center;
  padding: 48px 0 32px;
}
.header-decor {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  margin-bottom: 12px;
}
.leaf-icon {
  width: 32px;
  height: 32px;
}
.page-title {
  font-size: 2rem;
  font-weight: 600;
  color: #2e7d32;
  margin: 0;
  letter-spacing: 0.08em;
}
.page-subtitle {
  font-size: 0.9375rem;
  color: #78909c;
  margin: 0;
  line-height: 1.5;
}

/* ── Upload ── */
.upload-section {
  margin-bottom: 24px;
}
.upload-zone {
  border: 2px dashed #c8e6c9;
  border-radius: 16px;
  padding: 40px 20px;
  text-align: center;
  cursor: pointer;
  transition: all 0.25s;
  background: #f1f8e9;
  position: relative;
  overflow: hidden;
}
.upload-zone:hover {
  border-color: #81c784;
  background: #e8f5e9;
}
.upload-zone.dragover {
  border-color: #388e3c;
  background: #c8e6c9;
}
.upload-zone.has-image {
  padding: 0;
  border-color: transparent;
}
.upload-icon {
  margin-bottom: 16px;
}
.upload-text {
  font-size: 1rem;
  font-weight: 500;
  color: #558b2f;
  margin: 0 0 8px;
}
.upload-hint {
  font-size: 0.8125rem;
  color: #a5d6a7;
  margin: 0;
}

.preview-img {
  width: 100%;
  max-height: 340px;
  object-fit: contain;
  display: block;
  background: #e8f5e9;
}
.preview-overlay {
  position: absolute;
  inset: 0;
  background: rgba(0, 0, 0, 0.35);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.25s;
}
.upload-zone:hover .preview-overlay {
  opacity: 1;
}
.btn-rechoose {
  background: rgba(255, 255, 255, 0.9);
  border: none;
  padding: 10px 24px;
  border-radius: 24px;
  font-size: 0.875rem;
  cursor: pointer;
  color: #333;
  font-weight: 500;
  transition: background 0.2s;
}
.btn-rechoose:hover {
  background: #fff;
}

.btn-identify {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  width: 100%;
  margin-top: 16px;
  padding: 14px;
  border: none;
  border-radius: 12px;
  background: linear-gradient(135deg, #43a047, #66bb6a);
  color: #fff;
  font-size: 1.0625rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.25s;
  box-shadow: 0 4px 16px rgba(76, 175, 80, 0.25);
}
.btn-identify:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 24px rgba(76, 175, 80, 0.35);
}
.btn-identify:active {
  transform: translateY(0);
}
.btn-icon {
  width: 20px;
  height: 20px;
}

/* ── Loading ── */
.loading-section {
  text-align: center;
  padding: 32px 0;
}
.loading-spinner {
  display: inline-block;
  width: 48px;
  height: 48px;
  position: relative;
  margin-bottom: 16px;
}
.spinner-leaf {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  border: 3px solid #e8f5e9;
  border-top-color: #43a047;
  animation: spin 0.8s linear infinite;
}
@keyframes spin {
  to { transform: rotate(360deg); }
}
.loading-text {
  font-size: 0.9375rem;
  color: #78909c;
  margin: 0;
}

/* ── Result ── */
.result-section {
  animation: fadeUp 0.4s ease-out;
}
@keyframes fadeUp {
  from { opacity: 0; transform: translateY(16px); }
  to { opacity: 1; transform: translateY(0); }
}

.result-header {
  display: flex;
  gap: 16px;
  align-items: flex-start;
  margin-bottom: 20px;
}
.confidence-badge {
  flex-shrink: 0;
  width: 68px;
  height: 68px;
  border-radius: 50%;
  background: linear-gradient(135deg, #e8f5e9, #c8e6c9);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
.confidence-value {
  font-size: 1.125rem;
  font-weight: 700;
  color: #2e7d32;
  line-height: 1.1;
}
.confidence-label {
  font-size: 0.6875rem;
  color: #81c784;
}
.plant-title {
  flex: 1;
}
.plant-name {
  font-size: 1.5rem;
  font-weight: 600;
  color: #1a1a1a;
  margin: 0 0 4px;
  letter-spacing: 0.02em;
}
.plant-sci-name {
  font-size: 0.875rem;
  color: #81c784;
  margin: 0 0 2px;
}
.plant-family {
  font-size: 0.8125rem;
  color: #90a4ae;
  margin: 0;
}

.result-block {
  background: #fff;
  border: 1px solid #e8f0e4;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 12px;
}
.block-title {
  font-size: 0.9375rem;
  font-weight: 600;
  color: #2e7d32;
  margin: 0 0 12px;
}
.result-desc {
  font-size: 0.9375rem;
  line-height: 1.7;
  color: #555;
  margin: 0;
}

.char-list {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.char-list li {
  padding-left: 20px;
  position: relative;
  font-size: 0.875rem;
  color: #555;
  line-height: 1.5;
}
.char-list li::before {
  content: '•';
  position: absolute;
  left: 4px;
  color: #81c784;
  font-weight: bold;
}

.care-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}
.care-item {
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.care-label {
  font-size: 0.75rem;
  font-weight: 600;
  color: #81c784;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}
.care-value {
  font-size: 0.875rem;
  color: #555;
  line-height: 1.4;
}

.fun-fact {
  background: #fffde7;
  border-color: #fff9c4;
}
.fun-fact .block-title {
  color: #f9a825;
}
.fun-fact-text {
  font-size: 0.875rem;
  line-height: 1.7;
  color: #666;
  margin: 0;
}

.result-actions {
  text-align: center;
  padding: 8px 0 24px;
}
.btn-again {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 10px 24px;
  border: 2px solid #c8e6c9;
  border-radius: 24px;
  background: #fff;
  color: #388e3c;
  font-size: 0.875rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
}
.btn-again:hover {
  background: #f1f8e9;
  border-color: #81c784;
}

/* ── Error ── */
.error-section {
  text-align: center;
  padding: 24px 0;
}
.error-text {
  font-size: 0.9375rem;
  color: #e53935;
  margin: 0 0 16px;
}

/* ── Tips ── */
.tips-section {
  margin-top: 32px;
}
.tips-title {
  font-size: 0.9375rem;
  font-weight: 600;
  color: #2e7d32;
  margin: 0 0 16px;
  text-align: center;
}
.tips-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}
.tip-card {
  background: #f1f8e9;
  border-radius: 12px;
  padding: 16px;
  text-align: center;
}
.tip-icon {
  font-size: 1.5rem;
  margin-bottom: 8px;
}
.tip-text {
  font-size: 0.8125rem;
  color: #555;
  margin: 0;
  line-height: 1.5;
}
</style>
