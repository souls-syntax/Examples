from sklearn.naive_bayes import GaussianNB, MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_classification

X, y = make_classification(n_samples=200, n_features=5, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# GaussianNB -- for continuous features, assumes gaussian distribution per feature
model = GaussianNB()
model.fit(X_train, y_train)
print(model.score(X_test, y_test))

# MultinomialNB -- for count data like word frequencies in text classification
# X must be non-negative integers
from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import CountVectorizer

data = fetch_20newsgroups(subset="train", categories=["sci.space", "rec.sport.hockey"])
X_text = CountVectorizer().fit_transform(
    data.data
)  # converts text to word count matrix
y_text = data.target

mnb = MultinomialNB()
mnb.fit(X_text, y_text)
