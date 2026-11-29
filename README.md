# 佛音 FoJin

辅助修行应用：经藏诵读、禅语参悟、佛门故事、祖师传记、实修指导与佛学知识，每日随缘推荐。

## 功能

- **在线大藏经（CBETA）**：全文检索（自动简繁转换）、经目浏览、原典阅读（行号锚点、分卷导航、离线缓存）
- **修行层**：禅语公案 / 佛门故事 / 祖师传记 / 经文选读，正文附 CBETA 原典出处，可跳全卷
- **在线随缘**：八宗派 46 部已验证经论随机取典，每日一签，可按宗派抽
- **BYOK**：CBETA API Key 存本机、随请求携带，不编译进安装包
- 书签、品读足迹、字号、夜读模式，数据全在本机

## 技术栈

React 18 + TypeScript + Vite + Tailwind · PWA · Capacitor（Android）

## 构建 APK

推送到 main 后 GitHub Actions 自动构建（见 `.github/workflows/build-apk.yml`），
或手动：Actions → Build APK → Run workflow。产物在运行页的 Artifacts（`fojin-debug-apk`）。

本地构建：`npm ci && npm run build && npx cap add android && python3 scripts/gen_android_assets.py && npx cap sync android`，
然后 `cd android && gradle wrapper && ./gradlew assembleDebug`（需 Android SDK / Android Studio）。

## 数据源

- CBETA 汉文大藏经 API：https://cbdata.dila.edu.tw/stable （Key 免费自助申请）

## 说明

`android/` 目录不入库，由 CI 生成；`scripts/gen_android_assets.py` 负责在 CI 中生成应用图标与主题色。
