from etl import extract_data, transform_data, load_data
def main():
    extracted_data = extract_data()
    transformed_data = transform_data(extracted_data)
    load_data(transformed_data)
if __name__ == "__main__":
    main()