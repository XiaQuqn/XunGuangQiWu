# AI 提示词 — 方案二：AI 植物医生 + 养护管家

> 将以下全部内容粘贴给 AI 编程助手（如 Codex / Copilot Chat / Cursor），它将据此在现有项目上实现完整功能。

---

## 一、项目背景

你正在为一个名为「循光栖物」的植物拍照识别网站添加新功能。这是一个面向商赛/大学生创新创业比赛的项目，团队来自山东农业大学。现有技术栈：

- **前端**：Vue 3 + Vite + Vue Router，组件在 `frontend/src/views/` 和 `frontend/src/components/`
- **后端**：Django 6.0 + SimpleUI，API 在 `core/views.py`，路由在 `core/urls.py`
- **数据库**：SQLite（`db.sqlite3`）
- **包管理**：pnpm（前端）/ pip（后端）
- **现有页面**：`/identify`（植物识别）、`/contact`（关于/联系）
- **现有识别能力**：通过百度智能云植物识别 API，返回植物名、学名、科属、置信度、描述、特征、养护指南、趣味知识
- **底部导航**：`BottomNav.vue`，当前只有「识别」和「联系我们」两个 tab
- **设计风格**：绿色系（主色 #388e3c、辅色 #81c784、背景 #fafdf7），卡片圆角 12px，底部固定导航，移动端优先（max-width 600px）

## 二、你要实现的功能（三个模块）

### 模块 1：植物病害识别（AI 植物医生）

用户上传植物叶片/茎秆的特写照片，系统调用百度「植物病虫害识别」API，返回病害信息和防治建议。

**API 信息**：
- 百度接口地址：`https://aip.baidubce.com/rest/2.0/image-classify/v1/plant_disease`（通过 `/baidu-proxy` 代理，与现有植物识别同一个代理配置）
- 鉴权方式与现有 `plantApi.js` 中的 `getBaiduToken()` 完全一致，复用同一对 API Key / Secret Key
- 请求方式：POST，Content-Type: application/x-www-form-urlencoded，参数 `image`（base64，不含 data URI 前缀）
- 返回结构：`result` 数组，每项含 `name`（病害名）、`score`（置信度）、`description`（描述）、`treatment`（防治方法）

**前端页面 `/diagnose`**：
- 页面标题：「植物医生」，副标题：「拍一拍叶片，诊断植物健康状况」
- 上传区域：与现有 `IdentifyView.vue` 的 upload-zone 完全相同的交互（点击选择、拖拽上传、预览、重新选择）
- 识别按钮：绿色渐变按钮，文字「诊断病害」
- 加载状态：spinner + 「正在分析叶片状况…」
- 结果展示：
  - 顶部：病害名称 + 置信度百分比（与现有 confidence-badge 样式一致）
  - 「病害描述」卡片：展示 description
  - 「防治建议」卡片：展示 treatment，如果 API 返回的是数组则逐条列出
  - 「识别另一张」按钮
- 底部提示区：3 个拍摄小贴士卡片（与 IdentifyView 的 tips-grid 样式一致），内容围绕病害拍摄技巧

**后端**：在 `core/views.py` 新增 `diagnose_disease(request)` 视图，接收前端 POST 的 base64 图片，调用百度病虫害 API，返回解析后的 JSON。在 `core/urls.py` 注册 `path('diagnose/', views.diagnose_disease)`。

### 模块 2：我的植物管家（养护管理）

用户可以将植物添加到自己的「养护列表」，系统根据植物特性自动生成浇水、施肥、换盆的提醒计划。

**用户标识方案**：不建用户系统。首次访问时前端生成一个 UUID 存入 `localStorage`（key: `xunqi_device_id`），之后所有 API 请求在 Header 中携带 `X-Device-ID: <uuid>`。后端通过这个 ID 区分不同用户的数据。

**Django 数据模型**（在 `core/models.py` 中创建，然后 `makemigrations` + `migrate`）：

```python
class Plant(models.Model):
    """用户养护的植物"""
    device_id = models.CharField(max_length=64, db_index=True)  # 设备标识
    name = models.CharField(max_length=100)                       # 植物名称（用户可自定义昵称）
    species = models.CharField(max_length=200, blank=True)        # 学名/品种
    image = models.ImageField(upload_to='plants/', blank=True, null=True)  # 植物照片
    date_added = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)                          # 备注

    # 养护参数（前端根据识别结果自动填充，用户可修改）
    water_interval_days = models.IntegerField(default=7)          # 浇水间隔天数
    fertilize_interval_days = models.IntegerField(default=30)     # 施肥间隔天数
    last_watered = models.DateField(null=True, blank=True)        # 上次浇水日期
    last_fertilized = models.DateField(null=True, blank=True)     # 上次施肥日期
    last_repotted = models.DateField(null=True, blank=True)       # 上次换盆日期

    class Meta:
        ordering = ['-date_added']

class CareLog(models.Model):
    """养护记录"""
    CARE_TYPES = [
        ('water', '浇水'),
        ('fertilize', '施肥'),
        ('repot', '换盆'),
        ('prune', '修剪'),
        ('photo', '拍照记录'),
    ]
    plant = models.ForeignKey(Plant, on_delete=models.CASCADE, related_name='care_logs')
    device_id = models.CharField(max_length=64, db_index=True)
    care_type = models.CharField(max_length=20, choices=CARE_TYPES)
    note = models.TextField(blank=True)
    image = models.ImageField(upload_to='care_logs/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
```

