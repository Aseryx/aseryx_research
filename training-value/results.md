# Training value: results

Written from our working repository by a script. Readiness is layer 1 of an Aseryx quality certificate, a proven 0 to 100 rating of how clean a file is. The predictive signal is layer 2, an attested reading of how well the labels can be predicted from the other columns. Differences are computed before rounding, so one can differ by 0.1 from the difference of the rounded figures beside it.

## Correction

In research-2026-12-v2, the accuracies of the damaged-copy test (`track-l.csv`) did not count a correct answer as right when the table wrote it in quotes. They are corrected here: each set's accuracy is about 0.3 to 1 point higher. The order of the training sets on each model and the rank agreements are unchanged.

## Summary

- **MedCalc (new in this release).** Models fine-tuned on a clean set and on sets with 15% and 30% of the answers wrong ranked in that order under both training methods: at a reply cap of 4,096 tokens 54.7%, 49.1% and 39.6% under explanation training, 61.8%, 57.6% and 43.6% under expanded training. The order under explanation training was predicted before its first training; the prediction for expanded training is not part of this record. The predictive signal of four label tables, read before training, ranks the sets the same way. The step from clean to 15% wrong is inside seed noise under both training methods (+5.6 and +4.2 points).
- **Damaged copies.** On models fine-tuned on clean and damaged copies of 29 tables, the rank agreement (Spearman's correlation) of the predictive signal with accuracy was 0.9 on Qwen3-1.7B and 0.975 on Qwen3.5-9B; that of readiness was 0.7 and 0.2.
- **Choosing training data.** The predictive signal's five of ten blocks held no damaged block in 87 of 87 pools with wrong labels flipped at random, and in those tests models trained on its pick scored higher on average than models trained on random blocks: with classic models at 30% flipped labels by +0.042 AUC (tree) and +0.013 (logistic regression), and in the language-model test with repeated training items by 81.5% against 78.1% accuracy, level with all ten blocks (80.8%) on half the rows. Where labels were flipped in one direction, 7 of 15 pools (11 blocks) held a damaged block. On 9 CleanML tasks with inconsistent values, missing values or outliers it did no better than chance.

One limit holds for all three: **the predictive signal measures how predictable the labels are, not whether they are correct.** A table whose wrong labels follow a pattern is predictable, and can score high.

## Test 1: damaged copies of tables

Do the two readings agree with what a model learns?

### Setup

Each model was fine-tuned on five training sets of 29 tables: one clean set and four damaged copies of it. The damaged sets of Qwen3-1.7B flip 5%, 30%, 60% and 80% of the labels. Those of Qwen3.5-9B flip 15% and 30%, duplicate rows at 30%, and blank cells at 30%. A set's accuracy is the mean over the training seeds on 2,400 row-prediction questions, and its readings are the means over its 29 tables, read with the engine build released as version 0.14.0. The rank agreement is Spearman's correlation between the five accuracies and the five readings: 1 means the reading orders the five sets as the model's accuracy does.

### Results

| Model | Sets | Predictive signal | Readiness |
|---|---|---|---|
| Qwen3-1.7B | 5 | 0.900 | 0.700 |
| Qwen3.5-9B | 5 | 0.975 | 0.200 |

The predictive signal is close to the model's order on both models (0.9 and 0.975). Readiness is further from it: 0.7 on Qwen3-1.7B and 0.2 on Qwen3.5-9B. On Qwen3.5-9B, flipping 30% of the labels left readiness at 95.3 against 95.7 for the clean set while accuracy fell from 60.5% to 48.2%, and the predictive signal fell from 87.3% to 64.5%. Duplicating rows at 30% lowered readiness to 71.2 and accuracy only to 57.3%, and left the predictive signal at 87.3%. Blank cells at 30% lowered readiness to 69.6 and accuracy to 56.6%.

### What this does not show

- **Readiness did not follow Qwen3.5-9B.** Its rank agreement with accuracy was 0.2 there and 0.7 on Qwen3-1.7B. Flipped labels barely moved it.
- **Each rank agreement rests on five training sets per model.** The sets of Qwen3.5-9B mix three kinds of damage, so its agreement is not a test of one kind.

## Test 2: choosing training data by the predictive signal

Does choosing by the predictive signal pick better training data?

### Setup

Each pool is ten blocks of one table's training rows, five of them damaged and five clean. A way of picking keeps five blocks. The predictive signal reads every block and keeps the five it ranks highest; random keeps five at random; all ten keeps everything. The predictions for each test were written down before its runs. On the selection tables, public tables listed in `tables.csv`, the damage is labels flipped at random. The CleanML tasks come from a public benchmark of data errors and carry its kinds of error.

### Results

**Damaged blocks picked.** The predictive signal's five blocks held no damaged block in 87 of 87 pools with wrong labels flipped at random: 75 on selection tables with classic models (a gradient-boosted tree and a logistic regression; the tree alone on 35 of the pools), and 12 with a fine-tuned language model. Random picks held about 2.5 damaged blocks per pool. The CleanML pools are not among them. On the three CleanML wrong-label tasks the predictive signal's five held a damaged block in 7 of 15 pools (11 blocks). On the 9 CleanML tasks with other kinds of damage they held one in 44 of 45 pools, 2.56 damaged blocks per pool on average against 2.56 for random blocks: no better than chance.

**Classic models.** On 4 selection tables with 30% of the training labels flipped in half of the blocks, 5 pools each, the tree trained on the predictive signal's five blocks beat the tree trained on five random blocks by +0.042 AUC (95% interval [+0.024, +0.067]), and the logistic regression by +0.013 [+0.008, +0.015]. Against all ten blocks the difference is +0.019 [+0.012, +0.027] for the tree: five clean blocks beat ten with half of them damaged. At 15% flipped labels, the predictive signal's pick also beat random under both models (+0.022 and +0.006). Intervals are from a bootstrap over the tables.

On 12 CleanML tasks, with pools of ten blocks, five damaged, the damage cost the models almost nothing, and no way of picking met the pass mark written down before the runs.

**A fine-tuned language model.** Qwen3.5-2B was fine-tuned on two selection tables, with 600 test questions, 3 random draws of the blocks and 2 training seeds. With the training items repeated three times, the predictive signal's five blocks reached 81.5% against 78.1% for five random blocks, a difference of +3.4 points (95% interval [+1.7, +5.0]). All ten blocks reached 80.8%: the predictive signal's five were level with them (+0.7 [-0.6, +1.9]) on half the rows and about half the training steps (282 against 563). None of the 36 runs collapsed to one answer (one class on 90% or more of the questions), and every reply was in the answer format.

An earlier test without the repetition gave 76.8% against 70.7% (+6.1 points, [+4.2, +8.1]), with 7 of 24 runs collapsing to one answer. It used other draws of the blocks, so the two gaps are listed side by side and not compared.

### What this does not show

- **The predictive signal did not find other kinds of damage.** On the 9 CleanML tasks with inconsistent values, missing values or outliers its five did no better than chance at leaving damaged blocks out.
- **The predictive signal's pick was not clean where the labels were flipped in one direction.** The three CleanML wrong-label tasks flip only majority-class labels to the other class, and there its five held a damaged block in 7 of 15 pools (11 blocks). The pools of the selection tables and the language-model tests flipped labels chosen uniformly at random.
- **One small language model, one training method and two tables.** The fine-tuned model in the selection test was Qwen3.5-2B on two tables; this record holds no larger model for that test.
- **Picking did not beat all the data in the language-model test.** The predictive signal's five blocks were level with all ten (+0.7 points, [-0.6, +1.9]). The classic-model tests found them above all ten.
- **Where the damage was cheap, nothing helped.** On the CleanML tasks the models lost almost nothing to the damage: 23 of 24 task and model pairs had no room for any pick to help, even for picking the clean blocks from the answer key.
- **Every pool is blocks of one table.** The tests in this record did not ask whether the predictive signal can rank two different clean datasets.

The twelve CleanML tasks, five pools each. Each task comes as two files, one with the errors and one cleaned, capped here at 10,000 rows; the flipped rows of the wrong-label tasks are counted by comparing the two.

| CleanML task | Kind of damage | Pools where the predictive signal held damage | Damaged blocks per pool, predictive signal | Damaged blocks per pool, random | Majority-class rows flipped |
|---|---|---|---|---|---|
| mislabel_Credit_major | wrong labels | 0 of 5 | 0.0 | 2.2 | 491 of 9,305 |
| mislabel_EEG_major | wrong labels | 5 of 5 | 1.8 | 2.6 | 275 of 5,512 |
| mislabel_USCensus_major | wrong labels | 2 of 5 | 0.4 | 2.8 | 391 of 7,511 |
| mv_Airbnb | missing values | 5 of 5 | 3.0 | 3.0 |  |
| mv_Credit | missing values | 5 of 5 | 2.2 | 2.4 |  |
| mv_Marketing | missing values | 5 of 5 | 2.2 | 2.6 |  |
| mv_USCensus | missing values | 4 of 5 | 2.0 | 2.2 |  |
| inconsistency_Company | inconsistent values | 5 of 5 | 2.8 | 2.8 |  |
| inconsistency_Movie | inconsistent values | 5 of 5 | 2.6 | 2.4 |  |
| inconsistency_Restaurant | inconsistent values | 5 of 5 | 2.6 | 2.4 |  |
| outlier_Airbnb | outliers | 5 of 5 | 2.8 | 2.8 |  |
| outlier_Credit | outliers | 5 of 5 | 2.8 | 2.4 |  |

## Test 3: MedCalc training sets

Was the order of three MedCalc training sets predicted before training?

### Setup

Three training sets were built from the same 2,090 MedCalc notes: clean, 15% of the answers wrong, and 30% wrong. Qwen3.5-9B was fine-tuned on each and scored on 150 test notes, three sampling seeds each. There are two training methods. In explanation training, each training row carries the dataset's written explanation of the note. Expanded training uses a larger set of rows over the same notes, with replay rows, and adapts a wider set of layers. Each damaged set was trained once under each method. The tables below use training seed 42. Under explanation training the clean set was trained a second time, with seed 43; that run is reported only in "What this does not show".

The prediction that the models rank clean above 15% wrong above 30% wrong was written before the first explanation training and time-stamped by DigiCert at 02:44:02 UTC on 2026-12-11 (the files are in `prediction/`). It states that a gap smaller than the spread over sampling seeds counts as no separation. The prediction for expanded training was written before its damaged-set models were trained; it is not part of this record and has no timestamp here.

The prediction file also names the four label tables that are large enough to rank sets (each label table holds one calculator) and states that the predictive signal orders the three sets on each. Those readings were made before any training but before the file was written, so for the tables the file records readings, not a prediction. No size rule for ranking, written before the readings, is part of this record.

### Results

| Training | Reply cap, tokens | Clean | 15% wrong | 30% wrong |
|---|---|---|---|---|
| explanation training | 2,048 | 52.0 | 46.9 | 38.0 |
| explanation training | 4,096 | 54.7 | 49.1 | 39.6 |
| expanded training | 2,048 | 61.8 | 57.3 | 43.6 |
| expanded training | 4,096 | 61.8 | 57.6 | 43.6 |

Accuracy in percent over the 450 replies of each set. Each step below is in points, with a bootstrap 95% interval over the notes and the larger of the two sets' seed spreads. Under the rule written with the prediction, a step separates the sets only when it is larger than that spread.

| Training | Reply cap, tokens | Step | Difference | 95% interval | Larger seed spread | Separated by the rule |
|---|---|---|---|---|---|---|
| explanation training | 2,048 | clean over 15% wrong | +5.1 | [+2.0, +8.4] | 6.7 | no |
| explanation training | 2,048 | 15% wrong over 30% wrong | +8.9 | [+4.7, +13.1] | 3.3 | yes |
| explanation training | 2,048 | clean over 30% wrong | +14.0 | [+9.6, +18.4] | 6.7 | yes |
| explanation training | 4,096 | clean over 15% wrong | +5.6 | [+2.2, +8.9] | 6.7 | no |
| explanation training | 4,096 | 15% wrong over 30% wrong | +9.6 | [+4.9, +14.2] | 4.0 | yes |
| explanation training | 4,096 | clean over 30% wrong | +15.1 | [+10.2, +19.8] | 6.7 | yes |
| expanded training | 2,048 | clean over 15% wrong | +4.4 | [+0.7, +8.2] | 11.3 | no |
| expanded training | 2,048 | 15% wrong over 30% wrong | +13.8 | [+8.9, +18.9] | 6.0 | yes |
| expanded training | 2,048 | clean over 30% wrong | +18.2 | [+12.9, +23.6] | 11.3 | yes |
| expanded training | 4,096 | clean over 15% wrong | +4.2 | [+0.4, +8.0] | 11.3 | no |
| expanded training | 4,096 | 15% wrong over 30% wrong | +14.0 | [+8.9, +19.1] | 6.0 | yes |
| expanded training | 4,096 | clean over 30% wrong | +18.2 | [+12.9, +23.6] | 11.3 | yes |

The predictive signal, in percent, of the four tables large enough to rank sets (explanation training: means over three damaged copies; expanded training: one copy):

| Training | Table | Rows | Clean | 15% wrong | 30% wrong |
|---|---|---|---|---|---|
| explanation training | CHA2DS2-VASc | 493 | 85.7 | 73.5 | 66.9 |
| explanation training | HEART | 184 | 85.9 | 77.1 | 65.4 |
| explanation training | SIRS | 207 | 84.5 | 74.9 | 68.7 |
| explanation training | Wells' PE | 410 | 79.8 | 71.7 | 66.0 |
| expanded training | CHA2DS2-VASc | 493 | 85.7 | 76.8 | 70.2 |
| expanded training | HEART | 184 | 85.8 | 78.3 | 67.0 |
| expanded training | SIRS | 207 | 84.5 | 75.2 | 69.2 |
| expanded training | Wells' PE | 410 | 82.0 | 73.5 | 71.0 |

The Wells' PE table of expanded training writes some labels as `3` where that of explanation training writes `3.0`, which is why its clean reading differs; read as numbers the two tables are the same.

Of the 13 label tables of explanation training, 11 rank the three sets in order by their means. Caprini (39.2, 43.6, 45.3) and HAS-BLED (46.5, 55.3, 58.2) go the other way. All 13 label tables, the 4 above and 9 smaller ones, are in `medcalc.csv`.

### What this does not show

- **The step from clean to 15% wrong is inside seed noise under both training methods.** At 4,096 tokens it is +5.6 points against a seed spread of 6.7 under explanation training, and +4.2 against 11.3 under expanded training. The paired interval is above zero in both. The second training seed of the clean explanation model scored 51.3%, +2.2 points over the 15% set, with an interval of [-2.4, +6.9].
- **The order is not established per MedCalc calculator.** Each has 10 test notes. Only on SIRS is every step clear under both training methods. Under explanation training the Wells' PE means are in order too, but the interval of its step from clean to 15% wrong includes zero.
- **The predictive signal did not rank every table built for these sets.** A second group of rows, made from the base model's own replies to 1,275 notes, was read but its damaged sets were never used for training. There the predictive signal ranked the sets on CHA2DS2-VASc (337 rows: clean 84.3; 15% wrong 70.7, 68.4 and 67.4; 30% wrong 63.7, 65.5 and 65.4) and did not rank them on Wells' PE (191 rows: clean 62.2; 15% wrong 59.0, 61.2 and 65.9; 30% wrong 56.2, 62.4 and 61.0).
- **The gain of expanded training over explanation training cannot be attributed to labels.** Its clean model scored 61.8% against 54.7% at 4,096 tokens, and the two differ in their training rows and in the layers adapted.
