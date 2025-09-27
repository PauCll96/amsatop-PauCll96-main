from typing import List
import os
from amsatop import Htop, Process


class Amsatop(Htop):
    def __init__(self):
        super().__init__()

    def get_processes(self) -> List[Process]:
          #Recorre els pid (digit unicament)
          for pid in os.listdir(self.proc_path):
            if not pid.isdigit():
                continue

            task_path = os.path.join(self.proc_path, pid, "task")

            # Recorre els threads
            for tid in os.listdir(task_path):
                if not tid.isdigit():
                    continue

                stat_path = os.path.join(task_path, tid, "stat")

    def get_priorities(self) -> List[Process]:
        raise NotImplementedError("Prac-2.2 implementation needed")

    def get_hup(self) -> List[Process]:
        raise NotImplementedError("Prac-2.3 implementation needed")
