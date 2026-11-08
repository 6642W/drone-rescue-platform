# drone-rescue-platform

无人机应急救援协同指挥 3D 可视化平台（应急救援 6 机协同指挥可视化平台 V2.0）。

基于高德地图 JS API 2.0 的单文件 Web 应用，面向地震、森林火灾等突发灾害，实现「4 架固定翼 + 2 架倾转垂直起降」标准化编队的通信保障、人员定位、地形勘探、物资投送、灭火处置与空地协同调度。

## 本地运行

1. 用文本编辑器打开 `index.html`，把顶部的高德 `key` 与 `securityJsCode` 替换为你自己的值。
2. 直接用 Chrome / Edge 打开 `index.html` 即可。

## 部署到 GitHub Pages

仓库根目录下的这些文件需要一起部署：

- `index.html`
- `manifest.json`
- `service-worker.js`
- `icon-192.png`
- `icon-512.png`
- `.nojekyll`

把上述文件推送到仓库默认分支，Pages 会自动构建（建议 Source 选择 `Deploy from a branch`，路径为根目录）。

## 安全提示

- `index.html` 中内嵌的高德 Key 与安全密钥会暴露在前端，仅适用于演示。生产环境建议在高德控制台为 Key 绑定域名白名单，并配置安全密钥的域名限制。
- AI 大模型 API Key 在设置面板中本地保存，请勿在公开仓库中提交真实 Key。

## 本次改进

- 清理了残留的开发期 Vite HMR 调试脚本。
- 修复 PWA 配置：`manifest` 链接与 Service Worker 改为相对路径，`start_url`/`scope` 适配子路径部署，新增可用的 Service Worker 与 192/512 PNG 图标，使「安装到桌面」真正可用。
- 状态栏启动提示由误报的「[全局错误]」改为「系统启动中…」。
- 补充 description / Open Graph / Twitter Card 元信息，提升分享预览效果。
- 顶部栏增加窄屏自适应，避免控件溢出。
