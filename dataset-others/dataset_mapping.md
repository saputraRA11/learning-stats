# Dataset Mapping

This file maps the dataset URLs from `main.txt` to the learning modules listed in `goals.txt`.

## Module 1: Introduction to Machine Learning
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/AB_NYC_2019.csv`
  - Use for basic EDA, feature exploration, and simple model demonstrations.
- `https://raw.githubusercontent.com/alexeygrigorev/mlbookcamp-code/master/chapter-02-car-price/data.csv`
  - Use for introductory regression examples and pipeline building.
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/laptops.csv`
  - Use for data understanding, cleaning, and initial analysis.

## Module 2: Machine Learning for Regression
- `https://raw.githubusercontent.com/alexeygrigorev/mlbookcamp-code/master/chapter-02-car-price/data.csv`
  - Classic regression dataset for target price prediction.
- `https://www.kaggle.com/datasets/camnugent/california-housing-prices`
  - Regression dataset for housing price prediction.
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/housing.csv`
  - Regression dataset for house price prediction and feature engineering.
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/car_fuel_efficiency.csv`
  - Regression dataset for predicting fuel efficiency.

## Module 3: Machine Learning for Classification
- `https://raw.githubusercontent.com/alexeygrigorev/mlbookcamp-code/master/chapter-06-trees/CreditScoring.csv`
  - Credit scoring classification dataset.
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/AER_credit_card_data.csv`
  - Credit card classification dataset.
- `https://www.kaggle.com/datasets/kapturovalexander/bank-credit-scoring/data`
  - Bank credit scoring classification dataset.
- `https://archive.ics.uci.edu/static/public/222/bank+marketing.zip`
  - Bank marketing classification dataset.
- `https://www.kaggle.com/datasets/idowuadamo/students-performance-in-2024-jamb`
  - Student performance classification dataset.
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/course_lead_scoring.csv`
  - Lead scoring classification dataset.
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/AB_NYC_2019.csv`
  - Airbnb classification example (e.g. room type or neighbourhood classification).

## Module 4: Evaluation Metrics for Classification
Use the same classification datasets from Module 3 to compute and compare metrics such as accuracy, precision, recall, F1-score, and ROC AUC.
- `https://raw.githubusercontent.com/alexeygrigorev/mlbookcamp-code/master/chapter-06-trees/CreditScoring.csv`
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/AER_credit_card_data.csv`
- `https://www.kaggle.com/datasets/kapturovalexander/bank-credit-scoring/data`
- `https://archive.ics.uci.edu/static/public/222/bank+marketing.zip`
- `https://www.kaggle.com/datasets/idowuadamo/students-performance-in-2024-jamb`
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/course_lead_scoring.csv`
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/AB_NYC_2019.csv`

## Module 6: Decision Trees & Ensemble Learning
Use classification datasets for tree-based models and ensemble learning.
- `https://raw.githubusercontent.com/alexeygrigorev/mlbookcamp-code/master/chapter-06-trees/CreditScoring.csv`
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/AER_credit_card_data.csv`
- `https://www.kaggle.com/datasets/kapturovalexander/bank-credit-scoring/data`
- `https://archive.ics.uci.edu/static/public/222/bank+marketing.zip`
- `https://www.kaggle.com/datasets/idowuadamo/students-performance-in-2024-jamb`
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/course_lead_scoring.csv`
- `https://raw.githubusercontent.com/alexeygrigorev/datasets/master/AB_NYC_2019.csv`

## Module 8: Neural Networks & Deep Learning
Use image datasets for neural network and deep learning practice.
- `https://github.com/alexeygrigorev/large-datasets/releases/download/dogs-cats/train.zip`
- `https://github.com/alexeygrigorev/dino-or-dragon/releases/download/data/dino-dragon.zip`
- `https://github.com/SVizor42/ML_Zoomcamp/releases/download/bee-wasp-data/data.zip`
- `https://github.com/SVizor42/ML_Zoomcamp/releases/download/straight-curly-data/data.zip`

## Expanded Coverage

The modules below fill data and validation patterns that are weak or absent in the original mapping. The task for each dataset follows its official source; do not invent a different target or business problem.

## Module 9: Multiclass Tabular Learning at Scale

