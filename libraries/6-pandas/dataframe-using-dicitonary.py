import pandas as pd
from IPython.display import display
#create a simple dataset of people
data = {
    'Name':["Nabin","Peter","Finley","Beast"],
    'Location':["Kathmandu","Berlin","Rolpa","NewYork"],
    'Age': [18,33,25,57]
}

data_pandas = pd.DataFrame(data)
#Ipython.dispslay allows "pretty printing" of dataframes
#in the Jupyter Notebook

display(data_pandas)

print((("Demo practice\n")))
#demo of query the table
display(data_pandas[data_pandas.Age>30])