# filter in data
import pandas as pd
data = pd.read_csv('simple.csv')
# find the all only Newark  city Data
A = data['City']== 'Newark'
B = data[A]
# print(A)
# only find 2 data
c = data[['City','Sub-Category']]
print(c)
# one line code
D = data[data['City']=='Newark'][['City','Sub-Category']]
print(D)
ipl = pd.read_csv('ipl-matches_data.csv')
d=ipl[ipl['Season'] == '2016'][['City','Season']].drop_duplicates().count()
print(d)
# find the your choice data es date par kitna complite huaa order
D1 = data[data['Order Date'] == '11/8/2016']
print(D1)

# # ////////////////////////////////////////////////
# # Add the new column

data = pd.read_csv('simple.csv')
# print(data)
data['City1'] = 'india'
print(data.head())

# # # /////////////////////////////////
# # # Dataframe function
data = pd.read_csv("ipl-matches_data.csv")
# find all the final match
A=data["MatchNumber"]=="Final"
B = data[A]
c = data[['Season','WinningTeam']]
print(c)

# # # one line code
data = pd.read_csv("ipl-matches_data.csv",index_col='City')
A1 = data[data['MatchNumber']=='Final'][['Season','WinningTeam','SuperOver','TossWinner','Date']]
# print(data.info())
# print(A1)

# # # /////////////////////////////////
# # how many super over finish have occurd
data = pd.read_csv("ipl-matches_data.csv",index_col='City')
A = data[data['SuperOver']== 'Y']
print(A)
# # # //////////////////////////////////
data = pd.read_csv("ipl-matches_data.csv", index_col='Season')
A = data[(data['City'] == 'Kolkata') & (data['WinningTeam'] == 'Chennai Super Kings')]
# print(A)

c = data[data['City']== 'Kolkata']
d = c[c['WinningTeam']== 'Chennai Super Kings']
print(d)
# # # toss winner in match in percentage
data = pd.read_csv("ipl-matches_data.csv", index_col='Season')
first = data[data['TossWinner'] ==data['WinningTeam']].shape[0]
print(first)
