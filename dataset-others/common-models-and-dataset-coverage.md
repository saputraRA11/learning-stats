# Common Models and Dataset Coverage

## Cara membaca dokumen

Tidak ada daftar objektif yang memuat “semua model yang paling umum di setiap perusahaan”. Model yang dipakai bergantung pada industri, tipe data, latency, regulasi, ukuran data, dan kemampuan tim. Daftar ini menggunakan ruang lingkup berikut:

- keluarga model general-purpose yang sering dijumpai dalam pekerjaan data science/ML engineering;
- model specialist yang umum pada tim text, vision, recommendation, audio, graph, atau streaming;
- model riset/niche tidak dimasukkan hanya untuk memperpanjang daftar;
- satu algoritma tidak dianggap dikuasai hanya karena dapat dijalankan dengan library.

Legenda coverage:

- **Penuh**: tersedia dataset dengan task, split, dan metric yang tepat untuk memahami model.
- **Belajar**: dataset cukup untuk mempelajari mekanisme, tetapi belum mewakili skala/kompleksitas production.
- **Spesialis**: relevan hanya setelah jalur inti selesai.
- **Tidak perlu dataset baru**: model dapat dibandingkan pada target resmi dataset yang sudah ada.

---

# Ringkasan coverage

```text
MODEL FAMILIES
├── tabular regression                 → tercakup
├── tabular classification             → tercakup
├── class imbalance dan calibration    → tercakup
├── tree ensembles dan boosting        → tercakup
├── dimensionality reduction           → tercakup
├── clustering                         → tercakup
├── anomaly detection                  → tercakup
├── forecasting                        → tercakup
├── online learning dan drift          → tercakup
├── recommender systems                → tercakup
├── learning to rank                   → tercakup
├── text classification                → tercakup
├── multilabel text                    → tercakup
├── retrieval/RAG retrieval layer      → tercakup
├── image classification               → tercakup
├── semantic segmentation              → tercakup
├── object/instance detection           → tercakup
├── audio classification               → tercakup sebagai specialist
└── graph machine learning              → tercakup sebagai specialist
```

Dataset sekarang mencakup semua keluarga model dalam daftar inti dan specialist track di dokumen ini. “Tercakup” tidak berarti satu kali eksperimen cukup untuk production mastery.

---

# 1. Baseline models

Baseline wajib dibuat sebelum model lain.

| Model | Kegunaan | Dataset | Coverage |
|---|---|---|---|
| Mean/Median regressor | Baseline regresi | Car Fuel, Laptops, Housing, JAMB | Penuh |
| Majority/Prior classifier | Baseline klasifikasi | Lead Scoring, Bank Marketing, AER | Penuh |
| Stratified random classifier | Membandingkan classifier pada imbalance | Bank Marketing, AER | Penuh |
| Seasonal-naive forecast | Baseline time series | Bike Sharing | Penuh |
| Popularity recommender | Baseline rekomendasi/ranking | MovieLens 100K | Penuh |
| BM25 lexical retrieval | Baseline retrieval/RAG | BEIR SciFact | Penuh |

Best practice:

- Baseline memakai split dan metric yang sama dengan model utama.
- Model kompleks yang tidak mengalahkan baseline belum memberikan nilai.

---

# 2. Linear and generalized linear models

## Model umum

- Ordinary Least Squares/Linear Regression.
- Ridge Regression.
- Lasso Regression.
- Elastic Net.
- Logistic Regression binary dan multinomial.
- SGD Regressor/Classifier untuk data besar atau sparse.
- Poisson, Gamma, dan Tweedie regression untuk target dengan distribusi yang sesuai.
- Huber Regression untuk robust regression.
- Quantile Regression untuk memodelkan conditional quantiles.
- Perceptron sebagai linear online baseline.

## Dataset mapping