- `https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_covtype.html`
  - Dataset: Forest Covertypes.
  - Official task: predict the dominant forest cover type.
  - Structure: 581,012 samples, 54 features, 7 classes.
  - Learn: multinomial logistic regression, random forest, histogram gradient boosting, and scalable boosting.
  - Evaluate: macro-F1, weighted-F1, per-class recall, confusion matrix, training time, and inference time.
  - Best practice: use stratified splits; inspect minority-class recall rather than accuracy alone.

## Module 10: Sparse Text Classification

- `https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_20newsgroups.html`
  - Dataset: 20 Newsgroups.
  - Official task: classify posts into 20 newsgroup topics.
  - Structure: 18,846 text documents with an official train/test division based on posting time.
  - Learn: CountVectorizer, TF-IDF, Multinomial Naive Bayes, logistic regression, and linear SVM.
  - Evaluate: macro-F1, per-class recall, confusion matrix, and sparse inference cost.
  - Best practice: load with `remove=('headers', 'footers', 'quotes')` to reduce metadata shortcuts documented by scikit-learn; fit the vectorizer only on training data.

- `https://archive.ics.uci.edu/dataset/228/sms+spam+collection`
  - Dataset: UCI SMS Spam Collection.
  - Official task: classify 5,574 short messages as `ham` or `spam`.
  - Learn: TF-IDF, Multinomial/Bernoulli Naive Bayes, logistic regression, and linear SVM.
  - Evaluate: precision, recall, PR-AUC, confusion matrix, and false-positive inspection.
  - Best practice: keep vectorization inside the pipeline and document that messages are not chronologically sorted.

## Module 11: Multilabel Learning

- `https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_rcv1.html`
  - Dataset: Reuters Corpus Volume I (RCV1-v2).
  - Official task: assign one or more topic labels to each newswire story.
  - Structure: 804,414 samples, 47,236 sparse features, 103 labels; a sample can have up to 17 labels.
  - Learn: one-vs-rest linear classifiers, multilabel binarization, label-wise thresholds, and sparse computation.
  - Evaluate: micro-F1, macro-F1, samples-F1, precision@k, recall@k, and per-label support.
  - Best practice: use the documented nearly chronological split; do not convert this task into single-label classification.
  - Resource note: compressed download is approximately 656 MB, so use it after Module 10.

## Module 12: Time-Aware Validation & Forecasting

- `https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset`
  - Dataset: UCI Bike Sharing.
  - Official task: regression of hourly/daily bike rental counts using time, weather, and seasonal information.
  - Structure: 17,389 observations and 13 features.
  - Learn: seasonal-naive baseline, time features, lag features, linear models, tree boosting, exponential smoothing, and ARIMA-family models.
  - Evaluate: MAE/RMSE per horizon and rolling/expanding-window backtests.
  - Best practice: split chronologically; create lag and rolling features using past observations only; never use a random split for the forecasting experiment.

## Module 13: Unsupervised Clustering

- `https://archive.ics.uci.edu/dataset/352/online+retail`
  - Dataset: UCI Online Retail.
  - Official source tasks include clustering on 541,909 sequential transactions.
  - Learn: source-referenced RFM customer segmentation, scaling, K-Means, hierarchical clustering, and DBSCAN where appropriate.
  - Evaluate: silhouette/Davies-Bouldin as diagnostics, cluster stability across resamples, size distribution, and source-grounded profile interpretation.
  - Best practice: define the unit as customer before modeling, aggregate transactions without using future periods, and do not treat cluster IDs as ground-truth labels.

## Module 14: Anomaly Detection

- `https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_kddcup99.html`
  - Dataset: KDD Cup 1999 network records.
  - Official loader task: network-activity classification; scikit-learn also uses its classical subsets for outlier-detector evaluation.
  - Structure: 4,898,431 samples, 41 features, 23 classes in the full data.
  - Learn: statistical threshold baseline, Isolation Forest, Local Outlier Factor, and One-Class SVM.
  - Evaluate: precision-recall curve, average precision, recall at a fixed false-positive budget, and alert volume.
  - Best practice: use the `SA` or `SF` subsets for anomaly exercises. Do not use the full default class distribution as a realistic anomaly benchmark; scikit-learn documents that its abnormal proportion is unrealistic for unsupervised anomaly detection.

