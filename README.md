# 刺猬星球 v1.5

一个入口处理剧本创作、角色三视图、AI 影像提示词、Seedance 制作和样片复盘。可单独使用任一环节，也可从已有主表继续制作。

## 使用示例

- “用刺猬星球按救猫咪检查这一集的转折，先不改稿。”
- “给这个角色做写实三视图，沿用已确认的服装。”
- “把这段对白做成一条 Seedance 提示词，保留台词和说话顺序。”
- “看原片核对这次交接道具的动作，标出时间码。”
- “把整场拆成制作表，单列已有插镜和待生成片段。”

旧版独立技能的工作流已经合并。显式调用统一用 `$ciwei-xingqiu`。新旧目录同时存在时，备份自定义内容后将已合并的旧技能移出技能搜索目录，避免重复触发。

## 文件

- [编剧与审稿](references/screenwriting.md)和[角色三视图](references/character-three-view.md)
- [影像提示词](references/video-prompt-guide.md)、[Seedance 执行与复盘](references/seedance.md)和[制作表](references/excel-delivery.md)
- [课程进度与续学记录](references/progress.md)

## 安装

在 PowerShell 中运行：

```powershell
git clone https://github.com/10K-AIstudio/ciwei-xingqiu.git "$env:USERPROFILE\.agents\skills\ciwei-xingqiu"
```

重启 Codex 后，可直接说：

```text
使用刺猬星球skill，帮我写……
```

## 更新

直接克隆到用户技能目录的安装可以用 PowerShell 拉取更新。

```powershell
git -C "$env:USERPROFILE\.agents\skills\ciwei-xingqiu" pull --ff-only
```

通过文件同步安装时，在独立克隆中整合上游变更并核对本地学习记录，再同步到用户技能目录。更新后新建任务即可加载。学习期数见 [学习进度](references/progress.md)。
