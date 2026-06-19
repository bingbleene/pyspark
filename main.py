from pyspark.sql import SparkSession

def main():
    # tao phien lam viec
    spark = SparkSession.builder \
        .appName("ReadWruiteCSV_HDFS") \
        .getOrCreate()
    
    # set log level
    spark.sparkContext.setLogLevel

    # doc csv tu hdfs
    input_path = "hdfs://namenode:9000/data/sample.csv"
    df = spark.read.csv(input_path, header=True, inferSchema=True)
    
    print("Schema of data:")
    df.printSchema()

    print("Data")
    df.show()

    # Transformation
    filtered_df = df.filter(df.age >= 25)
    print("Data after filter:")
    filtered_df.show()

    # Ghi xuong hdfs
    hdfs_output_path = "hdfs://namenode:9000/data/output_hdfs"
    # coalesce(1) de gop ket qua thanh 1 file duy nhat
    filtered_df.coalesce(1).write.csv(hdfs_output_path, header=True, mode="overwrite")
    print(f"Finished writing to HDFS at : {hdfs_output_path}")

    # Ghi xuong local
    local_output_path = "file:///tmp/output_local"
    filtered_df.coalesce(1).write.csv(local_output_path, header=True, mode="overwrite")
    print(f"Finished writing to Local at : {local_output_path}")

    # stop session
    spark.stop()

if __name__ == "__main__":
    main()