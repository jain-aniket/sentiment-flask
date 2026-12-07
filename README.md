# Sentiment

A small web app that reads the mood of any sentence. Type something and a classifier trained on 1.6 million tweets labels it positive or negative, reports how confident it is, and shades each word by how much it pushed the decision.

![Demo](docs/demo.png)

## Explainable by design

Naive Bayes is a simple model, which makes it easy to open up. Every word in the vocabulary has a learned log-probability under each class, and the difference between the two tells you which way that word leans. The app uses those log-odds to highlight words, so you can see why a mixed sentence like this one still comes out negative:

![Negative example](docs/demo_negative.png)

## Model

- **Data.** The Sentiment140 corpus of 1.6M tweets auto-labeled by emoticon, tested on its hand-labeled split.
- **Features.** TF-IDF over unigrams and bigrams, with very common and very rare terms pruned.
- **Classifier.** Multinomial Naive Bayes from scikit-learn, saved with joblib.
- **Accuracy.** About 81% on the hand-labeled test tweets. The first version scored 58% because the test set had a neutral class the training data never saw. Dropping neutral from evaluation fixed the mismatch.

Training lives in the companion [sentiment-analysis](https://github.com/jain-aniket/sentiment-analysis) repo.

## App

Flask serves the page and Flask-SocketIO carries requests both ways, so predictions come back without a page reload. A background worker thread pulls text off a queue, runs the model and returns the label, confidence and per-word scores to the right client session.

> Screenshots are generated from the real template and real model output by `docs/render/build_demo.py`.
