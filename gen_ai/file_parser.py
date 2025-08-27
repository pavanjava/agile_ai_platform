import pandas as pd

class ExcelReader:
    def __init__(self, file_path, sheet_name=None):
        self.file_path = file_path
        self.sheet_name = sheet_name
        self.df = None

    def read_excel(self):
        self.df = pd.read_excel(self.file_path, sheet_name=self.sheet_name)
        return self.df

    def get_initiatives_and_epics(self):
        if self.df is None:
            self.read_excel()

        results = {}
        current_initiative = None

        for index, row in self.df.iterrows():
            # Use column index positions instead of column names
            initiative = row.iloc[0]  # First column (A)
            epic = row.iloc[1]        # Second column (B)

            # If there's an initiative in first column
            if pd.notna(initiative) and str(initiative).strip():
                current_initiative = str(initiative).strip()
                if current_initiative not in results:
                    results[current_initiative] = []

            # If there's an epic in second column and we have a current initiative
            if pd.notna(epic) and str(epic).strip() and current_initiative:
                results[current_initiative].append(str(epic).strip())

        return results

# Usage
# reader = ExcelReader('../data/Book1.xlsx', 'Enterprise Coding Agent Platfor')
# reader.display_initiatives_and_epics()