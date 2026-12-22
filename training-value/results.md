# Training value: results

Written from our working record by a script. Readiness is layer 1 of an Aseryx quality certificate, a proven 0 to 100 rating of how clean a file is. The predictive signal is layer 2, an attested reading of how well the labels can be predicted from the other columns.

## Do the readings agree with what a model learns?

Each model was fine-tuned on five training sets of 29 tables: one clean set and four damaged copies of it. The 1.7B model's damaged sets flip 5%, 30%, 60% and 80% of the labels. The 9B model's flip 15% and 30%, duplicate rows at 30%, and blank cells at 30%. A set's accuracy is the mean over the training seeds on 2,400 row-prediction questions, and its readings are the means over its 29 tables, from the build that became 0.14.0. The rank agreement is Spearman's coefficient between the five accuracies and the five readings: 1 means the reading orders the five sets as the model's accuracy does.

| Model | Sets | Predictive signal | Readiness |
|---|---|---|---|
| Qwen3 1.7B | 5 | 0.900 | 0.700 |
| Qwen3.5 9B | 5 | 0.975 | 0.200 |

The predictive signal is close to the model's order on both models (0.9 and 0.975). Readiness is further from it: 0.7 on the Qwen3 1.7B and 0.2 on the Qwen3.5 9B. On the Qwen3.5 9B, flipping 30% of the labels left readiness at 95.3 against 95.7 for the clean set while accuracy fell from 59.5% to 47.3%, and the predictive signal fell from 87.3% to 64.5%. Duplicating rows at 30% lowered readiness to 71.2 and accuracy only to 56.3%, and left the predictive signal at 87.3%. Blank cells at 30% lowered readiness to 69.6 and accuracy to 55.5%.

## Does choosing training data by the predictive signal pick better data?

The Track T tests and the language-model tests below use pools of ten blocks of one table's training rows, five carrying flipped labels and five clean. A way of picking keeps five blocks. The predictive signal reads every block and keeps the five it ranks highest; random keeps five at random; all ten keeps everything. The predictions for each test were written down before its runs.

**Damaged blocks picked.** The predictive signal's five blocks held no damaged block in 87 of 87 pools: 75 on Track T tables with classic models (a gradient-boosted tree and a logistic regression; the tree alone on 35 of the pools), and 12 with a fine-tuned language model. Random picks held about 2.5 damaged blocks per pool. The pools of the three CleanML wrong-label tasks are not among them: there the predictive signal's five held a damaged block in 7 of 15 pools (11 blocks), as the Classic models section says.

### Classic models

On 4 Track T tables with 30% of the training labels flipped in half of the blocks, 5 pools each, the tree trained on the predictive signal's five blocks beat the tree trained on five random blocks by +0.042 AUC (95% interval [+0.024, +0.067]), and the logistic regression by +0.013 [+0.008, +0.015]. Against all ten blocks the difference is +0.019 [+0.012, +0.027] for the tree: five clean blocks beat ten with half of them damaged. At 15% flipped labels, the predictive signal's pick also beat random under both models (+0.022 and +0.006). Intervals are from a bootstrap over the tables.

On 12 public CleanML tasks, with pools of ten blocks, five damaged, the damage cost the models almost nothing, and no way of picking met a registered bar: 23 of 24 task and model pairs had no room for any pick to help, even for the arm that picks the clean blocks from the answer key. On the three wrong-label tasks, where every flip goes from the majority class to the other, the predictive signal's five held a damaged block in 7 of 15 pools (11 blocks).

### A fine-tuned language model

Qwen3.5-2B fine-tuned on two Track T tables, 600 test questions, 3 block seeds and 2 training seeds. With the training items repeated three times, the predictive signal's five blocks reached 81.5% against 78.1% for five random blocks, a difference of +3.4 points (95% interval [+1.7, +5.0]). All ten blocks reached 80.8%: the predictive signal's five were level with them (+0.7 [-0.6, +1.9]) on half the rows and about half the training steps (282 against 563). 0 of 36 runs answered one class for 90% or more of the questions, and every reply was in the answer format.

An earlier test without the repetition gave 76.8% against 70.7% (+6.1 points, [+4.2, +8.1]), with 7 of 24 runs collapsing to one answer. It used other block seeds, so the two gaps are listed side by side and not compared.

## Was the order of three MedCalc sets predicted before training?

Three training sets were built from the same 2,090 MedCalc notes: clean, 15% of the answers wrong, and 30% wrong. Qwen3.5-9B was fine-tuned on each and scored on 150 test notes, three sampling seeds each. Method C trains on the dataset's written explanation of each note. Method G trains on a larger set of rows over the same notes, with replay rows and a wider set of adapted layers. Each damaged set was trained once under each method.

The prediction, that the models rank clean above 15% wrong above 30% wrong and that the predictive signal of four label tables ranks the sets the same way, was written before method C's first training and time-stamped by DigiCert at 02:44:02 UTC on 2026-12-11 (the files are in `prediction/`). It states that a gap smaller than the spread over sampling seeds counts as no separation. Method G's prediction was written before its damaged-set models were trained; it is not part of this record and has no timestamp here.

| Method | Reply cap, tokens | Clean | 15% wrong | 30% wrong |
|---|---|---|---|---|
| method C | 2,048 | 52.0 | 46.9 | 38.0 |
| method C | 4,096 | 54.7 | 49.1 | 39.6 |
| method G | 2,048 | 61.8 | 57.3 | 43.6 |
| method G | 4,096 | 61.8 | 57.6 | 43.6 |

