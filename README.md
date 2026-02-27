# 所罗门学习风格测评器（前后端分离）

## 项目结构

- `frontend/`：Vue3 + Vite 前端
- `backend/`：Django + SQLite 后端
- `docs/`：PRD与需求文档

## 后端启动（Django）

1. 进入后端目录：

   ```bash
   cd backend
   ```

2. 安装依赖：

   ```bash
   pip install -r requirements.txt
   ```

3. 执行数据库迁移：

   ```bash
   python manage.py migrate
   ```

4. 启动后端服务：

   ```bash
   python manage.py runserver
   ```

后端默认地址：`http://127.0.0.1:8000`

可用接口：

- `GET /api/health`
- `GET /api/questions`
- `POST /api/submit`

## 前端启动（Vue3）

1. 新开终端进入前端目录：

   ```bash
   cd frontend
   ```

2. 安装依赖：

   ```bash
   npm install
   ```

3. 启动开发环境：

   ```bash
   npm run dev
   ```

前端默认地址：`http://127.0.0.1:5173`

说明：前端已通过 `vite.config.js` 将 `/api` 代理到 `http://127.0.0.1:8000`。

## 当前MVP实现内容

1. 起始页：标题、说明、开始测评。
2. 答题页：44题A/B作答，点击即下一题，进度条展示。
3. 结果页：
   - 四维倾向图表（ECharts）
   - 维度解析（活跃/沉思、感悟/直觉、视觉/言语、序列/综合）
   - 自动学习建议（1-2条）
   - 重新测评

## 备注

- 题目数据已按44题结构和四维映射规则实现为本地规则引擎。
- 如需替换为你持有版权或授权的官方题干，可直接修改 `backend/assessment/data.py` 中题库构造逻辑。
