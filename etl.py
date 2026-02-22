import pandas as pd 
import sqlite3 
import logging
import requests
import random


logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
def extract_data():
    api = 'https://randomuser.me/api/?results=10'
    try:
        response = requests.get(api)
        response.raise_for_status()
        data = response.json()
        data= data['results']
        df = pd.json_normalize(data)
        logging.info("donnees extraites avec succès")
        return df
    except requests.exceptions.RequestException as e:
        logging.error(f"Erreur d'extraction: {e}")
        return pd.DataFrame()
    


def transform_data(dataframe):
    df_copy = dataframe.copy()
    for i in range(0,10):
        df_copy.loc[i, 'full_name'] = f"{df_copy.loc[i, 'name.title']} {df_copy.loc[i, 'name.first']} {df_copy.loc[i, 'name.last']}"
        df_copy.loc[i, 'adresses'] = f"{df_copy.loc[i, 'location.street.number']} {df_copy.loc[i, 'location.street.name']}, {df_copy.loc[i, 'location.city']}, {df_copy.loc[i, 'location.state']}, {df_copy.loc[i, 'location.country']}"
    df_copy['registered_date'] = df_copy['registered.date'].str[:10]
    df_copy['registered_hours'] = df_copy['registered.date'].str[11:19]
    random_email = ['gmail.com', 'yahoo.com', 'outlook.com']
    df_copy['email'] = (
        df_copy['email']
        .str.replace('@example.com', '', regex=False)
        + '@'
        + random.choice(random_email)
    )
    transformed_df = df_copy[['full_name', 'email', 'login.password','adresses', 'registered_date', 'registered_hours', 'phone']]
    transformed_df.to_csv('transformed_data.csv', index=False)
    logging.info("donnees transformées et sauvegardées avec succès")    
    return transformed_df


def load_data(dataframe, database_name='users.db'):
    conn = sqlite3.connect(database_name)
    query = """CREATE TABLE IF NOT EXISTS users (
    full_name TEXT,
    email TEXT,
    password TEXT,
    adresses TEXT,
    registered_date TEXT,
    registered_hours TEXT,
    phone TEXT
    )"""
    cursor = conn.cursor()
    cursor.execute(query)
    dataframe.to_sql('users', conn, if_exists='replace', index=False)
    logging.info("donnees chargées dans la base de données avec succès")
    conn.close()

    

 
   