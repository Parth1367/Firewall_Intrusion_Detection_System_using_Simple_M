Sure! Here is an example of how one might go about creating such system with the help of Scikit Learn's Logistic Regression model, a simple and commonly used machine learning algorithm for binary classification problems (in this case Firewall Intrusion Detection System). 

The purpose here isn’t to create something "beginner-friendly", but rather to demonstrate how you could set up such system. You would need large labeled datasets that are similar in structure/formatting than the one used for training and testing (this is a common dataset requirement when building machine learning models). 
```python
# Importing necessary libraries: Pandas, Scikit-Learn etc...  
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report 
   
# Load dataset (Assuming the csv file contains features and label).   Example: pandas read CSV 'firewallIntrusionDataSet.csv'     
data = pd.read_csv('firewallIntrusionDatasetSmallSample10kRowsOnlyForExample.csv')  # Assumes you have a .CSV file with your data set   
  
# Prepare the features and target variable: 'label', X : feature matrix, y: Target Variable    
X = pd.DataFrame(data['featureColumns'], columns=["column1", "column2"]) # Replace columnNames according to actual dataset 
y = data['Label']  
   
# Split the Dataset into Training and Test set in ratio of '80%' for training, rest as testing.     
X_train, X_test , y_train , y_test =  train_test_split(X , y ， {“random”:42}) # Replace random with your own seed number if needed   
  
# Define the Logistic Regression Model and fit it to our data.     This will be a supervised learning model, so we need both features (x) AND labels/targets(y).     
model =LogisticRegression()  # Initialize with default parameters      
logreg=model.fit(X_train , y_train )   # Fitting the data points into our Logisitic Regression Model   
    
# Now, using this model to predict whether a new row is an intrusion or not (Testing).     
predictions = logreg .predict( X_test) 
```         `        ^ `          ^^  `  ``       ''' '        ''''' ``            }|{'    {' |}'\n')- -=[ ]====[-]==]( )/[][/]\][(/]) / [/( ((((' ((() {[( ['['([' ('( 
