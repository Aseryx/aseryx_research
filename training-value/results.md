# Training value: results

Written from our working record by a script. The readiness score is layer 1 of an Aseryx quality certificate, a proven 0 to 100 rating of how clean a file is. Label signal is layer 2, an attested reading of how well the labels can be predicted from the other columns.

## Do the readings agree with what a model learns?

Each model was fine-tuned on five training sets of 29 tables: one clean set and four damaged copies of it. The 1.7B model's damaged sets flip 5%, 30%, 60% and 80% of the labels. The 9B model's flip 15% and 30%, duplicate rows at 30%, and blank cells at 30%. A set's accuracy is the mean over the training seeds on 2,400 row-prediction questions, and its readings are the means over its 29 tables, from the build that became 0.14.0. The rank agreement is Spearman's coefficient between the five accuracies and the five readings: 1 means the reading orders the five sets as the model's accuracy does.

| Model | Sets | Label signal | Readiness score |
|---|---|---|---|
| Qwen3 1.7B | 5 | 0.900 | 0.700 |
| Qwen3.5 9B | 5 | 0.975 | 0.200 |

Label signal is close to the model's order on both models (0.9 and 0.975). The readiness score is further from it: 0.7 on the Qwen3 1.7B and 0.2 on the Qwen3.5 9B. On the Qwen3.5 9B, flipping 30% of the labels left the readiness score at 95.3 against 95.7 for the clean set while accuracy fell from 59.5% to 47.3%, and label signal fell from 87.3% to 64.5%. Duplicating rows at 30% lowered the readiness score to 71.2 and accuracy only to 56.3%, and left label signal at 87.3%. Blank cells at 30% lowered the readiness score to 69.6 and accuracy to 55.5%.

## Does choosing training data by label signal pick better data?

The Track T tests and the language-model tests below use pools of ten blocks of one table's training rows, five carrying flipped labels and five clean. A way of picking keeps five blocks. Label signal reads every block and keeps the five it ranks highest; random keeps five at random; all ten keeps everything. The predictions for each test were written down before its runs.

**Damaged blocks picked.** Label signal's five blocks held no damaged block in 87 of 87 pools: 75 on Track T tables with classic models (a gradient-boosted tree and a logistic regression; the tree alone on 35 of the pools), and 12 with a fine-tuned language model. Random picks held about 2.5 damaged blocks per pool. The pools of the three CleanML wrong-label tasks are not among them: there label signal's five held a damaged block in 7 of 15 pools (11 blocks), as the Classic models section says.

### Classic models

On 4 Track T tables with 30% of the training labels flipped in half of the blocks, 5 pools each, the tree trained on label signal's five blocks beat the tree trained on five random blocks by +0.042 AUC (95% interval [+0.024, +0.067]), and the logistic regression by +0.013 [+0.008, +0.015]. Against all ten blocks the difference is +0.019 [+0.012, +0.027] for the tree: five clean blocks beat ten with half of them damaged. At 15% flipped labels, label signal's pick also beat random under both models (+0.022 and +0.006). Intervals are from a bootstrap over the tables.

On 12 public CleanML tasks, with pools of ten blocks, five damaged, the damage cost the models almost nothing, and no way of picking met a registered bar: 23 of 24 task and model pairs had no room for any pick to help, even for the arm that picks the clean blocks from the answer key. On the three wrong-label tasks, where every flip goes from the majority class to the other, label signal's five held a damaged block in 7 of 15 pools (11 blocks).

### A fine-tuned language model

Qwen3.5-2B fine-tuned on two Track T tables, 600 test questions, 3 block seeds and 2 training seeds. With the training items repeated three times, label signal's five blocks reached 81.5% against 78.1% for five random blocks, a difference of +3.4 points (95% interval [+1.7, +5.0]). All ten blocks reached 80.8%: label signal's five were level with them (+0.7 [-0.6, +1.9]) on half the rows and about half the training steps (282 against 563). 0 of 36 runs answered one class for 90% or more of the questions, and every reply was in the answer format.

An earlier test without the repetition gave 76.8% against 70.7% (+6.1 points, [+4.2, +8.1]), with 7 of 24 runs collapsing to one answer. It used other block seeds, so the two gaps are listed side by side and not compared.

## What this does not show

- **Label signal measures how predictable the labels are, not whether they are correct.** A table whose wrong labels follow a pattern is predictable, and can score high.
- **The readiness score did not follow the model on the Qwen3.5 9B.** Its rank agreement with accuracy was 0.2 there and 0.7 on the Qwen3 1.7B. Flipped labels barely moved it.
- **Each rank agreement rests on five training sets per model.** The 9B sets mix three kinds of damage, so its agreement is not a test of one kind.
- **Label signal's pick was not clean where the labels were flipped in one direction.** The three CleanML wrong-label tasks flip only majority-class labels to the other class (in the 10,000-row pair files, mislabel_Credit_major: 491 of 9,305 majority-class rows; mislabel_EEG_major: 275 of 5,512 majority-class rows; mislabel_USCensus_major: 391 of 7,511 majority-class rows). There label signal's five held a damaged block in 7 of 15 pools (11 blocks; mislabel_Credit_major 0.0 per pool against 2.2 for random, mislabel_EEG_major 1.8 per pool against 2.6 for random, mislabel_USCensus_major 0.4 per pool against 2.8 for random). The Track T and language-model pools flipped labels chosen uniformly at random.
- **One small language model, one training method and two tables.** The fine-tuned model in the selection test was Qwen3.5-2B on two tables; nothing larger has been tested.
- **Picking did not beat all the data in the language-model test.** Label signal's five blocks were level with all ten (+0.7 points, [-0.6, +1.9]). The classic-model tests found them above all ten.
- **Where the damage was cheap, nothing helped.** On the CleanML tasks the models lost almost nothing to the damage (23 of 24 task and model pairs had no room).
- **Every pool is blocks of one table.** The tests did not ask whether label signal can rank two different clean datasets.