| Model | Dataset utama | Hal yang diuji | Coverage |
|---|---|---|---|
| OLS/Ridge/Lasso/Elastic Net | Car Fuel, Car Price, Laptops | Scaling, regularization, coefficient stability | Penuh |
| Logistic Regression | Lead Scoring, Bank Marketing | Encoding, imbalance, threshold, calibration | Penuh |
| Multinomial Logistic | Forest Covertypes, UCI HAR | Multiclass dan per-class error | Penuh |
| SGD linear models | 20 Newsgroups, RCV1 | Sparse high-dimensional computation | Penuh |
| Poisson/Tweedie | Bike Sharing rental count | Count/non-negative target dan deviance | Belajar |
| Huber/Quantile | Car Price, Airbnb price | Long-tail dan asymmetric residual | Belajar |
| Perceptron online | ELEC2 | Incremental learning | Penuh |

Yang harus dipahami:

- objective function;
- hubungan coefficient dan feature scaling;
- L1 vs L2;
- linear decision boundary;
- multicollinearity;
- probability calibration pada logistic regression;
- kapan hubungan linear menjadi underfit.

---

# 3. Discriminant and probabilistic classifiers

## Model umum

- Gaussian Naive Bayes.
- Multinomial Naive Bayes.
- Bernoulli Naive Bayes.
- Linear Discriminant Analysis.
- Quadratic Discriminant Analysis.

| Model | Dataset | Fokus | Coverage |
|---|---|---|---|
| Gaussian NB | Lead Scoring numerik atau UCI HAR | Conditional independence dan Gaussian assumption | Belajar |
| Multinomial/Bernoulli NB | SMS Spam, 20 Newsgroups | Sparse token counts/TF-IDF | Penuh |
| LDA/QDA | Lead Scoring atau subset Covertypes | Shared vs class-specific covariance | Belajar |

Model ini penting untuk memahami probabilistic assumptions dan sebagai baseline cepat, walaupun boosting sering lebih kuat pada tabular production.

---

# 4. Nearest-neighbor and kernel models

## Model umum

- K-Nearest Neighbors Classifier.
- K-Nearest Neighbors Regressor.
- Linear Support Vector Machine.
- Kernel SVM/SVC.
- Support Vector Regression.
- Kernel Ridge Regression.
- Gaussian Process Regression/Classification untuk small-data uncertainty.

| Model | Dataset | Fokus | Coverage |
|---|---|---|---|
| KNN regression | Car Fuel | Scaling, distance, curse of dimensionality | Penuh |
| KNN classification | Lead Scoring | Scaling dan local decision boundary | Penuh |
| Linear SVM | SMS Spam, 20 Newsgroups, UCI HAR | Sparse/multiclass linear margin | Penuh |
| RBF SVM/SVR | Lead Scoring, Car Fuel | Kernel, `C`, `gamma`, scaling | Penuh |
| Kernel Ridge | Car Fuel | Kernelized regression | Belajar |
| Gaussian Process | Laptops/Lead subset | Uncertainty dan cubic scaling | Belajar |

Best practice:

- Scaling harus berada di dalam pipeline.
- Kernel SVM dan Gaussian Process tidak dipaksakan pada dataset sangat besar.
- Tuning dilakukan melalui validation/CV, bukan test.

---

# 5. Decision trees and ensemble models

## Model umum di pekerjaan tabular

- Decision Tree.
- Random Forest.
- Extra Trees.
- Bagging.
- AdaBoost.
- Gradient Boosting.
- Histogram Gradient Boosting.
- XGBoost.
- LightGBM.
- CatBoost.
- Voting Ensemble.
- Stacking Ensemble.

