#!/usr/bin/env python
# coding: utf-8
import pandas as pd
from sqlalchemy import create_engine
from tqdm.auto import tqdm
import click







dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]



def run(
    pg_user: str = "root",
    pg_pass: str = "root",
    pg_host: str = "localhost",
    pg_port: int = 5432,
    pg_db: str = "ny_taxi",
    year: int = 2021,
    month: int = 1,
    chunksize: int = 100_000,
    target_table: str = "yellow_taxi_data",
):

    prefix = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/"
    url = prefix + f"yellow_tripdata_{year}-{month:02d}.csv.gz"

    engine = create_engine(f"postgresql://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}")


    df_iter = pd.read_csv(
        url,
        dtype=dtype,
        parse_dates=parse_dates,
        iterator=True,
        chunksize=chunksize
    )

    first = True
    for df_chunk in tqdm(df_iter):
        if first:
            df_chunk.head(n=0).to_sql(
                name=target_table, 
                con=engine, 
                if_exists='replace'
            )
            first = False

        df_chunk.to_sql(
            name=target_table, 
            con=engine, 
            if_exists='append'
        )

@click.command()
@click.option("--pg-user", default="root", type=str, help="Postgres user")
@click.option("--pg-pass", default="root", type=str, help="Postgres password")
@click.option("--pg-host", default="localhost", type=str, help="Postgres host")
@click.option("--pg-port", default=5432, type=int, help="Postgres port")
@click.option("--pg-db", default="ny_taxi", type=str, help="Postgres database name")
@click.option("--year", default=2021, type=int, help="Data year")
@click.option("--month", default=1, type=int, help="Data month (1-12)")
@click.option("--chunksize", default=100_000, type=int, help="Chunksize for reading CSV")
@click.option("--target-table", default="yellow_taxi_data", type=str, help="Target table name")
def main(pg_user, pg_pass, pg_host, pg_port, pg_db, year, month, chunksize, target_table):
    run(pg_user, pg_pass, pg_host, pg_port, pg_db, year, month,  chunksize, target_table)


if __name__ == '__main__':
    main()
