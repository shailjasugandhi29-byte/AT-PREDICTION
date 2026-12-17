# Drop emp_name column
df = df.drop(['Employee_Name', 'EmpID', 'Zip'], axis )

##### One Hot Encoding works
df.columns
df = df[['Salaries', 'age', 'Position', 'State', 'Sex', 'MaritalDesc', 'CitizenDesc', 'Employmentstatus', 'Department', 'Race']]


from sklearn.preprocessing import OneHotEncoding
# Creating instance 

#load modified ethnic dataset
df = pd.read_csv(r'D:\Documents\Inclass_Dataprocessor)

                 
# Cheak for count of Na's in each column
df.isna().sum()

# For Mean, Median, Mode impution we can use Simple Imputer
from sklearn.impute import SimpleImputer

# Mean Imputer
mean_imputer = SimpleImputer(missing_values = np.nan, strategy = 'mean')

df["Salaries"] = pd.DataFrame(
    mean_imputer.fit_transform(df[["Salaries"]]))

df["Salaries"].isna().sum()
   
### Standarisation
data = pd.read_csv(r"D:\Document\mt.cast)
a = data.describe()
                   
q8)
L = ['a','b','c','d']
result = {}
for i in range(len(L));

result[i] = L[i]
print(result)



q9)
s = 'Shantanu Mohanty'
vowels = []

for char in s:
    if char in 'aeiouAEIOU'
    vowels.append(char)
    
    print(vowels)
    
    
q10)
def f(n)
fact = q10for     


pd.read_csv    

decision tree#



##### cross validation ####
it evaluate one fixed model accoss multiple data splits to prevent lucky scores 
tries all possible combination and choose the best one


import pandas as pd
import streamlit as st 
# import numpy as np

from sqlalchemy import create_engine, URL
import pickle, joblib

impute = joblib.load('meanimpute')
winsor = joblib.load('winzor')
poly_model = pickle.load(open('poly_model.pkl', 'rb'))

def predict_AT(data, user, pw, db):

    connection_url = URL.create(
        drivername="mysql+pymysql",
        username=user,
        password=pw,
        host="localhost",
        port=3306,
        database=db
    )

    engine = create_engine(connection_url)

    clean1 = pd.DataFrame(
        impute.transform(data),
        columns=data.select_dtypes(exclude=['object']).columns
    )

    clean2 = pd.DataFrame(
        winsor.transform(clean1),
        columns=clean1.columns
    )

    prediction = pd.DataFrame(
        poly_model.predict(clean2),
        columns=['Pred_AT']
    )

    final = pd.concat([prediction, data], axis=1)

    final.to_sql(
        'mpg_predictions',
        con=engine,
        if_exists='replace',
        chunksize=1000,
        index=False
    )

    return final




def main():
    st.title("AT prediction")
    st.sidebar.title("Fuel Efficiency prediction")
    
    html_temp = """
    <div style="background-color:tomato;padding:10px">
    <h2 style="color:white;text-align:center;">AT prediction ML App </h2>
    </div>
    """
    st.markdown(html_temp,unsafe_allow_html = True)
    uploadedFile = st.sidebar.file_uploader("Choose a file", type=['csv','xlsx'], accept_multiple_files=False, key="fileUploader")
    if uploadedFile is not None :
        try:

            data = pd.read_csv(uploadedFile)
        except:
                try:
                    data = pd.read_excel(uploadedFile)
                except:      
                    data = pd.DataFrame()
        
        
    else:
        st.sidebar.warning("You need to upload a CSV or an Excel file.")
    
    html_temp = """
    <div style="background-color:tomato;padding:10px">
    <p style="color:white;text-align:center;">Add DataBase Credientials </p>
    </div>
    """
    st.sidebar.markdown(html_temp, unsafe_allow_html = True)
            
    user = st.sidebar.text_input("user", "Type Here")
    pw = st.sidebar.text_input("password", "Type Here")
    db = st.sidebar.text_input("database", "Type Here")
    
    result = ""
    
    if st.button("Predict"):
        result = predict_AT(data, user, pw, db)
        #st.dataframe(result) or
        #st.table(result.style.set_properties(**{'background-color': 'white','color': 'black'}))
                           
        import seaborn as sns
        cm = sns.light_palette("blue", as_cmap = True)
        st.table(result.style.background_gradient(cmap=cm))#.set_precision(2))

if _name=='main_':
    main()

