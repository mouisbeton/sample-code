import threading
import queue
import time

# TASK — unit pekerjaan yang dikirim client
class DownloadTask:
    def __init__(self, file_name: str):
        self.file_name = file_name

    def execute(self):
        print(f"[{threading.current_thread().name}] Downloading: {self.file_name}")
        time.sleep(1)  # simulasi proses download
        print(f"[{threading.current_thread().name}] Done: {self.file_name}")

# WORKER THREAD — thread yang hidup terus dan mengambil task dari antrian
class WorkerThread(threading.Thread):
    def __init__(self, task_queue: queue.Queue):
        super().__init__(daemon=True)
        self._task_queue = task_queue

    def run(self):
        while True:
            task = self._task_queue.get()   # blocking — tunggu sampai ada task
            if task is None:                # None = sinyal shutdown
                break
            task.execute()
            self._task_queue.task_done()

# THREAD POOL — mengelola worker dan antrian
class ThreadPool:
    def __init__(self, num_threads: int):
        self._task_queue = queue.Queue()
        self._workers = []
        for _ in range(num_threads):
            worker = WorkerThread(self._task_queue)
            worker.start()
            self._workers.append(worker)

    def submit(self, task):
        self._task_queue.put(task)          # kirim task ke antrian

    def shutdown(self):
        for _ in self._workers:
            self._task_queue.put(None)      # kirim sinyal stop ke tiap worker
        for worker in self._workers:
            worker.join()                   # tunggu semua worker selesai
        print("[Pool] All workers shut down.")

# CLIENT — mengirim banyak task tanpa membuat thread sendiri
pool = ThreadPool(num_threads=3)

files = ["report.pdf", "photo.jpg", "video.mp4",
         "music.mp3", "data.csv", "archive.zip"]

for file in files:
    pool.submit(DownloadTask(file))

pool._task_queue.join()   # tunggu semua task selesai
pool.shutdown()