**后端 API**（全部在 `core/views.py`，路由注册到 `core/urls.py`）：

| 方法 | 路径 | 功能 | 请求体 | 响应 |
|------|------|------|--------|------|
| GET | `/api/plants/` | 获取当前设备的所有植物 | — | `{plants: [...]}` |
| POST | `/api/plants/` | 添加植物 | `{name, species?, water_interval_days?, fertilize_interval_days?, notes?}` | `{plant: {...}}` |
| PUT | `/api/plants/<id>/` | 更新植物信息 | 同上 | `{plant: {...}}` |
| DELETE | `/api/plants/<id>/` | 删除植物 | — | `{ok: true}` |
| POST | `/api/plants/<id>/care/` | 记录养护操作 | `{care_type, note?, image?}` | `{log: {...}, plant: {...}}` |
| GET | `/api/plants/<id>/logs/` | 获取某植物的养护记录 | — | `{logs: [...]}` |
| GET | `/api/plants/<id>/status/` | 获取养护状态（距下次浇水/施肥还有几天，是否已过期） | — | `{water: {days_until: 2, overdue: false}, fertilize: {...}}` |

每个视图都从请求头 `X-Device-ID` 读取设备 ID 并过滤数据。

**前端页面 `/garden`（我的花园）**：
- 页面标题：「我的花园」，副标题：「照料你的每一株绿色伙伴」
- 空状态（无植物时）：居中插画图标 + 「还没有植物，去识别一株吧」+ 跳转按钮
- 植物列表：卡片式布局，每张卡片显示：
  - 左侧：植物照片（无照片时显示默认绿叶图标）
  - 右侧：植物名称、学名（小字灰色）
  - 底部养护状态条：
    - 浇水状态：图标 + 「X 天后浇水」或「已逾期 X 天」（逾期时文字变红 #e53935）
    - 施肥状态：同上
  - 操作按钮行：「浇水」「施肥」「详情」三个小按钮
- 点击「浇水」按钮：立即记录一次浇水，更新 `last_watered`，按钮短暂变为「已浇水 ✓」
- 点击「详情」：进入植物详情页（见模块 3）
- 右上角「+ 添加植物」按钮：弹出表单（名称必填、学名选填、浇水/施肥间隔天数选填、备注选填）
- 点击植物卡片也可进入详情页

**前端页面 `/identify` 增强**：
- 在现有识别结果页底部、「识别另一株植物」按钮上方，新增一个「加入我的花园」按钮
- 点击后：将当前识别结果（植物名、学名、养护参数）自动填充到添加植物表单，调用 POST `/api/plants/` 创建
- 成功后按钮变为「已加入花园 ✓」，并提示「可在我的花园中查看」

### 模块 3：植物详情页 + 养护时间轴

**前端页面 `/garden/:id`**：
- 顶部：植物大图（无图时显示绿色渐变占位图 + 植物名首字）
- 基本信息区：名称、学名、添加日期、备注
- 「养护参数」卡片：浇水间隔 X 天、施肥间隔 X 天（可编辑，点击弹出修改框）
- 「养护状态」卡片：
  - 浇水：进度条或环形图展示，下方文字「距上次浇水已过 X 天，Y 天后需要浇水」
  - 施肥：同上
  - 换盆：显示上次换盆日期
- 「养护时间轴」：垂直时间轴，每条记录显示：
  - 类型图标（💧浇水 / 🌿施肥 / 🪴换盆 / ✂️修剪 / 📷拍照）
  - 日期时间
  - 备注文字
  - 照片缩略图（如有）
- 底部操作栏：固定底部一排按钮——「浇水」「施肥」「修剪」「拍照记录」
- 点击「拍照记录」：弹出文件选择，上传照片并添加备注，作为一条 `photo` 类型的 CareLog

## 三、路由与导航更新

**路由**（`frontend/src/router/index.js`）：
```javascript
const routes = [
  { path: '/', redirect: '/identify' },
  { path: '/identify', name: 'Identify', component: IdentifyView },
  { path: '/diagnose', name: 'Diagnose', component: DiagnoseView },
  { path: '/garden', name: 'Garden', component: GardenView },
  { path: '/garden/:id', name: 'PlantDetail', component: PlantDetailView },
  { path: '/contact', name: 'Contact', component: ContactView },
]
```

