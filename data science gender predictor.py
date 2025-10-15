from sklearn import tree


# importing a machine learning model to build a decision tree
# [Height(cm),weight(Kg), shoe size (Uk)]


X = [[180,80,9],[160,55,4],[176,62,6],[158,70,7],[150,55,7],[164,64,6],
     [183,87,11],[193,95,12],[190,87,13],[200,110,13],[197,94,12]]
Y = ["Male","Female","Female","Female","Female","Female",
     "Male","Male","Male","Male","Male"]


# clf short for classifier
clf = tree.DecisionTreeClassifier()
clf = clf.fit(X,Y) 

prediction_1 = clf.predict([[190,80,9]])
print (prediction_1)

