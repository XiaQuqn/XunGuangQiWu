# 循光栖物

光影与物质为媒介的创作项目网站。

## 技术栈

| 层 | 技术 |
|------|--------|
| 前端 | Vue 3 + Vite + Vue Router |
| 后端 | Django 6.0 + SimpleUI |
| 数据库 | SQLite |
| 包管理 | pnpm (前端) / pip (后端) |

## 目录结构

| 路径 | 说明 |
|------|------|
| `frontend/` | Vue 3 前端项目 |
| `frontend/src/views/` | 页面组件 |
| `frontend/src/components/` | 可复用组件 |
| `frontend/src/router/` | 路由定义 |
| `config/` | Django 项目配置 |
| `core/` | Django 应用（API） |
| `.venv/` | Python 虚拟环境 |

## 启动开发服务器

两个服务需要同时运行：

**后端 (Django)**
```bash
.venv\Scripts\activate
python manage.py runserver 0.0.0.0:8000
```

**前端 (Vue)**
```bash
cd frontend
pnpm dev
```

- 前台网站: http://127.0.0.1:5173/
- 管理后台: http://127.0.0.1:8000/admin/
- API: http://127.0.0.1:8000/api/

## 管理后台

- 框架: django-simpleui（中文）
- 超管账号: `Xiaquqn` / `666888`

## 开发指引

### 前端开发

- 新增页面：在 `frontend/src/views/` 创建 `.vue` 文件，然后在 `router/index.js` 注册路由
- 新增组件：在 `frontend/src/components/` 创建
- API 请求：使用 `axios`，基础路径为 `/api/`（开发环境自动代理到 Django）
- 样式：全局样式在 `style.css`，组件内使用 `<style scoped>`

### 后端 API 开发

- API 视图定义在 `core/views.py`
- 路由定义在 `core/urls.py`
- 在 `core/` 中添加新端点后，记得注册到 `core/urls.py`

### 数据库

```bash
python manage.py makemigrations
python manage.py migrate
```

### 新建 Django 应用

```bash
python manage.py startapp <app_name>
```

然后在 `config/settings.py` 的 `INSTALLED_APPS` 中注册。

## 环境要求

- Python 3.12+
- Node.js 24+
- pnpm 11+
- Windows PowerShell
