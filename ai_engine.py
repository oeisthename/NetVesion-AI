from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
import pandas as pd

class AISecurityModel:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100)
        self.trained = False
        self.accuracy = 0.0
        self.feature_importance = None
        self.confusion_matrix = None

    def train(self, df, features, target='Label_Attack'):
        X = df[features]
        y = df[target]
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)
        
        self.model.fit(X_train, y_train)
        preds = self.model.predict(X_test)
        
        self.accuracy = accuracy_score(y_test, preds)
        self.confusion_matrix = confusion_matrix(y_test, preds)
        
        # Calculate Feature Importance
        self.feature_importance = pd.DataFrame({
            'Feature': features,
            'Importance': self.model.feature_importances_
        }).sort_values(by='Importance', ascending=True)
        
        self.trained = True
        return self.accuracy