## Module 15: Ranking & Recommendation

- `https://files.grouplens.org/datasets/movielens/ml-100k.zip`
  - Dataset: MovieLens 100K, a stable GroupLens benchmark.
  - Official context: movie ratings collected from the MovieLens recommendation service.
  - Structure: 100,000 ratings from 1,000 users on 1,700 movies.
  - Learn: popularity baseline, user/item bias, neighborhood collaborative filtering, matrix factorization, and candidate ranking.
  - Evaluate: rating prediction with MAE/RMSE only as an introduction; ranking with Precision@K, Recall@K, MAP@K, or NDCG@K.
  - Best practice: split within user while respecting timestamps, keep unseen interactions for evaluation, prevent the same interaction entering train and test, and compare against popularity.
  - License note: read the included GroupLens README and terms before use or redistribution.

## Module 16: Grouped / Subject-Based Generalization

- `https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones`
  - Dataset: UCI Human Activity Recognition Using Smartphones.
  - Official task: classify six activities from smartphone accelerometer and gyroscope signals.
  - Structure: 10,299 windows, 561 features, collected from 30 subjects.
  - Learn: multinomial logistic regression, linear SVM, random forest, and compact neural networks.
  - Evaluate: macro-F1, per-activity recall, and subject-level variability.
  - Best practice: keep subjects disjoint across train and test. Use the official subject-based 70%/30% partition or GroupKFold/Leave-One-Group-Out; never randomly split overlapping windows across subjects.

## Module 17: Production Drift & Online Evaluation

- `https://moa.cms.waikato.ac.nz/datasets/`
  - Dataset: Electricity/ELEC2 from the Australian New South Wales electricity market.
  - Official task: classify whether electricity price changes relative to a moving average of the previous 24 hours.
  - Structure: 45,312 temporally ordered instances, one every 30 minutes.
  - Learn: chronological baseline, incremental logistic/SGD, Hoeffding Tree, adaptive ensembles, and drift detectors such as ADWIN or Page-Hinkley.
  - Evaluate: prequential `predict-then-update`, rolling accuracy/loss, drift-alarm history, recovery time, and false alarms.
  - Best practice: preserve stream order, compare static and adaptive models, and separate data drift from performance/concept drift. Do not shuffle or use ordinary random cross-validation.

## Module 18: Learning to Rank

- `https://www.microsoft.com/en-us/research/project/mslr/`
  - Dataset: Microsoft MSLR-WEB10K.
  - Official task: rank query–URL pairs using relevance judgments from `0` (irrelevant) to `4` (perfectly relevant).
  - Structure: 10,000 queries; each query–URL pair has 136 features; the source supplies five query-disjoint folds.
  - Learn: pointwise regression/classification baseline, pairwise ranking, LambdaMART/LightGBM Ranker, and XGBoost rank objectives.
  - Evaluate: NDCG@K, MAP, and Precision@K per query.
  - Best practice: keep every `qid` wholly inside one split; use the official train/validation/test fold definitions; never split individual query–URL rows randomly.
  - License note: the Microsoft source requires accepting its dataset agreement.

## Module 19: Multiclass Vision & Semantic Segmentation

- `https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.OxfordIIITPet.html`
  - Dataset: Oxford-IIIT Pet through the official Torchvision loader.
  - Official targets: one of 37 pet categories and/or a segmentation trimap.
  - Learn classification: transfer learning with ResNet/EfficientNet-style backbones.
  - Learn segmentation: encoder–decoder/U-Net-style segmentation and transfer learning.
  - Evaluate classification: macro-F1, per-class recall, confusion matrix, and top-k accuracy.
  - Evaluate segmentation: pixel accuracy, Intersection-over-Union, and Dice score.
  - Best practice: use the documented `trainval`/`test` split and apply identical geometric transforms to image and mask.

## Module 20: Object Detection & Instance Segmentation

