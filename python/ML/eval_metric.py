from sklearn.metrics import (
    mean_squared_error,
    mean_absolute_error,
    r2_score,  # regression
    accuracy_score,
    precision_score,
    recall_score,  # classification
    f1_score,
    confusion_matrix,
    classification_report,
)

# --- Regression metrics ---
y_true = [3, 5, 2, 7]
y_pred = [2.8, 5.1, 2.2, 6.9]

mse = mean_squared_error(y_true, y_pred)
rmse = np.sqrt(mse)  # sklearn has no direct rmse
mae = mean_absolute_error(y_true, y_pred)
r2 = r2_score(y_true, y_pred)  # 1.0 is perfect, can go negative

# --- Classification metrics ---
y_true = [1, 0, 1, 1, 0, 1]
y_pred = [1, 0, 0, 1, 0, 1]

accuracy_score(y_true, y_pred)
precision_score(
    y_true, y_pred
)  # of predicted positives, how many are actually positive
recall_score(y_true, y_pred)  # of actual positives, how many did we catch
f1_score(y_true, y_pred)  # harmonic mean of precision and recall
confusion_matrix(y_true, y_pred)  # [[TN, FP], [FN, TP]]
print(classification_report(y_true, y_pred))  # full breakdown per class
