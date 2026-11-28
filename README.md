# pairwise-crowd-flowfield

## 领域

游戏、图形与多媒体

## 主题

庆典人群的流场避障与对象池代际

## 说明

流场版本栅栏、密度自适应避障、固定步积分。

初始状态下 `game/crowd.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
