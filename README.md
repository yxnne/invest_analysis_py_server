# Invest Analysis API (FastAPI)

一个基于 FastAPI 的标准项目模板，包含版本化路由、CORS 中间件、健康检查与基础测试，适合作为服务端项目骨架快速起步。

## 环境要求
- Python `3.12`
- 包管理：推荐使用 `uv`（本项目已集成）

## 安装依赖
```bash
uv sync
```

## 启动开发服务器
```bash
# 方式一：使用 uvicorn 模块启动（推荐）
uv run -m uvicorn app.main:app --reload --port 8000

# 方式二：运行入口脚本
python main.py
```

启动后访问：
- `http://127.0.0.1:8000/api/v1/` → `{ "status": "ok" }`
- `http://127.0.0.1:8000/api/v1/health` → `{ "status": "healthy" }`

## 运行测试
```bash
uv run -m pytest -q
```

## 项目结构
```
app/
  main.py                 # 应用工厂与中间件，暴露 app 实例
  api/
    v1/
      router.py           # v1 路由聚合器
      endpoints/
        root.py           # GET /api/v1/
        health.py         # GET /api/v1/health
main.py                   # 本地运行入口（uvicorn）
tests/
  test_root.py            # 根端点测试
  test_health.py          # 健康检查测试
pyproject.toml            # 依赖与项目配置
```

## 约定与最佳实践
- 版本化路由：统一挂载到 `/api/v1`，便于未来扩展 `/api/v2`
- 中间件与配置集中在 `app/main.py`，默认启用 CORS，可按需收紧 `allow_origins`
- 测试优先：为核心端点提供基础测试，保证最小功能正确性
- 轻量骨架：不强加数据库或复杂配置，保持可扩展与易维护

## 后续可扩展
- 配置管理（如 `.env` 与分环境配置）
- 结构化日志与请求追踪
- 全局异常处理与错误响应规范
- OpenAPI 安全方案与鉴权中间件
- 数据库访问层与依赖注入
