# Protected Blog（Django 项目三）

一个基于 Django 的轻量博客。访客可浏览所有公开文章；注册用户可发布文章并编辑自己发布的文章。项目包含 Django Admin 管理后台、SQLite 数据库和中文响应式页面。

仓库地址：[Autumn-pei/simple_web](https://github.com/Autumn-pei/simple_web)。

## 功能

- 首页按最新发布时间倒序显示所有文章，详情页对所有访客开放。
- 用户可注册和登录；登录用户可新建文章。
- 每篇文章关联作者；编辑视图在处理表单前核验作者身份，其他用户不能编辑。
- Django Admin 可管理用户和文章。`date_added` 自动生成，作者在发布时由当前登录用户设置。
- `seed_posts` 命令创建两篇短示例文章，方便第一次启动后检查页面。

## 环境

- Python 3.9 或更高版本（当前依赖 Django 4.2，支持本机 Python 3.9）
- macOS、Windows 或 Linux
- 使用 SQLite，无需单独安装数据库服务

## 安装与运行

在项目根目录 `Blog/` 执行：

```bash
python3 -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell 使用：.venv\Scripts\Activate.ps1
python -m pip install -r REQUIREMENTS.txt
python manage.py migrate
python manage.py seed_posts
python manage.py createsuperuser
python manage.py runserver
```

打开 <http://127.0.0.1:8000/>。进入 `/admin/` 使用刚创建的超级用户登录管理后台。不要把本地密码提交到代码仓库。

## 功能操作

1. 在首页阅读示例文章；点击标题可进入公开详情页。
2. 点击“注册”创建普通账号，登录后点“写文章”提交标题和正文。
3. 文章详情页只有作者本人会看到编辑入口。尝试用另一账号访问 `/posts/<文章编号>/edit/`，请求会被拒绝并返回详情页。
4. 管理员可在 `/admin/` 创建文章；新增文章时选择作者。若使用 `seed_posts` 生成的示例文章，其账号 `editor` 没有可登录密码；注册普通账号后发文，或通过管理员在后台为文章指定有效作者。

## 目录

```text
Blog/
├── Blog/                  # 项目配置、顶层 URL、ASGI/WSGI 入口
├── blogs/                 # 文章模型、表单、视图、路由、Admin、迁移
│   ├── management/         # 示例数据命令
│   ├── migrations/         # 数据库迁移
│   ├── templates/blogs/    # 首页、详情、编辑表单
│   └── static/blogs/       # 页面样式
├── templates/registration/ # 登录、注册模板
├── docs/report/            # 实验报告 main.tex 与 figs/截图
├── manage.py
└── REQUIREMENTS.txt
```

## 数据与可复现性

数据库为项目根目录下的 `db.sqlite3`（首次运行迁移创建；该本地文件已加入 `.gitignore`）。示例文章内容由 `blogs/management/commands/seed_posts.py` 提供。超级用户通过 `createsuperuser` 交互式创建，密码由使用者自行设置。

## 报告

报告 LaTeX 源文件位于 `docs/report/main.tex`。将整个 `docs/report/` 文件夹上传 Overleaf，并选择 **XeLaTeX** 编译。封面已填写报告人、学号、专业、实验时间和提交日期；截图保存在 `docs/report/figs/`。报告对初始化的两篇示例文章与本地截图中的额外后台文章作了说明。