| Model | Dataset | Fokus | Coverage |
|---|---|---|---|
| Decision Tree | CreditScoring, Car Fuel | Split, impurity, pruning/depth | Penuh |
| Random Forest | JAMB, Housing, Bank Marketing | Bagging, feature subsampling, variance | Penuh |
| Extra Trees | JAMB/Car Price | Randomized splits dan variance | Penuh |
| AdaBoost | Lead Scoring | Sequential weak learners | Belajar |
| Gradient/HistGradient Boosting | Housing, Covertypes | Additive trees, learning rate, early stopping | Penuh |
| XGBoost | CreditScoring, Car Fuel | Regularized boosting dan validation watchlist | Penuh |
| LightGBM | Covertypes, MSLR | Histogram boosting dan ranking | Penuh |
| CatBoost | Laptops/Car Price | Native categorical handling | Penuh |
| Voting/Stacking | Lead Scoring atau Housing | Ensemble diversity dan out-of-fold stacking | Belajar |

Best practice:

- Jangan menyamakan impurity importance dengan kausalitas.
- Bandingkan dengan permutation importance pada validation data.
- Gunakan early stopping dengan validation data.
- Stacking harus memakai out-of-fold predictions untuk menghindari leakage.

---

# 6. Neural networks for tabular data

## Model umum

- Multilayer Perceptron.
- Embedding categorical features + MLP.
- Tabular deep-learning variants sebagai optional comparison.

| Dataset | Fokus | Coverage |
|---|---|---|
| Lead Scoring | Binary MLP, scaling, dropout | Belajar |
| Covertypes | Multiclass MLP dan batch training | Penuh |
| Car Price | Categorical embeddings + MLP | Belajar |

Catatan: neural network bukan default terbaik untuk seluruh tabular data. Selalu bandingkan dengan linear model dan gradient-boosted trees.

---

# 7. Dimensionality reduction and representation

## Model umum

- PCA.
- Truncated SVD/Latent Semantic Analysis.
- Non-negative Matrix Factorization.
- UMAP/t-SNE untuk visualisasi, bukan validasi model utama.
- Autoencoder sebagai learned representation.

| Model | Dataset | Fokus | Coverage |
|---|---|---|---|
| PCA | UCI HAR, Covertypes | Variance, scaling, reconstruction | Penuh |
| Truncated SVD | 20 Newsgroups, RCV1 | Sparse dimensionality reduction | Penuh |
| NMF | 20 Newsgroups | Non-negative topic components | Penuh |
| UMAP/t-SNE | UCI HAR sample | Visualisasi lokal dan stochasticity | Belajar |
| Autoencoder | UCI HAR atau image data | Reconstruction representation | Belajar |

Best practice: transformer dimensionality-reduction step harus dipelajari hanya dari training data jika menjadi bagian predictive pipeline.

---

# 8. Clustering models

## Model umum

- K-Means.
- MiniBatch K-Means.
- Agglomerative/Hierarchical Clustering.
- DBSCAN.
- HDBSCAN.
- Gaussian Mixture Model.
- Spectral Clustering untuk dataset kecil tertentu.

| Model | Dataset | Fokus | Coverage |
|---|---|---|---|
| K-Means/MiniBatch K-Means | Online Retail RFM | Scaling, centroid, cluster stability | Penuh |
| Hierarchical | Online Retail sample | Dendrogram dan linkage | Penuh |
| DBSCAN/HDBSCAN | Online Retail sample | Density, noise points, parameter sensitivity | Belajar |
| Gaussian Mixture | Online Retail reduced features | Soft cluster assignment | Belajar |
| Text K-Means | 20 Newsgroups | Sparse clustering | Penuh |

Best practice:

- Cluster ID bukan ground-truth label.
- Silhouette score bukan satu-satunya bukti.
- Periksa stability, ukuran cluster, dan source-grounded profiles.

---

# 9. Anomaly and novelty detection

## Model umum

- Statistical/quantile threshold baseline.
- Isolation Forest.
- Local Outlier Factor.
- One-Class SVM.
- Robust covariance/Elliptic Envelope untuk Gaussian-like data.
- Autoencoder anomaly score sebagai specialist comparison.

| Dataset | Fokus | Coverage |
|---|---|---|
| KDDCup99 `SA`/`SF` | Network anomaly benchmark | Penuh |
| ELEC2 | Time-dependent unusual behavior/drift distinction | Belajar |

