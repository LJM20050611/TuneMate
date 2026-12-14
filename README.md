# TuneMate｜AI 歌单整理管家

面向收藏歌曲过多、分类混乱、难以按场景查找的听众，做一个可点击的概念演示。

这是独立 Demo，不是 QQ 音乐官方产品。不接入 QQ 音乐账号，也不会修改任何平台上的歌单。页面上的「AI 分析」由本地规则模拟，并标明演示模式。

## 设计文档

产品定位、痛点、功能范围、AI 方案、接口和表结构写在 [docs/TuneMate_AI歌单整理管家_项目设计文档.pdf](docs/TuneMate_AI歌单整理管家_项目设计文档.pdf)。

文档描述的是完整方案：Vue3 前端，加上 Java 21、Spring Boot、MySQL 和大模型 API。当前仓库只实现了其中的前端 Demo，歌曲留在浏览器本地，分类和建议由规则模拟。文档里的后端、入库、轮询任务和整理报告还没有做。

## 启动

需要 Node.js 18 及以上。

```bash
npm install
npm run dev
```

浏览器打开 http://127.0.0.1:5173

```bash
npm run build
npm run preview
```

## 怎么用

1. 上传 CSV，或点击「使用演示数据」。
2. 确认文件名和导入条数。
3. 点击「开始分析」，等待本地模拟分析。
4. 查看统计、歌单画像和五个场景分类，点击场景查看歌曲。
5. 在整理建议里查看详情或忽略。忽略后可以恢复。

示例文件：`public/sample-playlist.csv`。页面里的「下载示例 CSV」下载的就是这一份。

CSV 表头：

| 字段 | 含义 |
| --- | --- |
| songName | 歌曲名称 |
| artist | 歌手 |
| album | 专辑 |

也接受中文表头：歌曲名称 / 歌名、歌手、专辑。编码支持 UTF-8；在 Chrome 中如果 UTF-8 解析失败，会再尝试 GBK。

示例数据有 41 条记录，其中超过 30 首歌曲的歌名、歌手、专辑都完整，另外包含 2 组疑似重复，以及 1 条未填专辑的记录，用来演示查重和信息不足。

## 目录

```text
docs/TuneMate_AI歌单整理管家_项目设计文档.pdf
public/sample-playlist.csv          示例歌曲清单
src/components/                     页面区域
src/composables/usePlaylistWorkspace.ts
src/services/csvParser.ts           CSV 解析
src/services/duplicateDetector.ts   重复识别
src/services/songStats.ts           歌曲统计
src/services/ai/classifySongs.ts    场景分类模拟
src/services/ai/buildPortrait.ts    歌单画像
src/services/ai/buildSuggestions.ts 整理建议
src/services/ai/localDemoAnalyzer.ts
src/services/ai/index.ts            分析器入口
src/services/ai/llmAnalyzer.ts      大模型接入预留
src/services/ai/sanitizeAnalysis.ts 校验返回歌曲是否来自导入数据
```

统计、查重和 CSV 解析是确定逻辑。风格、场景偏好、分类理由和整理建议文案在演示模式里由规则生成，界面会标注「AI 推测」或「演示模式」。

## 以后接入大模型

不要改 CSV 解析、重复识别和统计。模型只负责分类、推测文案和建议。

1. 在 `src/services/ai/llmAnalyzer.ts` 的 `LlmPlaylistAnalyzer.analyze()` 里发请求。`buildLlmPlaylistRequest()` 已经整理好歌曲、统计和重复组。
2. 把模型返回转换成 `AnalysisOutput`。歌曲使用导入数据里的 `id`，不要新造歌名。
3. 在 `src/services/ai/index.ts` 的 `createPlaylistAnalyzer()` 里改成：

```ts
return withSanitize(new LlmPlaylistAnalyzer())
```

`withSanitize()` 会调用 `sanitizeAnalysisOutput()`，丢掉不在本次导入列表中的歌曲。接口密钥不要写进前端仓库，请求应走你自己的后端。
