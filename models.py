class BaseTask:
    """Class induk yang menyimpan atribut umum sebuah tugas."""
    def __init__(self, title, description, due_date):
        self.title = title
        self.description = description
        self.due_date = due_date


class Task(BaseTask):
    """Class Task mewarisi BaseTask dan mengenkapsulasi status tugas."""
    ALLOWED_STATUS = ("Belum Dikerjakan", "Sedang Dikerjakan", "Selesai")

    def __init__(self, title, description="", due_date="", status="Belum Dikerjakan"):
        super().__init__(title, description, due_date)
        self.__status = "Belum Dikerjakan"
        self.set_status(status)

    def get_status(self):
        return self.__status

    def set_status(self, status):
        if status not in self.ALLOWED_STATUS:
            raise ValueError("Status tugas tidak valid.")
        self.__status = status
