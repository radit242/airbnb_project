import extract as ex
import transform as tf
import load as l
import schedule
import time 

def run_pipeline(dataset_name, download_path):
    print("start of work")
    dataset = ex.download_dataset(dataset_name, download_path)
    print("Done processing datasets")
    df = tf.transform(dataset)
    print("done cleaning data")
    l.load_dataframe(df, table_name)
    print("done loading")


if __name__ == '__main__':
    dataset_name = "airbnb/seattle"
    download_path = './Data/raw'
    table_name = 'airbnb'
    schedule.every().day.at("02:00").do(run_pipeline,dataset_name, download_path)

    while True:
        schedule.run_pending()
        time.sleep(60)