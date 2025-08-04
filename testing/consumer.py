# consumer.py

from get_tables import GetTables

class Consumer:
    def __init__(self):
        self.tables = GetTables()

    def show(self):
        # place your cursor on df_report below and hit Alt+O (Option+O on macOS)
        print(self.tables.df_report)

if __name__ == "__main__":
    c = Consumer()
    c.show()
