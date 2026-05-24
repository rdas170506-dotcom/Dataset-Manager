class DataDontLoadError(Exception):
    pass

class Dataset:
    def __init__ (self, file_path):
        self.file_path=file_path
        self.data=[]
        self.is_loaded=False

    def read_file(self):
            with open(self.file_path,'r') as file:
                self.data=file.readlines()
                self.is_loaded=True
        
    def clean_data(self):
        if not self.is_loaded:
            raise DataDontLoadError("Stop! You cannot clean data before loading a file.")
        print("Cleaning the data...")
        cleaned_data=[]
        for line in self.data:
            striped_line=line.strip()
            split_line=striped_line.split(',')
            cleaned_data.append(split_line)
        self.data=cleaned_data

if __name__=="__main__":
    my_dataset=Dataset("/home/lordsatan/python/text files/examplefile.csv")
    try:
        my_dataset.read_file()
        my_dataset.clean_data()
        print(my_dataset.data)
    except DataDontLoadError as e:
        print(f"Caught an error: {e}")