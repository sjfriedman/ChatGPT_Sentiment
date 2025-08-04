# get_tables.py

class GetTables:
    def __init__(self):
        # this is the “origin” of df_report
        self.df_report = [
            {"id": 1, "value": 42},
            {"id": 2, "value": 99},
        ]

    def get_data(self):
        return self.df_report