Best practice:

- Label anomaly hanya dipakai untuk evaluation pada unsupervised setting.
- Gunakan PR curve dan false-positive/alert budget.
- Full KDDCup99 tidak dipakai sebagai representasi realistis karena proporsi abnormalnya terlalu besar; gunakan subset source.

---

# 10. Imbalanced learning and probability calibration

Teknik/model yang sering dipakai:

- Class-weighted Logistic Regression/SVM.
- Class-weighted tree ensembles.
- Threshold optimization.
- Under/over-sampling di dalam CV pipeline.
- CalibratedClassifierCV, Platt scaling, dan isotonic calibration.

Dataset utama:

- Bank Marketing untuk imbalance kuat.
- AER Credit Card untuk threshold dan calibration.
- SMS Spam untuk false-positive-sensitive evaluation.

Coverage: **Penuh**.

SMOTE atau resampling lain bukan pengganti pemilihan metric, threshold, dan cost analysis.

---

# 11. Time-series forecasting

## Model umum

- Last-value/seasonal-naive baseline.
- Moving average.
- Simple/Holt/Holt-Winters exponential smoothing.
- ARIMA/SARIMA/SARIMAX.
- Linear/regularized regression dengan lag features.
- Random Forest/gradient boosting dengan lag features.
- Prophet sebagai optional business forecasting tool.
- RNN/LSTM/GRU.
- Temporal CNN/TCN.
- Time-series transformer sebagai advanced model.

Dataset: Bike Sharing.

Coverage:

- Statistical dan lag-based ML: **Penuh**.
- Deep forecasting: **Belajar**, karena satu dataset belum mewakili banyak series/horizon production.

Best practice:

- chronological split;
- rolling/expanding backtest;
- seasonal baseline;
- lag dibuat dari masa lalu saja;
- metric dianalisis per horizon dan musim.

---

# 12. Online learning and production drift

## Model/metode umum

- Incremental SGD/Logistic Regression.
- Naive Bayes online.
- Hoeffding Tree.
- Adaptive Random Forest.
- ADWIN, Page-Hinkley, DDM/EDDM, dan KSWIN drift detectors.

Dataset: Electricity/ELEC2.

Coverage: **Penuh untuk belajar**.

Evaluasi:

- prequential predict-then-update;
- rolling metric;
- drift alarms;
- recovery time;
- false alarms;
- comparison static vs adaptive model.

---

# 13. Recommender systems

## Model umum

- Popularity baseline.
- User-user collaborative filtering.
- Item-item collaborative filtering.
- Matrix factorization/SVD-style latent factors.
- Implicit ALS.
- Bayesian Personalized Ranking.
- Content-based recommendation.
- Two-tower neural retrieval sebagai advanced production model.

Dataset: MovieLens 100K.

Coverage:

- Classical collaborative filtering dan matrix factorization: **Penuh**.
- Two-tower/large-scale retrieval: **Belajar**, karena dataset kecil.

Evaluasi:

- MAE/RMSE hanya untuk rating prediction introduction;
- Precision@K, Recall@K, MAP@K, NDCG@K untuk recommendation;
- timestamp-aware per-user holdout;
- cold-start analysis.

---

# 14. Learning to rank

## Model umum

- Pointwise regression/classification.
- Pairwise Ranking SVM/RankNet-style objectives.
- LambdaMART.
- LightGBM Ranker.
- XGBoost ranking objectives.
- Neural reranker/cross-encoder sebagai advanced model.

Dataset: MSLR-WEB10K.

Coverage: **Penuh**.

Best practice:

- split berdasarkan `qid`, bukan baris;
- gunakan official five folds;
- evaluasi NDCG@K, MAP, dan Precision@K;
- jangan menggunakan label relevance test ketika tuning.

---

# 15. Text classification and multilabel NLP

## Model umum

