import numpy as np
from collections import defaultdict
import math

class NaiveBayes():
    def __init__(self, smoothing=1.0):
        self.smoothing = smoothing
        self.class_count = defaultdict(int)
        self.feature_ones_count = defaultdict(lambda: defaultdict(int))

    def forward(self, X, y):
        X = np.array(X)
        y = np.array(y)
        for sample , label in zip(X , y):
            self.class_count[label]+=1
            for i , val  in enumerate(sample):
                if val ==1:
                    self.feature_ones_count[label][i]+=1


            
    def predict(self, X):
        X = np.array(X)
        if X.ndim == 1:
            X = [X]
        total_docs = sum(self.class_count.values())
        predictions = []
        total_outcome = 2
        for sample in X:
            best_class = None
            best_score = float("-inf")

            for cls in self.class_count:
                score = math.log(self.class_count[cls]/total_docs)
                num_samples_in_class = self.class_count[cls]
                for i, val in enumerate(sample):
                    ones = self.feature_ones_count[cls][i]

                    p = (ones+self.smoothing)/(num_samples_in_class + total_outcome* self.smoothing)
                    
                    if val ==1:
                        score += math.log(p)
                    else:
                        score+=math.log(1.0-p)
                if score > best_score:
                    best_score = score
                    best_class = cls
            predictions.append(best_class)

        return np.array(predictions)




        