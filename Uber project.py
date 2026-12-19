# Databricks notebook source
import pandas as pd

data = {
    "trip_id": list(range(101, 151)),

    "customer_name": [
        "Arun", "Priya", "Rahul", "Divya", "Kiran",
        "Meena", "Vijay", "Anu", "Ravi", "Sneha",
        "Karthik", "Swetha", "Manoj", "Deepa", "Ajay",
        "Naveen", "Lakshmi", "Sanjay", "Pooja", "Hari",
        "Keerthi", "Ramesh", "Nisha", "Vimal", "Sathya",
        "Gokul", "Anitha", "Prakash", "Varun", "Janani",
        "Arun", "Priya", "Rahul", "Divya", "Kiran",
        "Meena", "Vijay", "Anu", "Ravi", "Sneha",
        "Karthik", "Swetha", "Manoj", "Deepa", "Ajay",
        "Naveen", "Lakshmi", "Sanjay", "Pooja", "Hari"
    ],

    "driver_name": [
        "Ravi", "Kumar", "Suresh", "Mani", "Ravi",
        "Kumar", "Suresh", "Mani", "Ravi", "Kumar",
        "Suresh", "Mani", "Ravi", "Kumar", "Suresh",
        "Mani", "Ravi", "Kumar", "Suresh", "Mani",
        "Ravi", "Kumar", "Suresh", "Mani", "Ravi",
        "Kumar", "Suresh", "Mani", "Ravi", "Kumar",
        "Suresh", "Mani", "Ravi", "Kumar", "Suresh",
        "Mani", "Ravi", "Kumar", "Suresh", "Mani",
        "Ravi", "Kumar", "Suresh", "Mani", "Ravi",
        "Kumar", "Suresh", "Mani", "Ravi", "Kumar"
    ],

    "pickup_location": [
        "Chennai", "Tambaram", "Velachery", "OMR", "Adyar",
        "Guindy", "Anna Nagar", "Porur", "T Nagar", "Chennai",
        "Velachery", "Tambaram", "OMR", "Adyar", "Guindy",
        "Porur", "T Nagar", "Anna Nagar", "Chennai", "Adyar",
        "Guindy", "OMR", "Velachery", "Tambaram", "Porur",
        "Chennai", "T Nagar", "Guindy", "Adyar", "OMR",
        "Tambaram", "Velachery", "Porur", "Anna Nagar", "Chennai",
        "Guindy", "Adyar", "T Nagar", "OMR", "Tambaram",
        "Velachery", "Porur", "Chennai", "Anna Nagar", "Guindy",
        "Adyar", "OMR", "T Nagar", "Tambaram", "Velachery"
    ],

    "drop_location": [
        "OMR", "Guindy", "Adyar", "Velachery", "T Nagar",
        "Chennai", "Tambaram", "Guindy", "OMR", "Adyar",
        "Chennai", "Porur", "Guindy", "T Nagar", "OMR",
        "Velachery", "Adyar", "Porur", "Guindy", "Chennai",
        "T Nagar", "Tambaram", "OMR", "Adyar", "Guindy",
        "Velachery", "Chennai", "T Nagar", "Porur", "Tambaram",
        "Adyar", "OMR", "Chennai", "Guindy", "Velachery",
        "T Nagar", "Tambaram", "Porur", "Adyar", "Chennai",
        "Guindy", "OMR", "Velachery", "T Nagar", "Tambaram",
        "Porur", "Guindy", "Chennai", "Adyar", "OMR"
    ],

    "distance_km": [
        5, 12, 8, 15, 6, 10, 18, 7, 9, 14,
        11, 4, 16, 13, 20, 6, 9, 14, 7, 12,
        15, 8, 5, 17, 10, 13, 6, 19, 11, 4,
        16, 9, 14, 7, 12, 18, 5, 10, 15, 8,
        20, 6, 13, 11, 17, 4, 16, 9, 12, 7
    ],

    "fare": [
        120, 250, 180, 350, 150, 220, 400, 160, 200, 320,
        280, 100, 380, 300, 450, 170, 210, 330, 140, 260,
        350, 190, 130, 420, 230, 310, 160, 440, 270, 110,
        390, 200, 340, 150, 290, 410, 125, 240, 360, 180,
        460, 145, 300, 265, 430, 105, 375, 195, 255, 165
    ],

    "payment_mode": [
        "UPI", "Cash", "Card", "UPI", "Cash",
        "Card", "UPI", "Cash", "UPI", "Card",
        "UPI", "Cash", "Card", "UPI", "Cash",
        "Card", "UPI", "Cash", "Card", "UPI",
        "Cash", "Card", "UPI", "Cash", "Card",
        "UPI", "Cash", "Card", "UPI", "Cash",
        "Card", "UPI", "Cash", "Card", "UPI",
        "Cash", "Card", "UPI", "Cash", "Card",
        "UPI", "Cash", "Card", "UPI", "Cash",
        "Card", "UPI", "Cash", "Card", "UPI"
    ],

    "trip_status": [
        "Completed", "Completed", "Completed", "Cancelled", "Completed",
        "Completed", "Completed", "Cancelled", "Completed", "Completed",
        "Completed", "Cancelled", "Completed", "Completed", "Completed",
        "Completed", "Cancelled", "Completed", "Completed", "Completed",
        "Cancelled", "Completed", "Completed", "Completed", "Cancelled",
        "Completed", "Completed", "Cancelled", "Completed", "Completed",
        "Completed", "Completed", "Cancelled", "Completed", "Completed",
        "Completed", "Cancelled", "Completed", "Completed", "Completed",
        "Completed", "Cancelled", "Completed", "Completed", "Completed",
        "Cancelled", "Completed", "Completed", "Completed", "Completed"
    ]
}
df = pd.DataFrame(data)