- Bag-of-Words/TF-IDF + Naive Bayes.
- TF-IDF + Logistic Regression.
- TF-IDF + Linear SVM.
- Character n-gram linear models.
- Transformer encoder fine-tuning.
- One-vs-rest multilabel classifier.

| Task | Dataset | Coverage |
|---|---|---|
| Binary short text | SMS Spam | Penuh |
| Multiclass text | 20 Newsgroups | Penuh |
| Multilabel text | RCV1 | Penuh |
| Transformer classification | 20 Newsgroups/SMS | Belajar |

Best practice:

- fit vectorizer pada train;
- hilangkan shortcut metadata yang didokumentasikan source;
- periksa macro-F1 dan class-specific errors;
- dokumentasikan bias/konten sensitif dataset.

---

# 16. Retrieval, embeddings, and RAG

## Model/komponen umum

- BM25 lexical retrieval.
- Dense bi-encoder/sentence embeddings.
- Approximate nearest-neighbor index.
- Cross-encoder reranker.
- Hybrid lexical+dense retrieval.
- LLM generation setelah retrieval.

Dataset: BEIR SciFact sebagai entry point.

Coverage:

- Retrieval dan reranking: **Penuh untuk belajar**.
- End-to-end generative answer correctness: **Belajar**, karena memerlukan evaluator dan task generation tambahan.

Best practice:

- ukur retrieval terlebih dahulu dengan qrels;
- laporkan Recall@K/NDCG@K/MAP;
- jangan menilai RAG hanya dari kelancaran jawaban;
- pisahkan retrieval failure dan generation failure;
- catat latency, index size, dan embedding version.

---

# 17. Computer vision

## Image classification

Model umum:

- CNN kecil dari awal.
- Transfer learning dengan ResNet/EfficientNet-style backbone.
- Vision Transformer sebagai advanced comparison.

Dataset: Straight/Curly, Bee/Wasp, Dino/Dragon, Dogs/Cats, Clothing, Oxford-IIIT Pet.

Coverage: **Penuh**.

## Semantic segmentation

Model umum:

- U-Net.
- Fully Convolutional Network.
- DeepLab-style segmentation.

Dataset: Oxford-IIIT Pet trimaps.

Coverage: **Penuh untuk belajar**.

## Object detection dan instance segmentation

Model umum:

- Faster R-CNN.
- RetinaNet.
- YOLO-family detector.
- Mask R-CNN untuk instance segmentation.

Dataset: COCO atau documented subset.

Coverage: **Penuh untuk belajar**, tetapi full-scale training membutuhkan compute besar.

Metrics:

- classification: macro-F1/top-k;
- segmentation: IoU/Dice;
- detection: COCO AP, AP50/AP75, dan size-based AP.

---

# 18. Audio models — specialist track

Model umum:

- Log-mel/MFCC + linear/tree baseline.
- Spectrogram CNN.
- CRNN.
- Transfer learning dari pretrained audio encoder.

Dataset: Speech Commands.

Coverage: **Penuh untuk keyword spotting**, bukan automatic speech recognition penuh.

Evaluasi harus memasukkan silence, unknown words, background noise, dan false accepts.

---

# 19. Graph machine learning — specialist track

Model umum:

- Feature-only linear/MLP baseline.
- Label propagation.
- Graph Convolutional Network.
- GraphSAGE.
- Graph Attention Network.
- Neighborhood sampling untuk graph besar.

Dataset: OGBN-Arxiv.

Coverage: **Penuh untuk node classification**.

Gunakan official temporal split dan evaluator; jangan mengganti dengan random node split.

---

# 20. Models yang umum tetapi domain-dependent

Model berikut tidak menjadi syarat jalur inti karena hanya umum pada domain tertentu:

