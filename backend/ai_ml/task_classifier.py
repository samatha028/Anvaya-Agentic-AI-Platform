
import os
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


class TaskClassifier:

    def __init__(self):
        self.model = Pipeline([
            ("vectorizer", TfidfVectorizer()),
            ("classifier", LogisticRegression(max_iter=1000))
        ])

        self.model_path = os.path.join(
            os.path.dirname(__file__),
            "task_classifier.pkl"
        )

        self.is_trained = False

    def train(self):

        training_data = [
            # Support
            "customer cannot login to account",
            "reset my password",
            "user having authentication issue",
            "customer needs help with account",

            # Payment
            "payment transaction failed",
            "refund money for failed payment",
            "billing issue with invoice",
            "customer payment problem",

            # Technical
            "website page is not loading",
            "application server error",
            "system performance is slow",
            "fix technical software issue",

            # Report
            "send monthly sales report",
            "generate business analytics report",
            "prepare customer data report",
            "create weekly performance report",

            # Automation
            "automatically send invoice emails to customers",
            "schedule monthly invoice emails",
            "automate email notifications",
            "automatically process customer orders",
            "send payment reminders automatically",
            "automate repetitive business tasks",
            "automatically generate and send reports"
        ]

        labels = [
            # Support
            "support", "support", "support", "support",

            # Payment
            "payment", "payment", "payment", "payment",

            # Technical
            "technical", "technical", "technical", "technical",

            # Report
            "report", "report", "report", "report",

            # Automation
            "automation", "automation", "automation",
            "automation", "automation", "automation",
            "automation"
        ]

        self.model.fit(training_data, labels)
        self.is_trained = True

        joblib.dump(self.model, self.model_path)

        return "ML model trained successfully!"

    def predict(self, task_description):

        if not self.is_trained:
            if os.path.exists(self.model_path):
                self.model = joblib.load(self.model_path)
                self.is_trained = True
            else:
                self.train()

        prediction = self.model.predict([task_description])

        return prediction[0]


task_classifier = TaskClassifier()