**底部导航**（`BottomNav.vue`）：更新为 4 个 tab，从左到右：
1. 「识别」→ `/identify`（相机图标，现有）
2. 「医生」→ `/diagnose`（十字/盾牌图标）
3. 「花园」→ `/garden`（叶子/花盆图标）
4. 「联系」→ `/contact`（信封图标，现有）

## 四、文件清单

**需要创建的新文件**：
- `frontend/src/views/DiagnoseView.vue` — 病害识别页
- `frontend/src/views/GardenView.vue` — 我的花园（植物列表）
- `frontend/src/views/PlantDetailView.vue` — 植物详情 + 养护时间轴
- `frontend/src/services/gardenApi.js` — 花园相关 API 请求（封装 axios 调用，自动携带 X-Device-ID）
- `frontend/src/services/diagnoseApi.js` — 病害识别 API 请求

**需要修改的现有文件**：
- `frontend/src/router/index.js` — 添加 3 条新路由
- `frontend/src/components/BottomNav.vue` — 更新为 4 tab
- `frontend/src/views/IdentifyView.vue` — 结果区底部加「加入我的花园」按钮
- `core/models.py` — 添加 Plant 和 CareLog 模型
- `core/views.py` — 添加病害识别代理视图 + 花园 CRUD API 视图
- `core/urls.py` — 注册新 API 路由
- `config/settings.py` — 添加 `MEDIA_URL` 和 `MEDIA_ROOT` 配置（用于图片上传）

## 五、样式规范

所有新页面必须严格遵循现有设计语言：

- 页面容器：`padding: 0 20px 100px; max-width: 600px; margin: 0 auto;`
- 页面标题区：与现有 `page-header` 一致（居中，绿色标题 #2e7d32，灰色副标题 #78909c）
- 卡片：`background: #fff; border: 1px solid #e8f0e4; border-radius: 12px; padding: 20px;`
- 强调色卡片（趣味知识等）：`background: #fffde7; border-color: #fff9c4;`
- 绿色渐变按钮：`background: linear-gradient(135deg, #43a047, #66bb6a); box-shadow: 0 4px 16px rgba(76,175,80,0.25);`
- 描边按钮：`border: 2px solid #c8e6c9; color: #388e3c; border-radius: 24px;`
- 逾期/警告文字：`#e53935`
- 标签文字：`font-size: 0.75rem; color: #81c784; text-transform: uppercase; letter-spacing: 0.05em;`
- 动画：`animation: fadeUp 0.4s ease-out;`
- 所有 SVG 图标使用 inline SVG，`stroke="currentColor"`，尺寸 18-24px

## 六、边界情况处理

- **病害识别**：API 返回空结果时，显示「未能识别病害，请尝试更清晰的照片」；API 调用失败时显示「服务暂时不可用，请稍后重试」
- **设备 ID**：如果 localStorage 中没有 `xunqi_device_id`，用 `crypto.randomUUID()` 生成并存入；不支持 `crypto.randomUUID` 时退化为 `Date.now() + Math.random()` 组合
- **植物删除**：需要确认弹窗（「确定要删除这株植物吗？养护记录将一并删除」）
- **养护状态计算**：以后端计算为准（`days_until = interval - (today - last_done).days`），前端直接展示后端返回值
- **图片上传**：前端上传前压缩到最大宽度 800px（Canvas 缩放），JPEG quality 0.8，减少请求体积
- **移动端**：所有页面在 375px 宽度下不溢出，按钮可点击区域不小于 44px

## 七、MEDIA 配置

在 `config/settings.py` 中添加：
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```
在 `config/urls.py` 中添加（仅 DEBUG 模式）：
```python
from django.conf import settings
from django.conf.urls.static import static
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

## 八、开发顺序建议

1. 先建 Django 模型 + 迁移
2. 写后端 API 视图和路由
3. 写 `gardenApi.js` 和 `diagnoseApi.js` 服务层
4. 做 `GardenView.vue`（列表 + 添加/删除）
5. 做 `PlantDetailView.vue`（详情 + 时间轴 + 操作）
6. 做 `DiagnoseView.vue`（病害识别）
7. 更新路由和导航
8. 修改 `IdentifyView.vue` 加「加入花园」按钮
9. 整体联调和样式打磨

## 九、验收清单

- [ ] `/diagnose` 页面可上传图片并显示病害识别结果
- [ ] `/garden` 页面可添加、查看、删除植物
- [ ] 植物卡片正确显示浇水/施肥倒计时
- [ ] 点击「浇水」后状态立即更新
- [ ] `/garden/:id` 详情页显示养护时间轴
- [ ] 时间轴上可看到所有养护记录（浇水/施肥/拍照）
- [ ] `/identify` 识别结果页有「加入我的花园」按钮且能正常工作
- [ ] 底部导航有 4 个 tab 且路由切换正常
- [ ] 不同浏览器/无痕窗口访问时数据隔离（不同 device_id）
- [ ] 所有页面在 375px 宽度下布局正常
- [ ] 后台 `/admin/` 中可以看到 Plant 和 CareLog 数据