Accuracy in percent over the 450 replies of each set. Each step below is in points, with a bootstrap 95% interval over the notes and the larger of the two sets' seed spreads. Under the rule written with the prediction, a step separates the sets only when it is larger than that spread.

| Method | Reply cap, tokens | Step | Difference | 95% interval | Larger seed spread | Separated by the rule |
|---|---|---|---|---|---|---|
| method C | 2,048 | clean over 15% wrong | +5.1 | [+2.0, +8.4] | 6.7 | no |
| method C | 2,048 | 15% wrong over 30% wrong | +8.9 | [+4.7, +13.1] | 3.3 | yes |
| method C | 2,048 | clean over 30% wrong | +14.0 | [+9.6, +18.4] | 6.7 | yes |
| method C | 4,096 | clean over 15% wrong | +5.6 | [+2.2, +8.9] | 6.7 | no |
| method C | 4,096 | 15% wrong over 30% wrong | +9.6 | [+4.9, +14.2] | 4.0 | yes |
| method C | 4,096 | clean over 30% wrong | +15.1 | [+10.2, +19.8] | 6.7 | yes |
| method G | 2,048 | clean over 15% wrong | +4.4 | [+0.7, +8.2] | 11.3 | no |
| method G | 2,048 | 15% wrong over 30% wrong | +13.8 | [+8.9, +18.9] | 6.0 | yes |
| method G | 2,048 | clean over 30% wrong | +18.2 | [+12.9, +23.6] | 11.3 | yes |
| method G | 4,096 | clean over 15% wrong | +4.2 | [+0.4, +8.0] | 11.3 | no |
| method G | 4,096 | 15% wrong over 30% wrong | +14.0 | [+8.9, +19.1] | 6.0 | yes |
| method G | 4,096 | clean over 30% wrong | +18.2 | [+12.9, +23.6] | 11.3 | yes |

The predictive signal, in percent, of the four tables large enough to rank sets (method C: means over three damaged copies; method G: one copy):

| Method | Table | Rows | Clean | 15% wrong | 30% wrong |
|---|---|---|---|---|---|
| method C | CHA2DS2-VASc | 493 | 85.7 | 73.5 | 66.9 |
| method C | HEART | 184 | 85.9 | 77.1 | 65.4 |
| method C | SIRS | 207 | 84.5 | 74.9 | 68.7 |
| method C | Wells' PE | 410 | 79.8 | 71.7 | 66.0 |
| method G | CHA2DS2-VASc | 493 | 85.7 | 76.8 | 70.2 |
| method G | HEART | 184 | 85.8 | 78.3 | 67.0 |
| method G | SIRS | 207 | 84.5 | 75.2 | 69.2 |
| method G | Wells' PE | 410 | 82.0 | 73.5 | 71.0 |

Method G's Wells' PE table writes some labels as `3` where method C's writes `3.0`, which is why its clean reading differs; read as numbers the two tables are the same. The smaller tables are in `medcalc.csv`; their order is not the same in all of them.

## What this does not show

- **The predictive signal measures how predictable the labels are, not whether they are correct.** A table whose wrong labels follow a pattern is predictable, and can score high.
- **The step from clean to 15% wrong is inside seed noise under both MedCalc methods.** At 4,096 tokens it is +5.6 points against a seed spread of 6.7 under method C, and +4.2 against 11.3 under method G. The paired interval is above zero in both. Method C's second clean training seed scored 51.3%, +2.2 points over the 15% set, with an interval of [-2.4, +6.9].
- **The order is not established per MedCalc calculator.** Each has 10 test notes; under method C and under method G only SIRS shows the full order.
- **The predictive signal did not rank every table built for these sets.** On the rows of a first plan, replaced before any model trained on its damaged sets, it did not rank the sets on Wells' PE (clean 62.2; 15% wrong 59.0, 61.2 and 65.9).
- **Method G's gain over method C cannot be attributed to labels.** Its clean model scored 61.8% against 54.7% at 4,096 tokens, and the two methods differ in their training rows and in the layers adapted.
- **Readiness did not follow the model on the Qwen3.5 9B.** Its rank agreement with accuracy was 0.2 there and 0.7 on the Qwen3 1.7B. Flipped labels barely moved it.
- **Each rank agreement rests on five training sets per model.** The 9B sets mix three kinds of damage, so its agreement is not a test of one kind.
- **The predictive signal's pick was not clean where the labels were flipped in one direction.** The three CleanML wrong-label tasks flip only majority-class labels to the other class (in the 10,000-row pair files, mislabel_Credit_major: 491 of 9,305 majority-class rows; mislabel_EEG_major: 275 of 5,512 majority-class rows; mislabel_USCensus_major: 391 of 7,511 majority-class rows). There the predictive signal's five held a damaged block in 7 of 15 pools (11 blocks; mislabel_Credit_major 0.0 per pool against 2.2 for random, mislabel_EEG_major 1.8 per pool against 2.6 for random, mislabel_USCensus_major 0.4 per pool against 2.8 for random). The Track T and language-model pools flipped labels chosen uniformly at random.
- **One small language model, one training method and two tables.** The fine-tuned model in the selection test was Qwen3.5-2B on two tables; this record holds no larger model for that test.
- **Picking did not beat all the data in the language-model test.** The predictive signal's five blocks were level with all ten (+0.7 points, [-0.6, +1.9]). The classic-model tests found them above all ten.
- **Where the damage was cheap, nothing helped.** On the CleanML tasks the models lost almost nothing to the damage (23 of 24 task and model pairs had no room).
- **Every pool is blocks of one table.** The tests in this record did not ask whether the predictive signal can rank two different clean datasets.