#basic data understanding
print(df)
print(df.head(5))
print(df.tail(5))
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info())
print(df.describe())
print(df.size)
print(df.head(3))
#selecting data
print(df['customer_name'])
print(df['driver_name'])
print(df[['customer_name','fare']])
print(df[['trip_id','distance_km']])
print(df[['pickup_location','drop_location']])
print(df.iloc[0:5])
print(df.iloc[2])
print(df[['customer_name','payment_mode']])
#filtering data
print(df[df['fare']>250])
print(df[df['distance_km']>10])
print(df[df['trip_status']=='Completed'])
print(df[df['trip_status']=='Cancelled'])
print(df[df['payment_mode']=='UPI'])
print(df[df['payment_mode']=='Cash'])
print(df[(df['fare']>=150)&(df['fare']<=300)])
print(df[df['distance_km']<10])
print(df[(df['trip_status']=='Completed')&(df['fare']>200)])
print(df[df['pickup_location']=='Chennai'])
print(df[df['drop_location']=='OMR'])
print(df[(df['distance_km']>10)&(df['fare']>300)])
#data analysis
print(df['fare'].sum())
print(df['fare'].mean())
print(df['fare'].max())
print(df['fare'].min())
print(df['distance_km'].sum())
print(df['distance_km'].mean())
print(df['trip_status'].value_counts()['Completed'])
print(df['trip_status'].value_counts()['Cancelled'])
print(df.loc[df['distance_km'].idxmax()])
print(df.loc[df['distance_km'].idxmin()])
print(df['fare'].sort_values())
print(df['fare'].sort_values(ascending=False))
print(df['distance_km'].sort_values(ascending=False))
print(df.groupby('payment_mode').size())
print(df.groupby('payment_mode')['fare'].mean())
print(df.groupby('payment_mode')['fare'].sum())
print(df.groupby('trip_status').size())
print(df.groupby('driver_name').size())
print(df.groupby('driver_name')['distance_km'].mean())
print(df.groupby('payment_mode').value_counts().idxmax())
#data modification
df['fare_per_km']=0
print(df)
df['fare_per_km']=df['fare']/df['distance_km']
print(df)
df['trip_category']='regular'
print(df)
df.rename(columns={'fare':'trip_fare'},inplace=True)
print(df)
df=df.drop('customer_name',axis=1)
print(df)
print(df.drop_duplicates())
print(df.isnull().sum())
df.to_csv('uber_cleaned.csv',index=False)
df=pd.read_csv('uber_cleaned.csv')
print(df)
