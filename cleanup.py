import pandas as pd
import matplotlib.pyplot as plt
import os
import shutil

FILE_CATEGORIES = {
    "PDFs": [".pdf"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Documents": [".docx", ".txt", ".xlsx"],
    "Code": [".py", ".js", ".html", ".css"],
    "Others": []
}


TARGET_DIR = r"Your Choice"  # change this safely
OUTPUT_DIR = "output"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def scan_files(folder):
    """Return a list of file names in the target folder."""
    return [
        f for f in os.listdir(folder)
        if os.path.isfile(os.path.join(folder, f))
    ]


def categorize_file(filename):
    """Return category name based on file extension."""
    _, ext = os.path.splitext(filename)
    ext = ext.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category

    return "Others"


def move_file(folder, filename, category):
    """Move file into its category folder."""
    category_path = os.path.join(folder, category)
    os.makedirs(category_path, exist_ok=True)

    source = os.path.join(folder, filename)
    destination = os.path.join(category_path, filename)

    shutil.move(source, destination)



def process_files(folder):
    summary = []

    files = scan_files(folder)

    for file in files:
        category = categorize_file(file)
        move_file(folder, file, category)

        summary.append({
            "filename": file,
            "category": category
        })

    return summary



def generate_csv(data):
    df = pd.DataFrame(data)
    csv_path = os.path.join(OUTPUT_DIR, "file_summary.csv")
    df.to_csv(csv_path, index=False)
    return df



def plot_distribution(df):
    counts = df["category"].value_counts()

    counts.plot(kind="bar", title="File Distribution by Type")
    plt.xlabel("Category")
    plt.ylabel("Number of Files")
    plt.tight_layout()

    image_path = os.path.join(OUTPUT_DIR, "file_distribution.png")
    plt.savefig(image_path)
    plt.show()



def main():
    print("Scanning and organizing files...")
    data = process_files(TARGET_DIR)

    if not data:
        print("No files found.")
        return

    df = generate_csv(data)
    plot_distribution(df)

    print("Cleanup complete!")
    print("Summary saved to output folder.")



if __name__ == "__main__":
    main()





