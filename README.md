# QQBill
为astrbot设计，给小bot做的user小账本

## 换聊天模型
- `cmodel`：查看正在用的模型和可选清单
- `cmodel 序号或名字`：私聊里发只改私聊，群里发只改这个群
- `cmodel all 序号或名字`：范围可以写 private、group、all
- `cmodel default`：恢复默认

改动直接写进后台的专属模型规则，两边都能改。后台的 `selectable_models` 可以限定用户能选哪些并显示单价，一行一个“模型名 单价”，也能直接粘贴账本价目表，留空则是当前提供商的全部模型。
