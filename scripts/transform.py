import pandas as pd 
import os 

def transform(dataset):
    #cleaning dataframe and joining them 
    calander = dataset['calendar']
    calander = calander[calander["available"] == 't']
    listing = dataset['listings']
    listing = listing[['id','property_type', 'price', 'bedrooms']]
    review = dataset['reviews']
    review = review[review["comments"].str.contains('great', na = False)]
    df2 = review.merge(listing, left_on = ['listing_id'], right_on = ['id'], how = 'inner')
    df2 = df2.drop(columns = ['id_x','id_y'])
    df1 = calander.merge(listing, left_on = ['listing_id','price'], right_on = ['id','price'], how = 'inner')
    df1 = df1.drop(columns=['id'])
    df = df1.merge(df2, left_on = ['listing_id', 'price', 'property_type','bedrooms'], right_on = ['listing_id', 'price', 'property_type','bedrooms'], how = 'inner')
    df = df[['listing_id', 'price', 'property_type','bedrooms']]
    df.dropna(inplace=True)
    df['bedrooms'] =  df['bedrooms'].astype(int)
     
    #save processed dataset for future reference 
    processed_path = './Data/processed'
    if not os.path.exists(processed_path):
        os.makedirs(processed_path)
    df.to_csv(os.path.join(processed_path, "processed.csv"), index=False)
    return df 