| Domain | Model | Status dataset saat ini |
|---|---|---|
| Survival/time-to-event | Cox model, survival forest | Belum dipetakan |
| Causal/uplift | propensity models, doubly robust, uplift trees | Belum dipetakan; memerlukan treatment/outcome design yang sah |
| Reinforcement learning | Q-learning, policy gradients | Tidak cocok dengan static supervised dataset |
| Full speech recognition | CTC/Transducer/encoder-decoder ASR | Speech Commands hanya keyword spotting |
| Generative image | diffusion/GAN | Tidak diperlukan untuk memahami predictive ML inti |
| Large-language-model pretraining | decoder transformer | Tidak realistis sebagai latihan lokal dari awal |

Kekosongan ini disengaja. Menambahkan dataset tanpa pemahaman desain eksperimen domain tersebut akan memperlebar daftar, bukan memperdalam penguasaan.

---

# Master coverage matrix

| Family | Dataset utama | Metric/split utama | Status |
|---|---|---|---|
| Linear regression/regularization | Car Fuel, Car Price | RMSE/MAE; train-val-test | Penuh |
| Robust/quantile regression | Car Price/Airbnb | MAE/pinball; target slices | Belajar |
| GLM count | Bike Sharing | deviance/MAE; chronological | Belajar |
| Logistic/multinomial | Lead, Bank, Covertypes | AUC/PR-AUC/macro-F1 | Penuh |
| KNN/SVM/kernel | Car Fuel, Lead, 20NG | scaled pipeline; CV | Penuh |
| Tree ensembles/boosting | Credit, Housing, JAMB, Covertypes | CV + early stopping | Penuh |
| Calibration/imbalance | Bank, AER, SMS | PR-AUC/Brier/calibration | Penuh |
| Dimensionality reduction | HAR, 20NG, RCV1 | reconstruction/downstream CV | Penuh |
| Clustering | Online Retail, 20NG | stability/profile diagnostics | Penuh |
| Anomaly detection | KDD SA/SF | PR/alert budget | Penuh |
| Forecasting | Bike Sharing | rolling backtest/horizon error | Penuh |
| Online/drift | ELEC2 | prequential/rolling metric | Penuh |
| Recommendation | MovieLens | per-user temporal ranking@K | Penuh |
| Learning to rank | MSLR-WEB10K | query-disjoint NDCG/MAP | Penuh |
| Text binary/multiclass | SMS/20NG | PR-AUC/macro-F1 | Penuh |
| Text multilabel | RCV1 | micro/macro/samples-F1 | Penuh |
| Retrieval/RAG | BEIR SciFact | Recall/NDCG/MAP | Penuh untuk belajar |
| Image classification | Zoomcamp images/Oxford Pet | macro-F1/top-k | Penuh |
| Semantic segmentation | Oxford Pet | IoU/Dice | Penuh untuk belajar |
| Detection/instance segmentation | COCO | COCO AP | Penuh untuk belajar |
| Audio keyword spotting | Speech Commands | macro-F1/false accepts | Spesialis |
| Graph node classification | OGBN-Arxiv | official evaluator/time split | Spesialis |

---

# Urutan prioritas dunia kerja

## Prioritas A — kuasai terlebih dahulu

1. Baseline models.
2. Linear dan logistic regression.
3. Decision Tree.
4. Random Forest.
5. Gradient boosting: XGBoost/LightGBM/CatBoost.
6. Pipeline, cross-validation, leakage prevention.
7. Metrics, imbalance, threshold, calibration.
8. Error analysis dan interpretability.

## Prioritas B — sesuaikan tipe data

1. KNN dan SVM.
2. Naive Bayes untuk text.
3. PCA/Truncated SVD.
4. K-Means dan anomaly detection.
5. Forecasting model jika ada waktu.
6. CNN/transfer learning jika ada gambar.
7. Text transformer/retrieval jika ada dokumen.
8. Recommender/ranking jika ada user-item/query data.

## Prioritas C — specialist

- online drift;
- segmentation/detection;
- audio;
- graph ML;
- advanced deep forecasting;
- RAG generation evaluation.

Urutan ini menjaga fokus pada model yang memberi transfer skill terbesar ke banyak pekerjaan, sambil tetap menyediakan dataset untuk jalur khusus.
