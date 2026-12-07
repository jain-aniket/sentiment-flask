import numpy as np
from joblib import load


class sentiment_clf(object):
	"""TF-IDF + Multinomial Naive Bayes trained on the Sentiment140 tweet corpus."""

	def __init__(self):
		self.clf = load('sentiment_clf.joblib')
		self.count_vect = load('sentiment_vect.joblib')
		# Per-term log-odds of positive vs negative, used to highlight words in the UI.
		neg, pos = self.clf.feature_log_prob_
		self.log_odds = pos - neg
		self.vocab = self.count_vect.vocabulary_
		self.tokenize = self.count_vect.build_tokenizer()

	def word_scores(self, text):
		scores = []
		for word in text.split():
			tokens = self.tokenize(word.lower())
			idx = [self.vocab[t] for t in tokens if t in self.vocab]
			score = float(np.mean(self.log_odds[idx])) if idx else 0.0
			scores.append([word, round(score, 3)])
		return scores

	def process(self, text):
		vect = self.count_vect.transform([text])
		proba = self.clf.predict_proba(vect)[0]
		label = "Positive" if self.clf.classes_[proba.argmax()] == 4 else "Negative"
		return {
			"label": label,
			"confidence": round(float(proba.max()), 3),
			"words": self.word_scores(text),
		}
