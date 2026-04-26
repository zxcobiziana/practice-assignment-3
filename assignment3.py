import os
import csv
import json

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print(f"Error: {self.filename} not found.")
            return False

    def create_output_folder(self, folder="output"):
        print("Checking output folder")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}")
        else:
            print(f"Output folder already exists: {folder}")

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data ...")
        try:
            with open(self.filename, encoding="utf-8") as f:
                reader = csv.DictReader(f)
                self.students = list(reader)
            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found. Please check the filename.")
            return []

    def preview(self, n=5):
        print(f"First {n} rows :")
        for row in self.students[:n]:
            print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")

class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        gpas = []
        high_performers = 0

        for s in self.students:
            try:
                gpa = float(s['GPA'])
                gpas.append(gpa)
                if gpa > 3.5:
                    high_performers += 1
            except ValueError:
                print(f"Warning: could not convert GPA for student {s['student_id']} - skipping row.")
                continue

        if gpas:
            avg_gpa = round(sum(gpas) / len(gpas), 2)
            max_gpa = max(gpas)
            min_gpa = min(gpas)
        else:
            avg_gpa = max_gpa = min_gpa = None

        self.result = {
            "total_students": len(self.students),
            "average_gpa": avg_gpa,
            "max_gpa": max_gpa,
            "min_gpa": min_gpa,
            "high_performers": high_performers
        }
        return self.result

    def print_results(self):
        print("\nGPA Analysis")
        print(f"Total students : {self.result['total_students']}")
        print(f"Average GPA : {self.result['average_gpa']}")
        print(f"Highest GPA : {self.result['max_gpa']}")
        print(f"Lowest GPA : {self.result['min_gpa']}")
        print(f"Students GPA>3.5 : {self.result['high_performers']}")

class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, "w", encoding="utf-8") as f:
                json.dump(self.result, f, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as e:
            print(f"Error saving result: {e}")


def main():
    fm = FileManager("students.csv")
    if not fm.check_file():
        print("Stopping program.")
        return
    fm.create_output_folder()

    dl = DataLoader("students.csv")
    students = dl.load()
    dl.preview()

    analyser = DataAnalyser(students)
    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(analyser.result, "output/result.json")
    saver.save_json()


if __name__ == "__main__":
    main()
