# 循光栖物

光影与物质为媒介的创作项目网站。

## 技术栈

| 层 | 技术 |
|------|--------|
| 后端 | Django 6.0 + SimpleUI |
| 数据库 | SQLite |
| 包管理 | pip（.venv 虚拟环境） |

## 目录结构

| 路径 | 说明 |
|------|------|
| `xunguang/` | Django 项目配置（settings / urls / wsgi / asgi） |
| `plants/` | Django 应用（植物业务：模型、API 视图、路由） |
| `media/` | 用户上传文件（如植物照片，DEBUG 下自动伺服） |
| `.venv/` | Python 虚拟环境 |

## 启动开发服务器

```bash
.venv\Scripts\activate
python manage.py runserver 0.0.0.0:8000
```

- 管理后台: http://127.0.0.1:8000/admin/
- API: http://127.0.0.1:8000/api/（健康检查 `/api/ping/`）

## 管理后台

- 框架: django-simpleui（中文）
- 超级账号: `Xiaquqn` / `666888`

## 开发指引

### 后端 API 开发
- API 视图定义在 `plants/views.py`
- 路由定义在 `plants/urls.py`（已挂载到 `/api/` 前缀）
- 新增模型后执行 `python manage.py makemigrations && python manage.py migrate`
- 模型注册到 `plants/admin.py` 后可在 SimpleUI 后台管理

### 本地化
- 语言 `zh-hans`，时区 `Asia/Shanghai`（见 `xunguang/settings.py`）

## 历史存档

旧版项目（Vue 3 前端 + config/core 后端）已废弃删除，完整内容保存在 git 历史中：
`git show 0bb51b0` 可查看存档提交。
