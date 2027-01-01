# maynor.wiki

> 你好，我是 Maynor。一个人加 AI，就是一支团队。

这是我的个人主页 **[maynor.wiki](https://maynor.wiki)** 的源码。

我是 00 后 AI 出海独立开发者，《OpenClaw 超级个体实操手册》作者，公众号【MaynorAI】主理人。2026 年做了 100+ 个 AI 出海网站，也把踩过的坑写成中文教程分享出来。

## 页面内容

- 首屏一句话 + 关键数字
- 我是谁 / Now（现在在做什么）
- 历程（2019 至今）和「说过的话」
- 作品：[TryAllAPI](https://tryallapi.com/)、[findaifor.me](https://findaifor.me/) 和 GitHub 开源教程
- 合作：我愿意卖什么 / 我愿意买什么 / 联系方式
- [`llms.txt`](https://maynor.wiki/llms.txt)：给 AI 读的纯文本自我介绍

## 技术说明

- 单个自包含的 `public/index.html`：内联 CSS 和 JS，不依赖任何外部 CDN、字体或图片
- 深色主题，适配手机
- 部署在 Cloudflare Workers（静态资源），配置见 `wrangler.jsonc`

```bash
npx wrangler dev      # 本地预览
npx wrangler deploy   # 部署到 maynor.wiki
```

## 协作

所有修改请新建分支并提 PR，合并到 `main` 后再部署。改内容时请同步更新 `public/llms.txt`。

## 联系

- 邮箱：contact@maynor.wiki（欢迎约个 Coffee Chat ☕）
- X：[@MaynorAI1](https://x.com/MaynorAI1)
- GitHub：[xianyu110](https://github.com/xianyu110)
- B 站：[space.bilibili.com/399102586](https://space.bilibili.com/399102586)
- 博客：[maynor1024.live](https://www.maynor1024.live/)
