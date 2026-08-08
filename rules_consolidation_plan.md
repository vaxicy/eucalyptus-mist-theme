# 全局 User Rules 整理与合并方案

检索了 `C:\Users\16704\.codebuddy\rules\` 下全部 **123 个规则文件**（含 `RULE.mdc` 与 `.md` 两种格式，部分重复文件名存在于目录下与目录外）。结论是：**存在大量重复、近重复、以及内容可合并的规则**。下面按「重复/可合并」分组，给出清理建议。

---

## 一、确认重复（内容高度重叠，建议合并/删除）

### 1. 打包产物复制到默认文件夹（3 个文件，强烈重复）
- `package-output-default-folder.md`（#74）—「用户说了才做」
- `package-output-dir-RULE.md`（#76）—「用户说了才做」，带 frontmatter
- `package-output-auto-default-folder-RULE.mdc`（#73）—「无条件自动做」
- `package-output-default-folder-RULE\RULE.mdc`（#73 同名嵌套 *注：inventory 行 73 实为 auto 那一版*）

**结论**：语义已从「用户说才做」升级为「无条件自动做」。`package-output-auto-default-folder-RULE.mdc` 已覆盖更广，前两个「仅用户说才做」的旧版应**删除**，只保留 `package-output-auto-default-folder-RULE.mdc`。另注：`asset-output-location-RULE.md`（#4）管「项目内素材 vs 打包产物」的定位，可与本主题合为一篇「打包与产物位置」规则，但保留也可。

### 2. Chrome 主题截图无头优先（2 个文件，完全重复）
- `chrome-theme-screenshot-headless-first-RULE\RULE.mdc`（#28，嵌套目录）
- `chrome-theme-screenshot-headless-first\RULE.mdc`（#29，顶层）

**结论**：内容完全相同。删掉嵌套目录那份（`chrome-theme-screenshot-headless-first-RULE\`），保留顶层 `~`。

### 3. VS Code 主题工作流（2 个文件，完全重复）
- `vscode-theme-workflow-RULE\RULE.mdc`（#121，嵌套）
- `vscode-theme-workflow\RULE.mdc`（#122，顶层）

**结论**：内容完全相同。删掉嵌套目录那份，保留顶层。

### 4. i18n 双语规则（3 个文件，主题交叉）
- `chrome-locales-bilingual-default\RULE.mdc`（#17）— 商店 manifest `_locales` 双语
- `chrome-i18n-RULE.md`（#16）— Chrome 扩展运行时 UI 双语（自定义 i18n.js）
- `i18n-bilingual\RULE.mdc`（#55）— 运行时动态文本走翻译对象、切换覆盖所有区域

**结论**：#17 与 #16 互补（商店层 vs 运行时层），#55 是 #16 的运行时代码硬规则。三者可合并为一篇「Chrome 扩展双语规范（商店层 + 运行时层）」，消除「_locales 与 UI i18n 互不干扰」被四处重复解释的问题。

### 5. 截图/宣传图 QA 规则（4 个文件，互相重复）
- `image-layout-qa-RULE.md`（#62）
- `screenshot-qa-RULE.md`（#99）
- `store-asset-style-rule.md`（#106）
- `pil-image-gen-qa-RULE.md`（#81，PIL 版面防溢出）

**结论**：四者讲的是同一件事（生成截图/promo 时的溢出/对齐/间距检查）。`image-layout-qa-RULE.md` 与 `screenshot-qa-RULE.md` 几乎同义；`store-asset-style-rule.md` 是风格层、`pil-image-gen-qa-RULE.md` 是 PIL 实现层。建议合并为一篇「商店素材视觉 QA（截图/Promo/PIL）」，按「通用 QA 清单 → PIL 实现要点」组织。

### 6. i18n 计数同步规则（与 #55 同族）
- `i18n-count-dual-location-RULE\RULE.mdc`（#56）— 计数文案多处同步

**结论**：这是 `i18n-bilingual` 的一个子场景，可并入 #55 双语规则，或保留为独立小节。

### 7. Craft 扩展拦截三连（3 个文件，可合一）
- `craft-filedelete-segment-block-RULE\RULE.mdc`（#35）
- `craft-remote-blacklist-block-RULE\RULE.mdc`（#39）
- `craft-powershell-empty-RULE\RULE.mdc`（#37）
- `craft-powershell-encoding-guard-RULE\RULE.mdc`（#38，独立一层）
- `craft-injection-false-positive-RULE\RULE.mdc`（#36，patch 脚本）

**结论**：#35/#37/#39 都是「Craft 扩展 checkCommandSafety 第 4 层拦截」的不同切面（fileDelete / powershell / 远程黑名单），#38 是独立 encoding hook 层，#36 是 patch 脚本。建议合并为一篇「Craft/CodeBuddy 扩展命令拦截绕过（源码 patch 全集）」，把四类 patch 集中，配套 `vscode-terminal-double-layer-whitelist-RULE.mdc`（#116，三层理论）作为总纲。

### 8. 收尾/通知/记忆流程（3 个文件，语义交叉）
- `per-round-followup\RULE.mdc`（#78）— 每轮全自动收尾（git+通知+记忆）
- `git-commit-habit\RULE.mdc`（#49）— 收尾主动询问 git/记忆/规则
- `burnt-toast-notify-RULE\RULE.mdc`（#10）— 通知机制本身
- `notify-on-proposal\RULE.mdc`（#68）— 给方案时弹通知
- `auto-extract-reusable-experience-to-rules-RULE\RULE.mdc`（#6）— 自动写全局规则
- `user-says-remember-write-global-rule-RULE\RULE.mdc`（#112）— 用户说记住就写
- `memory-to-user-rules\RULE.mdc`（#65）— 记忆升级到规则的方法

**结论**：#78 已把「git+通知+记忆」自动化写全；#49 是「还要问」的旧版，与 #78 冲突（一个说「不再问」，一个说「主动询问」）。**#78 覆盖 #49，删 #49**。通知机制(#10)、给方案通知(#68) 保留为独立（机制 vs 触发时机）。写规则三条(#6/#112/#65)可合并为一篇「经验沉淀到全局规则」。

### 9. 版本号规则（3 个文件）
- `chrome-ext-version-display-auto\RULE.mdc`（#14）— UI 版本号从 manifest 读
- `version-bump-RULE.md`（#113）— 版本号更新规则
- `pack-bump-version-RULE.md`（#70）— 打包前先升版本号
- `pinkworkbench-deploy-bump-version-RULE\RULE.mdc`（#82）— PinkWorkbench 部署升 SW 版本
- `sw-cache-version-bump\RULE.mdc`（#108）— PWA SW 缓存版本

**结论**：#14（显示读取）与 #113/#70（更新时机）可合并为「版本号管理（显示+更新）」；#82/#108 是特定项目（PWA）的缓存版本，保留但标注属于 PWA 子类。

### 10. 隐私政策流程（3 个文件）
- `chrome-store-privacy-policy-RULE.md`（#23）
- `privacy-policy-trigger-RULE.md`（#89）
- `privacy-repo-location-RULE.md`（#91）

**结论**：可合并为一篇「Chrome 扩展隐私政策（触发 + 生成 + 仓库位置）」。

### 11. VS Code 主题 No-promo 与 Chrome 主题必须 promo（互补，非重复但易混）
- `vscode-theme-no-promo-RULE.mdc`（#119）
- `chrome-theme-promo-assets-required\RULE.mdc`（#25）

**结论**：二者正交（一个说 VS Code 不要、一个说 Chrome 主题要），保留各独立，但建议在命名/描述里互相引用，避免读者混淆。

---

## 二、同名/无 frontmatter 的「格式不统一」问题

- 约 40 个文件是纯 `.md` **无 frontmatter**（如 `css-edit-debug-RULE.md`、`git-commit-terminology.md`、`readme-style-RULE.md`），而 `.mdc` 带 `description/globs/alwaysApply`。IDE 的 User Rules 面板对无 frontmatter 的文件可能不识别为 Rule。
- 建议：**统一补 frontmatter**（`description` + `globs: **/*` + `alwaysApply: true`），或把纯 `.md` 迁移为 `.mdc`。
- 部分文件名带 `.md`/`.mdc` 混用（如 `package-output-default-folder.md` vs `package-output-default-folder-RULE\RULE.mdc`），应统一为 `xxx-RULE\RULE.mdc` 规范（与 #97 `rules-target-RULE.md` 的命名约定一致）。

---

## 三、疑似「项目特定记忆」误存为全局规则

以下文件是**单一项目**的长期记忆，不是跨项目通用规则，建议移出全局规则、放回对应项目 `.codebuddy/memory/`：
- `promptvault-longterm\RULE.mdc`（#92）— PromptVault 项目记忆
- `pinkworkbench-deploy-bump-version-RULE\RULE.mdc`（#82）— PinkWorkbench 专属
- `pinmate-pack-include-reward-RULE.md`（#83）— PinMate 专属
- `apps-sortkey-pinyin-rule.md`（#3）— 某具体扩展的拼音分组
- `anti-japanese-style-RULE\RULE.mdc`（#2）— 命名/emoji 风格偏好（偏个人品味，可留可移）
- `contact-email.md` / `donation-channels.md` / `auto-deploy-cloudflare-pages-RULE.md`（#33/43/5）— 个人品牌信息，建议并入一个「个人资料/部署」文档而非规则

---

## 四、建议的目录结构（整理后）

```
rules/
├── 00-meta/                 # 规则本身的管理
│   ├── rules-target-RULE.mdc          # 全局 vs 项目规则
│   ├── auto-extract-reusable...mdc     # 经验沉淀到全局规则（合并 #6/#112/#65）
│   └── plan-first / propose-before... # UI 改动先方案（#84/#63/#94 合并其一）
├── build-packaging/         # 打包/产物/版本
│   ├── package-output-auto-default-folder-RULE.mdc   # 唯一打包产物规则
│   ├── packaging-flow-RULE.md         # 打包上架流程（合并 #71/#76/#113/#70）
│   └── version-bump-RULE.mdc          # 版本显示+更新
├── chrome-ext/              # Chrome 扩展通用
│   ├── chrome-locales-bilingual-default.mdc   # 商店+运行时双语（合并 #16/#17/#55/#56）
│   ├── chrome-mv3-isolated-world.mdc
│   ├── chrome-mv3-sw-lifecycle.mdc
│   ├── chrome-ext-storage-key.mdc
│   ├── chrome-ext-image-detection.mdc
│   ├── chrome-ext-reload-after-edit.mdc
│   ├── chrome-store-host-permission.mdc
│   ├── chrome-store-privacy-policy.mdc   # 合并 #23/#89/#91
│   └── client-side-ai-key-security.mdc
├── chrome-theme/            # Chrome 主题
│   ├── chrome-theme-asset-english-only.mdc
│   ├── chrome-theme-promo-required.mdc
│   ├── chrome-theme-screenshot-headless.mdc   # 唯一（删嵌套重复）
│   ├── chrome-theme-google-logo.mdc
│   └── chrome-theme-store-description-style.mdc
├── vscode-theme/            # VS Code 主题
│   ├── vscode-theme-workflow.mdc     # 唯一（删嵌套重复）
│   ├── vscode-extension-repackage.mdc
│   ├── vscode-extension-icon-cache.mdc
│   └── vscode-theme-no-promo.mdc
├── store-assets-qa/         # 素材生成 QA（合并 #62/#99/#106/#81/#28）
│   ├── image-layout-qa.mdc
│   ├── promo-colors-from-manifest.mdc
│   ├── button-text-centered.mdc
│   ├── pil-promo-cta-spacing.mdc
│   ├── store-asset-mockup-i18n.mdc
│   └── playwright-file-scheme-embed.mdc
├── frontend-ui/             # 前端/UI 通用
│   ├── css-edit-debug.mdc
│   ├── css-grid-n-column.mdc
│   ├── ui-accessibility-check.mdc
│   ├── theme-accent-single-source.mdc
│   ├── classic-script-global-scope.mdc
│   ├── batch-edit-js-literal.mdc
│   ├── state-storage-sync.mdc / state-field-migration.mdc
│   ├── hover-use-css-not-js.mdc
│   └── scrollbar-no-native.mdc
├── ide-terminal/            # Craft/终端拦截
│   ├── vscode-terminal-double-layer-whitelist.mdc   # 总纲
│   └── craft-command-bypass.mdc   # 合并 #35/#37/#39/#38/#36
├── notifications/            # 通知
│   ├── burnt-toast-notify.mdc        # 机制
│   └── notify-on-proposal.mdc        # 触发时机
└── portfolio/               # 作品集/落地页
    ├── portfolio-landing-ux.mdc
    ├── portfolio-gallery-wording.mdc
    └── ext-manifest-single-source.mdc
```

---

## 五、执行建议（需你确认再动）

1. **直接删除的纯重复文件**（4 个）：`chrome-theme-screenshot-headless-first-RULE\`、`vscode-theme-workflow-RULE\`、`package-output-default-folder.md`、`package-output-dir-RULE.md`（被 auto 版覆盖）。
2. **合并成单篇的**（11 组，见上）：每组保留一篇、删除其余。
3. **移出全局规则的**（6 个）：项目特定记忆放回对应项目 `.codebuddy/memory/`。
4. **补 frontmatter**：约 40 个纯 `.md` 补 `description/globs/alwaysApply`。

删除/移动是破坏性操作，我不会自动执行。你确认后我再按上述方案批量处理。