- `https://cocodataset.org/`
  - Dataset: COCO.
  - Official tasks include object detection, instance/panoptic segmentation, keypoints, and captioning.
  - Structure: 330K images, more than 200K labeled, 1.5 million object instances, and 80 object categories.
  - Learn: transfer learning with Faster R-CNN/RetinaNet/YOLO-family detectors and Mask R-CNN-style instance segmentation.
  - Evaluate: official COCO AP across IoU thresholds, AP50/AP75, and size-based AP.
  - Best practice: begin with a documented subset because the complete dataset is large; preserve official train/validation annotations and use the official evaluator.

## Module 21: Information Retrieval & RAG Evaluation

- `https://github.com/beir-cellar/beir`
  - Dataset family: BEIR; begin with its SciFact dataset.
  - Official benchmark task: retrieve relevant corpus documents for each query using supplied relevance judgments (`qrels`).
  - SciFact is a small entry point; BEIR originally covers 18 retrieval datasets across different domains/tasks.
  - Learn: BM25 baseline, dense bi-encoder retrieval, approximate nearest-neighbor indexing, and cross-encoder reranking.
  - Evaluate: Recall@K, NDCG@K, MAP, MRR where supported, latency, and index size.
  - Best practice: keep corpus, queries, and qrels roles intact; do not evaluate RAG only by fluency of generated answers; verify dataset licenses as BEIR redistributes datasets from multiple owners.

## Module 22: Audio Classification

- `https://www.tensorflow.org/datasets/catalog/speech_commands`
  - Dataset: Speech Commands.
  - Official task: limited-vocabulary keyword spotting with target words, unknown words, silence, and background noise.
  - Structure in the documented TFDS version: 85,511 train, 10,102 validation, and 4,890 test examples across 12 labels.
  - Learn: log-mel spectrogram + CNN baseline, transfer learning from audio encoders, and compact deployment models.
  - Evaluate: macro-F1, per-command recall, confusion matrix, and false accepts on unknown/noise.
  - Best practice: use official splits and preserve speaker separation where metadata permits; include silence/unknown/noise in evaluation.

## Module 23: Graph Machine Learning

- `https://ogb.stanford.edu/docs/nodeprop/`
  - Dataset: Open Graph Benchmark `ogbn-arxiv`.
  - Official task: predict the subject area of arXiv papers in a directed citation graph.
  - Learn: non-graph feature baseline, label propagation, GraphSAGE/GCN/GAT-style message passing, and neighborhood sampling.
  - Evaluate: the official OGB evaluator and official temporal split.
  - Best practice: preserve graph edges and official split; compare GNNs against a feature-only baseline; avoid randomly splitting nodes because the benchmark supplies a time-based generalization setting.

## Coverage Matrix

| Previously weak aspect | Added dataset | Required split/evaluation pattern |
|---|---|---|
| Multiclass tabular at scale | Forest Covertypes | Stratified; macro/per-class metrics |
| Sparse text | 20 Newsgroups | Official time-based train/test; leakage-safe vectorization |
| Multilabel | RCV1 | Nearly chronological; micro/macro/samples metrics |
| Time-aware validation | Bike Sharing | Chronological rolling/expanding windows |
| Forecasting | Bike Sharing | Seasonal baseline; horizon-aware backtesting |
| Clustering without target | Online Retail | Time-bounded aggregation; stability, no fake ground truth |
| Anomaly detection | KDDCup99 `SA`/`SF` | Precision-recall and fixed false-positive budget |
| Ranking/recommendation | MovieLens 100K | Timestamp-aware per-user holdout; ranking@K |
| Grouped/subject split | UCI HAR | Subject-disjoint split/GroupKFold |
| Production drift | Electricity/ELEC2 | Ordered prequential evaluation |
| Binary short text | SMS Spam Collection | Stratified classification; false-positive analysis |
| Learning to rank | MSLR-WEB10K | Query-disjoint official folds; NDCG/MAP |
| Multiclass image classification | Oxford-IIIT Pet | Official trainval/test; macro/per-class metrics |
| Semantic segmentation | Oxford-IIIT Pet | Paired image-mask transforms; IoU/Dice |
| Object/instance detection | COCO | Official split/evaluator; COCO AP |
| Retrieval/RAG | BEIR SciFact | Qrels-based Recall/NDCG/MAP; retrieval before generation |
| Audio classification | Speech Commands | Official splits; unknown/noise false-accept analysis |
| Graph ML | OGBN-Arxiv | Official temporal node split/evaluator |
