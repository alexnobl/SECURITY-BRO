
from pyspark.sql import SparkSession

DATA_DIR = "data/raw/ciciot2023/files/CSV"

spark = (
    SparkSession.builder
    .master("local[2]")
    .appName("SECURITYBRO-Schema-Exploration")
    .config("spark.driver.memory", "2g")
    .config("spark.driver.host", "127.0.0.1")
    .config("spark.driver.bindAddress", "127.0.0.1")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

files = {
    "BENIGN": f"{DATA_DIR}/Benign_Final/BenignTraffic.pcap.csv",
    "ATTACK": f"{DATA_DIR}/DDoS-ACK_Fragmentation/DDoS-ACK_Fragmentation.pcap.csv",
}

for dataset_type, path in files.items():
    print("\n" + "=" * 60)
    print(f"{dataset_type} DATASET")
    print("=" * 60)

    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", False)
        .option("mode", "PERMISSIVE")
        .csv(path)
    )

    print("\nSCHEMA:")
    df.printSchema()

    print("\nCOLUMN COUNT:", len(df.columns))
    print("\nCOLUMNS:")
    print(df.columns)

    print("\nSAMPLE RECORDS:")
    df.show(5, truncate=True)

spark.stop()
