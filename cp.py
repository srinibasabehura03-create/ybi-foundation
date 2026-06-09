# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
# cancer = pd.read_csv('https://github.com/YBIFoundation/Dataset/raw/main/Cancer.csv')


# cancer.head()
# cancer.info()
# cancer.describe()
# Y= cancer["diagnosis"]
# X= cancer.drop(['id','diagnosis','Unnamed: 32'],axis=1)
# X_train,X_test,Y_train,Y_test= train_test_split(X,Y,train_size=0.7,random_state=2529)
# model = LogisticRegression(max_iter=5000)
# model.fit(X_train,Y_train)
# model.intercept_
# model.coef_
# Y_pred= model.predict(X_test)
# print(Y_pred)
# from sklearn.metrics import confusion_matrix,accuracy_score,classification_report
# confusion_matrix(Y_test,Y_pred)
# accuracy_score(Y_test,Y_pred)
# print(classification_report(Y_test,Y_pred))