# 雅思写作评分准确度基准：五个平台 × 97 篇官方评分作文

[English](README.md)

我们找了 97 篇雅思写作，它们的官方总分都由 IELTS.org、Official IELTS Practice Materials 或剑桥雅思公开过，然后记下五个评分平台各自给出的总分。这里公开了每一篇的分数，[基准测试文章](https://ieltswritingpractice.app/zh/blog/ielts-writing-scoring-accuracy-benchmark/)里的每个数字都可以拿它核对、自己重算。

数据由 [IELTS Writing Practice](https://ieltswritingpractice.app/zh/) 发布，我们自己也是被比较的五个平台之一。正因为如此，我们把每一篇的分数全部公开，读者不必只相信我们的总结。

## 2026 年 12 月更新

2026 年 12 月，我们更新了 IELTS Writing Practice，并在同样的 97 篇作文上重新测了三次。我们也重新测了 IELTSWritingChecker.org（三次）和 ChatGPT（一次，提示词和 8 月相同）。Engnovate 和 Writing9 沿用 8 月的分数。文章里的每个数字都可以用脚本重算。

更新后，97 篇的整体结果如下：

| 平台 | 平均绝对误差 | 平均偏差 | 误差 ≤0.5 分 | 误差 ≤1 分 | 误差超过 1 分 |
|---|---|---|---|---|---|
| IELTS Writing Practice（三次平均） | 0.47 | -0.03 | 77.7%（75.33/97） | 94.5%（91.67/97） | 5.33 |
| IELTSWritingChecker.org（三次平均） | 0.49 | -0.19 | 79.0%（76.67/97） | 92.1%（89.33/97） | 7.67 |
| ChatGPT（12 月） | 0.71 | -0.63 | 58.8%（57/97） | 85.6%（83/97） | 14 |
| Engnovate（8 月） | 0.94 | -0.86 | 39.2%（38/97） | 73.2%（71/97） | 26 |
| Writing9（8 月） | 1.72 | -1.58 | 19.6%（19/97） | 35.1%（34/97） | 63 |

IELTS Writing Practice 和 IELTSWritingChecker.org 的数字都是三次结果的平均，所以篇数可能带小数。比如 IELTS Writing Practice 的 75.33 表示三次分别有 75、73、78 篇误差在 0.5 分以内。

现在 IELTS Writing Practice 的平均绝对误差比 IELTSWritingChecker.org 低 0.015 分（前者减后者为 -0.015）。配对 bootstrap 的 95% 区间是 -0.079 到 +0.048，仍然包含 0，所以这个样本还分不出两者的高下。12 月的完整拆分见 [`results/metrics.md`](results/metrics.md)。

这次更新在 `data/scores.csv` 里新增了七列，原有各列都没有改动。IELTSWritingChecker.org 的第 1 次测试在 2026 年 11 月 30 日，和 12 月的结果归在一起；它的三列于 2026 年 12 月 21 日加入：

| 新列 | 含义 |
|---|---|
| `ielts_writing_practice_2026_12_run1` | IELTS Writing Practice 在 2026 年 12 月第 1 次测试给出的总分 |
| `ielts_writing_practice_2026_12_run2` | IELTS Writing Practice 在 2026 年 12 月第 2 次测试给出的总分 |
| `ielts_writing_practice_2026_12_run3` | IELTS Writing Practice 在 2026 年 12 月第 3 次测试给出的总分 |
| `chatgpt_2026_12` | ChatGPT 在 2026 年 12 月给出的总分 |
| `ieltswritingchecker_org_2026_12_run1` | IELTSWritingChecker.org 第 1 次测试给出的总分（共 3 次） |
| `ieltswritingchecker_org_2026_12_run2` | IELTSWritingChecker.org 第 2 次测试给出的总分（共 3 次） |
| `ieltswritingchecker_org_2026_12_run3` | IELTSWritingChecker.org 第 3 次测试给出的总分（共 3 次） |

## 97 篇整体结果：2026 年 8 月

| 平台 | 平均绝对误差 | 平均偏差 | 误差 ≤0.5 分 | 误差 ≤1 分 | 误差超过 1 分 |
|---|---|---|---|---|---|
| IELTS Writing Practice | 0.53 | -0.27 | 74.2%（72/97） | 93.8%（91/97） | 6 |
| IELTSWritingChecker.org | 0.57 | -0.38 | 70.1%（68/97） | 86.6%（84/97） | 13 |
| ChatGPT | 0.88 | -0.85 | 46.4%（45/97） | 76.3%（74/97） | 23 |
| Engnovate | 0.94 | -0.86 | 39.2%（38/97） | 73.2%（71/97） | 26 |
| Writing9 | 1.72 | -1.58 | 19.6%（19/97） | 35.1%（34/97） | 63 |

8 月时，IELTS Writing Practice 的平均绝对误差比 IELTSWritingChecker.org 低 0.036 分（前者减后者为 -0.036）。配对 bootstrap 的 95% 区间是 -0.119 到 +0.046，包含 0，所以在这个样本量下两者分不出高下。这两家都明显比 ChatGPT、Engnovate 和 Writing9 更接近官方分。按任务、模块、来源和剑雅 20/21 子集的拆分，以及两两比较，见 [`results/metrics.md`](results/metrics.md)，8 月和 12 月各有一份。

## 文件

| 路径 | 内容 |
|---|---|
| `data/scores.csv` | 每篇一行：来源、出处定位、官方分、五个平台的分数（2026 年 8 月和 12 月） |
| `scripts/compute_metrics.py` | 从 CSV 重算全部指标（Python 3，只用标准库） |
| `results/metrics.md`、`results/metrics.json` | 脚本输出 |

各列含义见英文 README。Writing9 显示低于 4 分（`<4`）时，`writing9` 列按 3.5 计，记录下来的原值另存在 `writing9_displayed` 列。没有标日期的列是 8 月的分数。

## 方法

- **参照分**：每篇作文公开的官方总分。不比较四项小分。
- **采集**：每个分数都是作文连同题目一起提交后得到的；平台接受 Task 1 图表时一并提供。8 月的列里，每个平台对每篇作文记录一个分数，全部在 2026 年 8 月 30 日前采集完毕。2026 年 12 月的列里，IELTS Writing Practice 和 IELTSWritingChecker.org 每篇各有三个分数，ChatGPT 每篇一个。题目和作文文本是从原始资料转录的，不同平台之间可能有细微的转录差异。
- **对应关系**：Writing9 和 Engnovate 的分数记录在一张按来源排序的表里，只有剑雅 20/21 的行写明了书号、Test 和 Task。其余行按来源顺序对应到作文 ID：录表的人已确认，表里每组的行就是按资料原顺序录入的；每一行的任务类型和官方分也都与对应结果一致。
- **Writing9**：它的公开流程不接受学术类 Task 1 的图表；显示 `<4` 时按 3.5 计，即该区间的上限。
- **12 月的数字**：IELTS Writing Practice 和 IELTSWritingChecker.org 的每个数字都是三次结果的平均。做两两比较时，它们在每篇上的误差取三次绝对误差的平均；这些值的平均正好等于平均绝对误差。ChatGPT 用 `chatgpt_2026_12` 列。Engnovate 和 Writing9 用 8 月的分数。

## 局限

- 97 篇样本不大。平均绝对误差相差约 0.1 分以内的平台，这份数据无法可靠区分。
- 8 月每个平台对每篇只评了一次；12 月 IELTS Writing Practice 和 IELTSWritingChecker.org 每篇各评了三次，ChatGPT 评了一次。重复评分结果可能不同。
- 8 月的分数反映各平台截至 2026 年 8 月 30 日的状态，12 月的分数反映 IELTS Writing Practice、IELTSWritingChecker.org 和 ChatGPT 在 2026 年 12 月的状态。Engnovate 和 Writing9 没有重新测试，此后可能有变化。
- 较早公开的作文可能出现在模型训练数据里。剑雅 20/21 子集降低了这种风险，但不能排除。
- 自动评分是估计，不是官方雅思成绩。

作文原文、题目、图表和考官评语的版权属于各出版方，这里不收录。可以用 `source` 和 `locator` 两列找到原文。

## 许可与引用

数据（`data/`、`results/`）采用 [CC BY 4.0](LICENSE-DATA)，代码采用 [MIT](LICENSE-CODE)。引用方式见英文 README。问题与勘误：support@ieltswritingpractice.app
