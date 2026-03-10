# %%
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

# %%
def get_preprocessing_pipeline(X: pd.DataFrame):
    #Let's identify column types
    numeric_features = X.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_features = X.select_dtypes(include=['object']).columns.tolist()
    
    #Numeric Transformer: Filling missing median and scale
    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])
    
    #Categorical Transformer: Filling missing with 'missing' and One-Hot Encode
    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='constant', fill_value='missing')),
        ('onehot', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
    ])
    
    #Combine into a single preprocessor
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features)
        ]
    )
    
    return preprocessor

# %%
if __name__ == "__main__":
    #let's test load the processed data
    df = pd.read_csv(r"C:/Users/USER PC/Documents/Git/student_risk_api/data/processed_students.csv")
    X = df.drop(columns=['is_at_risk'])
    y = df['is_at_risk']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    preprocessor = get_preprocessing_pipeline(X_train)
    X_train_processed = preprocessor.fit_transform(X_train)
    
    print(f"Original features: {X_train.shape[1]}")
    print(f"Processed features: {X_train_processed.shape[1]} (after One-Hot Encoding)")
    print("Pipeline check complete.")

# %%



